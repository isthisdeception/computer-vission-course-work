"""Hugging Face Spaces Gradio e-KYC Synthetic Face Verification Application (GROUP 08)."""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Optional

import gradio as gr
from PIL import Image

try:
    import spaces
    gpu_decorator = spaces.GPU(duration=30)
except ImportError:
    gpu_decorator = lambda fn: fn

APP_DIR = Path(__file__).resolve().parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from face_detector import detect_and_crop_face
from inference import EKYCForensicEngine, load_app_config
from validator import validate_image_bytes

CFG = load_app_config()
BM = CFG["benchmark_metrics"]
ENGINE = EKYCForensicEngine(config=CFG, device="cpu")
DEMO_DIR = APP_DIR / "demo_samples"


@gpu_decorator
def analyze_portrait(
    file_path: Optional[str],
    mode: str,
    assume_cropped: bool,
):
    """Validate uploaded/captured image, detect & crop face, run ResNet-50 + Grad-CAM + 2D FFT."""
    if not file_path:
        return (
            "### ℹ️ Upload a portrait or click a demo example below to start verification.",
            {},
            None,
            None,
            None,
        )

    p = Path(file_path)
    raw_bytes = p.read_bytes()
    val = validate_image_bytes(raw_bytes, filename=p.name)
    if not val.ok or val.image is None:
        return (
            f"### ❌ Invalid Input Rejected\n\n**Reason:** {val.error}",
            {},
            None,
            None,
            None,
        )

    # Auto-enable pre-cropped mode for built-in DS0001 200x200 demo faces
    skip_crop = assume_cropped or p.name.startswith("ds0001_")
    face_res = detect_and_crop_face(val.image, assume_cropped=skip_crop)
    if not face_res.face_found or face_res.cropped_face is None:
        return (
            f"### ⚠️ No Human Face Detected\n\n{face_res.message}\n\n"
            "Non-face uploads (documents, objects, landscapes) are safely rejected rather than forced through the classifier.",
            {},
            val.image,
            None,
            None,
        )

    threshold = CFG["threshold_best_f1"] if "Best-F1" in mode else CFG["threshold_low_fpr"]
    res = ENGINE.predict(face_res.cropped_face, threshold=threshold)

    icon = "✅" if res.risk_tier == "LOW RISK" else ("⚠️" if res.risk_tier == "MEDIUM RISK" else "🚨")
    warn_block = ("\n\n**Notices:** " + " | ".join(val.warnings)) if val.warnings else ""
    verdict_md = (
        f"### {icon} {res.pred_label}\n\n"
        f"- **e-KYC Risk Tier:** `{res.risk_tier}` — **{res.risk_action}**\n"
        f"- **P(AI-Generated):** `{res.prob_fake * 100:.2f}%` | **P(Authentic Real):** `{res.prob_real * 100:.2f}%`\n"
        f"- **Calibrated Threshold:** `{res.threshold_used:.2f}` | **End-to-End CPU Latency:** `{res.latency_ms:.1f} ms`\n"
        f"- **Face Detector:** {face_res.message}{warn_block}"
    )
    scores = {
        "Authentic Human Face (Real)": res.prob_real,
        "Suspected AI-Generated Face (Fake)": res.prob_fake,
    }
    return verdict_md, scores, face_res.annotated_image, res.gradcam_overlay, res.fft_spectrum


def build_demo() -> gr.Blocks:
    examples = []
    for fname, crop_flag in [
        ("ds0001_real_sample_1.jpg", True),
        ("ds0001_real_sample_2.jpg", True),
        ("ds0001_fake_stable_diffusion.jpg", True),
        ("ds0001_fake_stylegan2.jpg", True),
        ("invalid_non_face_landscape.png", False),
    ]:
        fp = DEMO_DIR / fname
        if fp.is_file():
            examples.append([str(fp), f"Balanced Best-F1 (t = {CFG['threshold_best_f1']:.2f})", crop_flag])

    with gr.Blocks(title="e-KYC AI Face Verification — GROUP 08") as demo:
        gr.Markdown(
            f"""# 🛡️ AI-Generated Face Verification for e-KYC Fraud Prevention
**GROUP 08 — Computer Vision Project (Fall 2026)** | Selected Model: `ResNet-50` (OPT-2 Fine-Tuned on `DS0001` ArtiFact 50k, 13 Generators)  
**Test Accuracy:** `{BM['test_accuracy']*100:.2f}%` · **Test F1:** `{BM['test_f1']:.4f}` · **ROC-AUC:** `{BM['test_roc_auc']:.4f}` · **Strict Low-FPR Precision:** `{BM['low_fpr_precision']*100:.2f}%`
"""
        )

        with gr.Row():
            with gr.Column(scale=1):
                img_input = gr.Image(
                    type="filepath",
                    sources=["upload", "webcam"],
                    label="Upload Portrait or Capture Webcam Selfie",
                )
                mode_radio = gr.Radio(
                    choices=[
                        f"Balanced Best-F1 (t = {CFG['threshold_best_f1']:.2f})",
                        f"Strict Banking Low-FPR (t = {CFG['threshold_low_fpr']:.2f}, Prec 97.1%)",
                    ],
                    value=f"Balanced Best-F1 (t = {CFG['threshold_best_f1']:.2f})",
                    label="e-KYC Operating Point (Validation-Calibrated)",
                )
                crop_chk = gr.Checkbox(
                    value=False,
                    label="Input is already a cropped 200x200 face (skip face detector)",
                )
                run_btn = gr.Button("🔍 Run Forensic e-KYC Verification", variant="primary")

            with gr.Column(scale=2):
                verdict_out = gr.Markdown("### Upload a portrait or select a demo example below.")
                prob_out = gr.Label(num_top_classes=2, label="Class Probabilities")
                with gr.Row():
                    box_out = gr.Image(label="1. Face Detection & Crop", type="pil")
                    cam_out = gr.Image(label="2. Grad-CAM Artifact Heatmap", type="pil")
                    fft_out = gr.Image(label="3. 2D FFT Frequency Spectrum", type="pil")

        run_btn.click(
            fn=analyze_portrait,
            inputs=[img_input, mode_radio, crop_chk],
            outputs=[verdict_out, prob_out, box_out, cam_out, fft_out],
        )

        if examples:
            gr.Examples(
                examples=examples,
                inputs=[img_input, mode_radio, crop_chk],
                outputs=[verdict_out, prob_out, box_out, cam_out, fft_out],
                fn=analyze_portrait,
                cache_examples=False,
                label="Built-In Demo Gallery (Real Faces, Stable Diffusion, StyleGAN2 & Invalid Non-Face Test)",
            )

        gr.Markdown(
            "---\n*Privacy Notice: Uploaded images are processed strictly in memory and never stored or used for biometric identification. "
            "Source Code & Full Evaluation:* https://github.com/isthisdeception/computer-vission-course-work"
        )

    return demo


if __name__ == "__main__":
    app = build_demo()
    app.launch()
