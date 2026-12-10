"""STEP-016: ResNet-50 Inference, Native PyTorch Grad-CAM & 2D FFT Spectrum Engine."""

from __future__ import annotations

import json
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Tuple

import cv2
import numpy as np
import torch
import torch.nn as nn
from PIL import Image
from torchvision import models, transforms

REPO_ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = Path(__file__).resolve().parent / "model_config.json"


@dataclass
class InferenceResult:
    prob_fake: float
    prob_real: float
    pred_label: str
    is_fake: bool
    threshold_used: float
    risk_tier: str
    risk_action: str
    latency_ms: float
    gradcam_overlay: Image.Image
    fft_spectrum: Image.Image


def load_app_config() -> dict:
    return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))


class EKYCForensicEngine:
    """CPU/GPU inference engine with native Grad-CAM on ResNet-50 layer4 and 2D FFT visualization."""

    def __init__(self, config: dict | None = None, device: str | None = None) -> None:
        self.config = config or load_app_config()
        self.device = torch.device(device or ("cuda" if torch.cuda.is_available() else "cpu"))
        self.img_size = int(self.config.get("img_size", 224))
        mean = tuple(self.config.get("imagenet_mean", [0.485, 0.456, 0.406]))
        std = tuple(self.config.get("imagenet_std", [0.229, 0.224, 0.225]))

        self.eval_tf = transforms.Compose(
            [
                transforms.Resize((self.img_size, self.img_size), interpolation=transforms.InterpolationMode.BICUBIC),
                transforms.ToTensor(),
                transforms.Normalize(mean=mean, std=std),
            ]
        )

        ckpt_rel = self.config.get("checkpoint_path", "05_models/exported/final_resnet50_ekyc.pt")
        self.ckpt_path = REPO_ROOT / ckpt_rel
        if not self.ckpt_path.is_file():
            raise FileNotFoundError(
                f"Model checkpoint not found at {self.ckpt_path}. "
                "Place 'final_resnet50_ekyc.pt' inside '05_models/exported/'."
            )

        self.model = models.resnet50(weights=None)
        self.model.fc = nn.Linear(self.model.fc.in_features, 2)
        state = torch.load(self.ckpt_path, map_location=self.device, weights_only=True)
        self.model.load_state_dict(state)
        self.model.to(self.device)
        self.model.eval()

        # Register hooks on final conv block for native Grad-CAM
        self._activations = None
        self._gradients = None
        target_layer = self.model.layer4[-1]
        target_layer.register_forward_hook(self._save_activation)
        target_layer.register_full_backward_hook(self._save_gradient)

    def _save_activation(self, _module, _inp, output):
        self._activations = output.detach()

    def _save_gradient(self, _module, _grad_in, grad_out):
        self._gradients = grad_out[0].detach()

    def _build_gradcam_overlay(self, face_resized: Image.Image) -> Image.Image:
        acts = self._activations[0]  # (C, H, W)
        grads = self._gradients[0]  # (C, H, W)
        weights = grads.mean(dim=(1, 2), keepdim=True)
        cam = torch.relu((weights * acts).sum(dim=0)).cpu().numpy()
        if cam.max() > 1e-8:
            cam = (cam - cam.min()) / (cam.max() - cam.min())
        else:
            cam = np.zeros_like(cam)

        cam_u8 = np.uint8(255 * cv2.resize(cam, (self.img_size, self.img_size)))
        heatmap_bgr = cv2.applyColorMap(cam_u8, cv2.COLORMAP_JET)
        heatmap_rgb = cv2.cvtColor(heatmap_bgr, cv2.COLOR_BGR2RGB)
        base = np.asarray(face_resized, dtype=np.uint8)
        overlay = cv2.addWeighted(base, 0.58, heatmap_rgb, 0.42, 0)
        return Image.fromarray(overlay)

    @staticmethod
    def _build_fft_image(face_resized: Image.Image) -> Image.Image:
        arr = np.asarray(face_resized.convert("RGB"), dtype=np.float32) / 255.0
        luma = 0.299 * arr[:, :, 0] + 0.587 * arr[:, :, 1] + 0.114 * arr[:, :, 2]
        f = np.fft.fftshift(np.fft.fft2(luma - float(luma.mean())))
        mag = np.log1p(np.abs(f))
        if mag.max() > mag.min():
            mag_norm = (mag - mag.min()) / (mag.max() - mag.min())
        else:
            mag_norm = np.zeros_like(mag)
        spec_bgr = cv2.applyColorMap(np.uint8(255 * mag_norm), cv2.COLORMAP_INFERNO)
        return Image.fromarray(cv2.cvtColor(spec_bgr, cv2.COLOR_BGR2RGB))

    def predict(self, cropped_face: Image.Image, threshold: float | None = None) -> InferenceResult:
        th = float(threshold if threshold is not None else self.config.get("threshold_best_f1", 0.49))
        rgb = cropped_face.convert("RGB")
        face_resized = rgb.resize((self.img_size, self.img_size), Image.BICUBIC)

        t0 = time.perf_counter()
        x = self.eval_tf(rgb).unsqueeze(0).to(self.device)
        self.model.zero_grad(set_to_none=True)

        logits = self.model(x)
        probs = torch.softmax(logits, dim=1)[0]
        prob_real = float(probs[0].item())
        prob_fake = float(probs[1].item())
        is_fake = prob_fake >= th

        # Backprop predicted class score for Grad-CAM
        target_cls = 1 if is_fake else 0
        logits[0, target_cls].backward()

        gradcam_pil = self._build_gradcam_overlay(face_resized)
        fft_pil = self._build_fft_image(face_resized)
        latency_ms = round((time.perf_counter() - t0) * 1000.0, 1)

        low_max = float(self.config["risk_tiers"]["low_max"])
        high_min = float(self.config["risk_tiers"]["high_min"])
        if prob_fake < low_max:
            risk_tier = "LOW RISK"
            risk_action = "Auto-Approve e-KYC Portrait"
        elif prob_fake < high_min:
            risk_tier = "MEDIUM RISK"
            risk_action = "Escalate to Human Analyst Review"
        else:
            risk_tier = "HIGH RISK"
            risk_action = "Flag & Reject Suspected Synthetic Identity"

        return InferenceResult(
            prob_fake=round(prob_fake, 4),
            prob_real=round(prob_real, 4),
            pred_label="Suspected AI-Generated Face" if is_fake else "Authentic Human Face",
            is_fake=is_fake,
            threshold_used=th,
            risk_tier=risk_tier,
            risk_action=risk_action,
            latency_ms=latency_ms,
            gradcam_overlay=gradcam_pil,
            fft_spectrum=fft_pil,
        )
