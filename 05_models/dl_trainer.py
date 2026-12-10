"""Shared PyTorch training, evaluation, latency benchmarking, and registry helpers."""

from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
import pandas as pd
import torch
import torch.nn as nn
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from tqdm.auto import tqdm


def build_vision_model(arch: str, pretrained: bool = True, freeze_backbone: bool = False) -> nn.Module:
    """Create a binary (2-logit) vision classifier from torchvision or timm."""
    arch_low = arch.lower()
    if arch_low == "resnet50":
        from torchvision import models

        weights = models.ResNet50_Weights.IMAGENET1K_V2 if pretrained else None
        model = models.resnet50(weights=weights)
        if freeze_backbone:
            for p in model.parameters():
                p.requires_grad = False
        in_f = model.fc.in_features
        model.fc = nn.Linear(in_f, 2)
        return model

    if arch_low == "efficientnet_b0":
        from torchvision import models

        weights = models.EfficientNet_B0_Weights.IMAGENET1K_V1 if pretrained else None
        model = models.efficientnet_b0(weights=weights)
        if freeze_backbone:
            for p in model.parameters():
                p.requires_grad = False
        in_f = model.classifier[1].in_features
        model.classifier[1] = nn.Linear(in_f, 2)
        return model

    if arch_low in ("vit_base_patch16_224", "vit_b_16", "swin_tiny_patch4_window7_224"):
        import timm

        timm_name = "vit_base_patch16_224" if arch_low == "vit_b_16" else arch_low
        model = timm.create_model(timm_name, pretrained=pretrained, num_classes=2)
        if freeze_backbone:
            for name, p in model.named_parameters():
                if "head" not in name and "fc" not in name:
                    p.requires_grad = False
        return model

    raise ValueError(f"Unsupported architecture: {arch}")


def count_model_params(model: nn.Module) -> Dict[str, Any]:
    total = sum(p.numel() for p in model.parameters())
    trainable = sum(p.numel() for p in model.parameters() if p.requires_grad)
    size_mb = sum(p.numel() * p.element_size() for p in model.parameters()) / (1024 ** 2)
    return {
        "params_total": int(total),
        "params_trainable": int(trainable),
        "model_size_mb": round(float(size_mb), 2),
    }


def compute_classification_metrics(
    y_true: np.ndarray,
    y_prob: np.ndarray,
    threshold: float = 0.5,
) -> Dict[str, Any]:
    y_pred = (y_prob >= threshold).astype(int)
    cm = confusion_matrix(y_true, y_pred, labels=[0, 1])
    tn, fp, fn, tp = [int(x) for x in cm.ravel()]
    return {
        "threshold": round(float(threshold), 4),
        "accuracy": round(float(accuracy_score(y_true, y_pred)), 4),
        "precision": round(float(precision_score(y_true, y_pred, zero_division=0)), 4),
        "recall": round(float(recall_score(y_true, y_pred, zero_division=0)), 4),
        "f1": round(float(f1_score(y_true, y_pred, zero_division=0)), 4),
        "roc_auc": round(float(roc_auc_score(y_true, y_prob)), 4),
        "tn": tn,
        "fp": fp,
        "fn": fn,
        "tp": tp,
    }


@torch.no_grad()
def evaluate_loader(
    model: nn.Module,
    loader,
    device: torch.device,
    criterion: Optional[nn.Module] = None,
    threshold: float = 0.5,
) -> Tuple[Dict[str, Any], np.ndarray, np.ndarray, List[Dict[str, str]]]:
    model.eval()
    all_labels: list[np.ndarray] = []
    all_probs: list[np.ndarray] = []
    all_meta: list[Dict[str, str]] = []
    total_loss = 0.0
    n_samples = 0

    for batch in loader:
        if len(batch) == 3:
            imgs, labels, meta = batch
            batch_size = len(labels)
            for i in range(batch_size):
                all_meta.append({k: str(meta[k][i]) for k in meta})
        else:
            imgs, labels = batch

        imgs = imgs.to(device, non_blocking=True)
        labels_dev = labels.to(device, non_blocking=True)

        with torch.amp.autocast(device_type=device.type, enabled=(device.type == "cuda")):
            logits = model(imgs)
            if criterion is not None:
                loss = criterion(logits, labels_dev)
                total_loss += float(loss.item()) * len(labels)
            probs = torch.softmax(logits, dim=1)[:, 1]

        all_labels.append(labels.numpy())
        all_probs.append(probs.detach().cpu().numpy())
        n_samples += len(labels)

    y_true = np.concatenate(all_labels)
    y_prob = np.concatenate(all_probs)
    metrics = compute_classification_metrics(y_true, y_prob, threshold=threshold)
    if criterion is not None and n_samples > 0:
        metrics["loss"] = round(total_loss / n_samples, 4)
    return metrics, y_true, y_prob, all_meta


