"""STEP-017: Industry-Oriented Streamlit e-KYC Synthetic Face Verification Application."""

from __future__ import annotations

import sys
from pathlib import Path

import streamlit as st

APP_DIR = Path(__file__).resolve().parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from face_detector import detect_and_crop_face
from inference import EKYCForensicEngine, load_app_config
from validator import validate_image_bytes

st.set_page_config(
    page_title="e-KYC AI Face Verification — GROUP 08",
    page_icon="🛡️",
    layout="wide",
)


@st.cache_resource(show_spinner="Loading ResNet-50 forensic verification model...")
def get_engine() -> EKYCForensicEngine:
    return EKYCForensicEngine()


def render_analysis(raw_bytes: bytes, filename: str, threshold: float, assume_cropped: bool) -> None:
    val = validate_image_bytes(raw_bytes, filename=filename)
    if not val.ok:
        st.error(f"**Invalid Input Rejected:** {val.error}")
        return

    for warn in val.warnings:
        st.warning(warn)

    face_res = detect_and_crop_face(val.image, assume_cropped=assume_cropped)
    if not face_res.face_found or face_res.cropped_face is None:
        col_img, col_msg = st.columns([1, 2])
        with col_img:
            st.image(val.image, caption=f"Uploaded Input ({val.width}x{val.height})", use_container_width=True)
        with col_msg:
            st.warning(f"**Face Detection Notice:** {face_res.message}")
            st.info(
                "For reliable e-KYC verification, the system requires a detectable human face. "
                "Non-face images (documents, objects, landscapes) are safely rejected rather than forced through the classifier."
            )
        return

    engine = get_engine()
    res = engine.predict(face_res.cropped_face, threshold=threshold)

    # Verdict Banner
    if res.risk_tier == "LOW RISK":
        st.success(f"### ✅ {res.pred_label}  |  **{res.risk_tier}** — {res.risk_action}")
    elif res.risk_tier == "MEDIUM RISK":
        st.warning(f"### ⚠️ {res.pred_label}  |  **{res.risk_tier}** — {res.risk_action}")
    else:
        st.error(f"### 🚨 {res.pred_label}  |  **{res.risk_tier}** — {res.risk_action}")

    # Key KPI Metrics Row
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("P(AI-Generated)", f"{res.prob_fake * 100:.2f}%")
    m2.metric("P(Authentic Real)", f"{res.prob_real * 100:.2f}%")
    m3.metric("Decision Threshold", f"{res.threshold_used:.2f}")
    m4.metric("End-to-End Latency", f"{res.latency_ms:.1f} ms")

    st.progress(min(max(res.prob_fake, 0.0), 1.0), text=f"Synthetic Probability Score: {res.prob_fake * 100:.1f}%")
    st.caption(f"Face Detector: {face_res.message}")

    # 4-Column Visual Forensic Breakdown
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.image(face_res.annotated_image, caption="1. Input & Face Detection", use_container_width=True)
    with c2:
        st.image(face_res.cropped_face, caption="2. Cropped Face (Model Input)", use_container_width=True)
    with c3:
        st.image(res.gradcam_overlay, caption="3. Grad-CAM Artifact Heatmap", use_container_width=True)
    with c4:
        st.image(res.fft_spectrum, caption="4. 2D FFT Frequency Spectrum", use_container_width=True)


def main() -> None:
    cfg = load_app_config()
    bm = cfg["benchmark_metrics"]

    st.title("🛡️ AI-Generated Face Verification for e-KYC Fraud Prevention")
    st.caption(
        "GROUP 08 — Computer Vision Course Project (Fall 2026) | Cybersecurity & Digital Onboarding Screening | "
        "Trained on DS0001 (ArtiFact 50k, 13 Synthetic Generators)"
    )

    with st.sidebar:
        st.header("⚙️ e-KYC Controls")
        mode = st.radio(
            "Operating Point (Validation-Calibrated)",
            options=[
                f"Balanced Best-F1 (t = {cfg['threshold_best_f1']:.2f})",
                f"Strict Banking Low-FPR (t = {cfg['threshold_low_fpr']:.2f}, Prec 97.1%)",
            ],
            index=0,
        )
        threshold = cfg["threshold_best_f1"] if "Best-F1" in mode else cfg["threshold_low_fpr"]

        assume_cropped = st.checkbox(
            "Input is already a cropped face (skip detector)",
            value=False,
            help="Enable only when testing tightly cropped 200x200 dataset faces directly.",
        )

        st.divider()
        st.subheader("📊 Selected Model Card")
        st.markdown(
            f"""
- **Architecture:** `ResNet-50` (OPT-2 Fine-Tuned)
- **Test Accuracy:** `{bm['test_accuracy']*100:.2f}%`
- **Test F1 / ROC-AUC:** `{bm['test_f1']:.4f}` / `{bm['test_roc_auc']:.4f}`
- **Low-FPR Precision:** `{bm['low_fpr_precision']*100:.2f}%`
- **Model Size / CPU Speed:** `{bm['model_size_mb']} MB` / `{bm['cpu_ms_per_img']} ms`
            """
        )
        st.divider()
        st.caption(
            "**Privacy Notice:** Uploaded images are processed strictly in memory and never stored or used for biometric identification."
        )

    # Verify model loads cleanly before showing input tabs
    try:
        _ = get_engine()
    except FileNotFoundError as exc:
        st.error(str(exc))
        st.stop()

    tab_upload, tab_cam, tab_demo = st.tabs(
        ["📤 Upload Portrait", "📷 Live Webcam Capture", "🧪 Built-In Demo Gallery"]
    )

    with tab_upload:
        uploaded = st.file_uploader(
            "Upload a portrait photo (JPG, PNG, WEBP, BMP — max 15 MB)",
            type=None,  # allow any file so our validator demonstrates graceful rejection of invalid types!
            help="Try uploading a valid face photo, a non-face landscape, or a .txt file to verify error handling.",
        )
        if uploaded is not None:
            render_analysis(uploaded.read(), uploaded.name, threshold, assume_cropped)

    with tab_cam:
        cam_img = st.camera_input("Capture a live selfie for e-KYC screening")
        if cam_img is not None:
            render_analysis(cam_img.getvalue(), "webcam_capture.jpg", threshold, assume_cropped)

    with tab_demo:
        demo_dir = APP_DIR / "demo_samples"
        samples = sorted(p for p in demo_dir.glob("*") if p.is_file() and p.name != ".gitkeep")
        if not samples:
            st.info("No built-in demo images found in `07_app/demo_samples/` yet. Run STEP-015 or place sample images there.")
        else:
            choice = st.selectbox("Select a demo test image:", [p.name for p in samples])
            sample_path = demo_dir / choice
            is_cropped_sample = choice.startswith("ds0001_")
            if st.button("Run Forensic Verification on Selected Sample", type="primary"):
                render_analysis(
                    sample_path.read_bytes(),
                    sample_path.name,
                    threshold,
                    assume_cropped=(assume_cropped or is_cropped_sample),
                )


if __name__ == "__main__":
    main()
