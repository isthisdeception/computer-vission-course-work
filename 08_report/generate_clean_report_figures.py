"""Regenerate the 4 charts whose source CSV/JSON data exist locally,
preserving 100% identical data and layout while removing internal workflow
prefixes ('STEP-010 Part 3', 'STEP-012', 'STEP-014') from chart titles.

Outputs clean report copies into `08_report/assets/figures/` without modifying
the original Kaggle-pushed figures in `06_evaluation/figures/`.
"""
from __future__ import annotations

import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

REPO = Path(__file__).resolve().parents[1]
OUT_DIR = REPO / "08_report" / "assets" / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def make_fig08() -> None:
    tbl1 = pd.read_csv(REPO / "06_evaluation/tables/table01_baseline_4model_comparison.csv")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14.5, 5.5), dpi=300)

    x = np.arange(len(tbl1))
    w = 0.26
    ax1.bar(x - w, tbl1["test_acc"], width=w, label="Test Accuracy", color="#2c7fb8")
    ax1.bar(x, tbl1["test_f1"], width=w, label="Test F1-Score", color="#1f7a4c")
    ax1.bar(x + w, tbl1["test_roc_auc"], width=w, label="Test ROC-AUC", color="#8e44ad")
    ax1.set_xticks(x)
    ax1.set_xticklabels(
        [f"{r.model_id}\n{r.model_name}" for r in tbl1.itertuples()],
        fontsize=8, rotation=15, ha="right",
    )
    ax1.set_ylim(0.5, 1.05)
    ax1.set_ylabel("Score")
    ax1.set_title("A. Baseline Comparison Across 4 Models / 3 Families (Test n = 7,500)", fontweight="bold")
    ax1.legend(loc="lower right")
    ax1.grid(axis="y", alpha=0.3)
    for idx, r in enumerate(tbl1.itertuples()):
        ax1.text(idx, r.test_f1 + 0.01, f"{r.test_f1:.3f}", ha="center", va="bottom", fontsize=7.5, fontweight="bold")

    curve_specs = [
        ("M2b ResNet-50 (Fine-Tuned)", REPO / "06_evaluation/curves/M2_resnet50_history.csv", "M2b_finetuned", "#2c7fb8"),
        ("M3 EfficientNet-B0", REPO / "06_evaluation/curves/M3_efficientnet_b0_history.csv", None, "#1f7a4c"),
        ("M4 ViT-B/16", REPO / "06_evaluation/curves/M4_vit_history.csv", None, "#c0392b"),
    ]
    for label, cpath, variant, col in curve_specs:
        cdf = pd.read_csv(cpath)
        if variant and "variant" in cdf.columns:
            cdf = cdf[cdf["variant"] == variant]
        ax2.plot(cdf["epoch"], cdf["val_f1"], marker="o", linewidth=2.2, label=label, color=col)

    ax2.set_xlabel("Epoch")
    ax2.set_ylabel("Validation F1-Score")
    ax2.set_title("B. Validation F1 Learning Curves (Deep Learning Families)", fontweight="bold")
    ax2.legend()
    ax2.grid(alpha=0.3)

    plt.suptitle("Baseline Model Benchmark: Traditional CV, CNNs, and Vision Transformer", fontsize=12.5, fontweight="bold")
    plt.tight_layout()
    plt.savefig(OUT_DIR / "fig08_baseline_model_comparison.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def make_fig09() -> None:
    opt1 = json.loads((REPO / "06_evaluation/metrics/OPT1_optimizer_lr_comparison.json").read_text(encoding="utf-8"))
    opt2 = json.loads((REPO / "06_evaluation/metrics/OPT2_robust_aug_comparison.json").read_text(encoding="utf-8"))
    fig, ax = plt.subplots(figsize=(9.5, 5.2), dpi=300)
    groups = [
        "Clean Test\nF1-Score",
        "Clean Test\nROC-AUC",
        "Degraded Test (JPEG+Blur)\nF1-Score",
        "Degraded Test (JPEG+Blur)\nROC-AUC",
    ]
    before_vals = [
        opt1["test_clean"]["f1"],
        opt1["test_clean"]["roc_auc"],
        opt1["test_degraded_jpeg60_blur"]["f1"],
        opt1["test_degraded_jpeg60_blur"]["roc_auc"],
    ]
    after_vals = [
        opt2["test_clean"]["f1"],
        opt2["test_clean"]["roc_auc"],
        opt2["test_degraded_jpeg60_blur"]["f1"],
        opt2["test_degraded_jpeg60_blur"]["roc_auc"],
    ]
    x = np.arange(len(groups))
    w = 0.34
    b1 = ax.bar(x - w / 2, before_vals, width=w, label="Before OPT-2 (Basic Flip Aug Only)", color="#7f8c8d")
    b2 = ax.bar(x + w / 2, after_vals, width=w, label="After OPT-2 (Robust JPEG + Blur + Jitter Aug)", color="#1f7a4c")
    ax.set_xticks(x)
    ax.set_xticklabels(groups)
    ax.set_ylim(0.5, 1.06)
    ax.set_ylabel("Score")
    ax.set_title("Clean vs. Degraded Test Performance Before and After OPT-2 Augmentation", fontweight="bold")
    ax.legend(loc="lower left")
    ax.grid(axis="y", alpha=0.3)
    for bars in (b1, b2):
        for bar in bars:
            h = bar.get_height()
            ax.text(bar.get_x() + bar.get_width() / 2, h + 0.008, f"{h:.4f}", ha="center", va="bottom", fontsize=8.5, fontweight="bold")
    plt.tight_layout()
    plt.savefig(OUT_DIR / "fig09_robustness_before_after.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def make_fig11() -> None:
    m1_d = json.loads((REPO / "06_evaluation/metrics/M1_traditional_metrics.json").read_text(encoding="utf-8"))
    fin = json.loads((REPO / "06_evaluation/metrics/FINAL_model_summary.json").read_text(encoding="utf-8"))
    cm_m1 = np.array([[m1_d["selected_test"]["tn"], m1_d["selected_test"]["fp"]], [m1_d["selected_test"]["fn"], m1_d["selected_test"]["tp"]]])
    c = fin["clean_test_metrics"]
    cm_fin = np.array([[c["tn"], c["fp"]], [c["fn"], c["tp"]]])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.8), dpi=300)
    for ax, cm, title in [
        (ax1, cm_m1, f"A. M1 Traditional CV Baseline (RBF-SVM)\nTest Acc = {m1_d['selected_test']['accuracy']*100:.2f}% | F1 = {m1_d['selected_test']['f1']:.4f}"),
        (ax2, cm_fin, f"B. Final Optimized ResNet-50 (OPT-2, t = {c['threshold']:.2f})\nTest Acc = {c['accuracy']*100:.2f}% | F1 = {c['f1']:.4f}"),
    ]:
        cm_norm = cm / cm.sum(axis=1, keepdims=True)
        ax.imshow(cm_norm, cmap="Blues", vmin=0.0, vmax=1.0)
        ax.set_xticks([0, 1]); ax.set_yticks([0, 1])
        ax.set_xticklabels(["Pred: Real", "Pred: Fake"]); ax.set_yticklabels(["True: Real", "True: Fake"])
        ax.set_title(title, fontsize=10, fontweight="bold")
        for i in range(2):
            for j in range(2):
                col = "white" if cm_norm[i, j] > 0.55 else "black"
                ax.text(j, i, f"{cm[i, j]:,}\n({cm_norm[i, j]*100:.1f}%)", ha="center", va="center", color=col, fontweight="bold", fontsize=10.5)
    plt.suptitle("Confusion Matrix Comparison: Traditional Baseline vs. Final ResNet-50 (n = 7,500)", fontsize=12, fontweight="bold")
    plt.tight_layout()
    plt.savefig(OUT_DIR / "fig11_confusion_matrices.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def make_fig12() -> None:
    tbl5 = pd.read_csv(REPO / "06_evaluation/tables/table05_per_generator_accuracy.csv")
    fin = json.loads((REPO / "06_evaluation/metrics/FINAL_model_summary.json").read_text(encoding="utf-8"))
    overall_acc = fin["clean_test_metrics"]["accuracy"] * 100.0
    fig, ax = plt.subplots(figsize=(10.5, 6.2), dpi=300)
    plot_df = tbl5.sort_values("detection_rate_or_specificity", ascending=True)
    bar_colors = ["#1f7a4c" if c == "real" else "#2c7fb8" for c in plot_df["class"]]
    bars = ax.barh(plot_df["generator"], plot_df["detection_rate_or_specificity"] * 100.0, color=bar_colors)
    ax.set_xlabel("Accuracy / Detection Rate (%)")
    ax.set_xlim(0, 110)
    ax.axvline(overall_acc, color="#c0392b", ls="--", lw=1.6, label=f"Overall Test Acc ({overall_acc:.2f}%)")
    ax.set_title("Per-Generator Detection Rate Across 13 Synthetic Generators and Real Specificity", fontweight="bold")
    for bar in bars:
        w_val = bar.get_width()
        ax.text(w_val + 1.0, bar.get_y() + bar.get_height() / 2, f"{w_val:.1f}%", va="center", fontsize=8.5, fontweight="bold")
    ax.legend(loc="lower right")
    ax.grid(axis="x", alpha=0.3)
    plt.tight_layout()
    plt.savefig(OUT_DIR / "fig12_per_generator_performance.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    make_fig08()
    make_fig09()
    make_fig11()
    make_fig12()
    print(f"[PASS] Regenerated 4 clean-titled report figures in {OUT_DIR}")