@torch.no_grad()
def benchmark_inference_ms(
    model: nn.Module,
    device: torch.device,
    img_size: int = 224,
    n_warmup: int = 10,
    n_runs: int = 100,
) -> float:
    model.eval()
    x = torch.randn(1, 3, img_size, img_size, device=device)
    for _ in range(n_warmup):
        _ = model(x)
    if device.type == "cuda":
        torch.cuda.synchronize()
    t0 = time.perf_counter()
    for _ in range(n_runs):
        _ = model(x)
    if device.type == "cuda":
        torch.cuda.synchronize()
    elapsed_ms = (time.perf_counter() - t0) * 1000.0 / n_runs
    return round(float(elapsed_ms), 3)


def train_and_evaluate(
    model: nn.Module,
    loaders: Dict[str, Any],
    device: torch.device,
    *,
    optimizer: torch.optim.Optimizer,
    scheduler=None,
    epochs: int = 5,
    label_smoothing: float = 0.0,
    checkpoint_path: Path = Path("/kaggle/working/best_model.pt"),
    patience: int = 3,
) -> Tuple[pd.DataFrame, Dict[str, Any], Dict[str, Any], np.ndarray, np.ndarray, List[Dict[str, str]]]:
    """Train with AMP + early stopping on Val F1, reload best weights, and evaluate Test."""
    criterion = nn.CrossEntropyLoss(label_smoothing=label_smoothing)
    scaler = torch.amp.GradScaler(device.type, enabled=(device.type == "cuda"))

    best_val_f1 = -1.0
    best_val_metrics: Dict[str, Any] = {}
    no_improve = 0
    history_rows = []
    checkpoint_path.parent.mkdir(parents=True, exist_ok=True)

    for epoch in range(1, epochs + 1):
        model.train()
        t_ep = time.perf_counter()
        running_loss = 0.0
        correct = 0
        total = 0

        pbar = tqdm(loaders["train"], desc=f"Epoch {epoch}/{epochs}", leave=False)
        for imgs, labels in pbar:
            imgs = imgs.to(device, non_blocking=True)
            labels = labels.to(device, non_blocking=True)
            optimizer.zero_grad(set_to_none=True)

            with torch.amp.autocast(device_type=device.type, enabled=(device.type == "cuda")):
                logits = model(imgs)
                loss = criterion(logits, labels)

            scaler.scale(loss).backward()
            scaler.step(optimizer)
            scaler.update()

            running_loss += float(loss.item()) * len(labels)
            preds = logits.argmax(dim=1)
            correct += int((preds == labels).sum().item())
            total += len(labels)
            pbar.set_postfix(loss=f"{running_loss / max(total, 1):.4f}")

        if scheduler is not None:
            scheduler.step()

        train_loss = round(running_loss / max(total, 1), 4)
        train_acc = round(correct / max(total, 1), 4)
        val_metrics, _, _, _ = evaluate_loader(model, loaders["val"], device, criterion=criterion)
        ep_sec = round(time.perf_counter() - t_ep, 1)

        row = {
            "epoch": epoch,
            "lr": float(optimizer.param_groups[0]["lr"]),
            "train_loss": train_loss,
            "train_acc": train_acc,
            "val_loss": val_metrics["loss"],
            "val_acc": val_metrics["accuracy"],
            "val_f1": val_metrics["f1"],
            "val_auc": val_metrics["roc_auc"],
            "epoch_sec": ep_sec,
        }
        history_rows.append(row)
        print(
            f"Epoch {epoch:02d}/{epochs} | train_loss={train_loss:.4f} acc={train_acc:.4f} | "
            f"val_loss={val_metrics['loss']:.4f} acc={val_metrics['accuracy']:.4f} "
            f"f1={val_metrics['f1']:.4f} auc={val_metrics['roc_auc']:.4f} ({ep_sec}s)"
        )

        if val_metrics["f1"] > best_val_f1:
            best_val_f1 = val_metrics["f1"]
            best_val_metrics = dict(val_metrics)
            best_val_metrics["best_epoch"] = epoch
            torch.save(model.state_dict(), checkpoint_path)
            no_improve = 0
        else:
            no_improve += 1
            if no_improve >= patience:
                print(f"Early stopping triggered at epoch {epoch}.")
                break

    # Load best checkpoint and evaluate on canonical Test split
    model.load_state_dict(torch.load(checkpoint_path, map_location=device, weights_only=True))
    test_metrics, y_true, y_prob, test_meta = evaluate_loader(model, loaders["test"], device, criterion=criterion)
    return pd.DataFrame(history_rows), best_val_metrics, test_metrics, y_true, y_prob, test_meta


def upsert_experiment_registry(repo_dir: Path, row: Dict[str, Any]) -> None:
    """Idempotently insert or update an experiment row by exp_id in experiment_registry.csv."""
    reg_path = repo_dir / "05_models/experiment_registry.csv"
    df = pd.read_csv(reg_path)
    cols = list(df.columns)
    df = df[df["exp_id"].astype(str) != str(row["exp_id"])]
    clean_row = {c: row.get(c, "") for c in cols}
    df = pd.concat([df, pd.DataFrame([clean_row])], ignore_index=True)
    df.to_csv(reg_path, index=False)
