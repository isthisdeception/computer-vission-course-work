# e-KYC AI Face Verification Application (`07_app/`)

Interactive computer vision application for screening authentic human portraits against AI-generated synthetic faces.

- **Live Deployment (Hugging Face Spaces — Gradio):** https://huggingface.co/spaces/isthisdeception/ekyc-ai-face-verification
- **Local Web App (Streamlit):** `streamlit run 07_app/app.py`

## Local Setup

1. Place `final_resnet50_ekyc.pt` (~90 MB) inside `05_models/exported/` (available from the [Hugging Face Space files](https://huggingface.co/spaces/isthisdeception/ekyc-ai-face-verification/tree/main)).
2. Install dependencies from the repository root:
   ```bash
   pip install -r requirements.txt
   ```
3. Run automated tests (8 scenarios covering real faces, AI faces, non-face rejection, corrupt files, and dual thresholds):
   ```bash
   pytest -v 07_app/test_app_pipeline.py
   ```
4. Launch locally:
   ```bash
   streamlit run 07_app/app.py
   ```

## Components

| File | Role |
|---|---|
| `app.py` | Local Streamlit interface (Upload, Webcam, Demo Gallery, dual calibrated thresholds) |
| `hf_space/` | Self-contained Gradio deployment bundle hosted on Hugging Face Spaces |
| `validator.py` | Rejects unsupported extensions, empty/corrupt files, oversized (>15 MB), and <48×48 images |
| `face_detector.py` | OpenCV Haar cascade face detector with 25%-margin cropping and non-face rejection |
| `inference.py` | `ResNet-50` inference engine with native PyTorch Grad-CAM (`layer4[-1]`) and 2D FFT spectrum |
| `model_config.json` | Frozen thresholds (`t=0.49` Best-F1, `t=0.75` Low-FPR), risk tiers, and benchmark metrics |
| `test_app_pipeline.py` | 8-scenario automated pytest suite (8/8 PASS, 203–347 ms end-to-end on CPU) |
| `uat_test_results.md` | Recorded UAT table and verification evidence (`fig16`–`fig18`) |
