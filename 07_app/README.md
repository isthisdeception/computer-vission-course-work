# 07_app — Industry-Oriented Streamlit e-KYC Vision Application (`GROUP 08`)

Interactive Computer Vision application for **AI-Generated Face Detection in Digital Identity Verification (e-KYC)**.

## Quick Launch (3 Steps)

1. Ensure the trained model weights exist locally at:
   `05_models/exported/final_resnet50_ekyc.pt` *(downloaded from Kaggle Output of `STEP-011..014`; ignored by Git)*.
2. Install required packages (if not already installed):
   ```bash
   pip install -r requirements.txt
   ```
3. Launch the Streamlit application from the repository root:
   ```bash
   streamlit run 07_app/app.py
   ```

## Application Modules
- `app.py` — Streamlit UI with **Upload Portrait**, **Live Webcam Capture**, and **Built-In Demo Gallery** tabs, dual e-KYC operating points (`t=0.49` Best-F1 / `t=0.75` Low-FPR), and 4-panel visual forensic breakdown.
- `validator.py` — Rejects unsupported formats, 0-byte files, >15 MB uploads, corrupted bytes, and <48×48 images without crashing.
- `face_detector.py` — Automatic OpenCV face detection & 25%-margin cropping to align real-world portraits with the `DS0001` cropped-face domain (plus clean rejection of non-face images).
- `inference.py` — CPU/GPU ResNet-50 inference engine + native PyTorch **Grad-CAM** (`layer4[-1]`) + **2D FFT** spectrum generator + millisecond latency timer.
- `model_config.json` — Frozen model metadata, calibrated thresholds, risk tiers, and benchmark metrics.
