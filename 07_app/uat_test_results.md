# End-to-End Application UAT Results (`STEP-018`)

> **Owner:** Member 5 — Ishrat Jahan (`0242310005101164`) | **Date Verified:** `2026-12-10`  
> **Runtime:** Local CPU (`05_models/exported/final_resnet50_ekyc.pt`) | **Automated Suite:** `pytest -v 07_app/test_app_pipeline.py` (8/8 PASS)

| Test ID | Input Scenario | Expected Behavior | Observed Result | Status |
|---|---|---|---|---|
| `T01` | Valid Real Face (`ds0001_real_sample_1.jpg`) | Authentic Real / LOW RISK | Authentic Human Face (P_fake=0.0014, LOW RISK, 237.4 ms) | **PASS** |
| `T02` | Valid Real Face #2 (`ds0001_real_sample_2.jpg`) | Authentic Real / LOW RISK | Authentic Human Face (P_fake=0.0022, LOW RISK, 346.9 ms) | **PASS** |
| `T03` | Valid AI Face (`ds0001_fake_stable_diffusion.jpg`) | AI-Generated / HIGH RISK | Suspected AI-Generated Face (P_fake=0.9980, HIGH RISK, 281.2 ms) | **PASS** |
| `T04` | Valid AI Face (`ds0001_fake_stylegan2.jpg`) | AI-Generated / HIGH RISK | Suspected AI-Generated Face (P_fake=0.9976, HIGH RISK, 203.3 ms) | **PASS** |
| `T05` | Non-Face Landscape (`invalid_non_face_landscape.png`) | Graceful no-face warning | face_found=False; warning returned (zero crash) | **PASS** |
| `T06` | Unsupported Extension (`notes.txt` / `doc.pdf`) | Rejected with clean error | ok=False; 'Unsupported file type '.txt'. Allowed formats: .bmp, .jpeg, .jpg, .png, .webp.' | **PASS** |
| `T07` | Corrupted `.jpg` & 0-byte empty file | Rejected with clean error | ok=False; 'Corrupted or unreadable image file (UnidentifiedImageError). Please upload a valid JPG/PNG image.' | **PASS** |
| `T08` | Tiny 24x24 image & Strict Low-FPR Mode (`t=0.75`) | Tiny rejected; strict mode works | tiny ok=False; strict t=0.75 -> Suspected AI-Generated Face (0.9980) | **PASS** |

## Generated Visual Evidence (`06_evaluation/figures/app/`)
- `fig16_app_real_prediction.png` — Authentic Real face verification (T01) with Grad-CAM & 2D FFT
- `fig17_app_fake_prediction_gradcam.png` — AI-Generated (Stable Diffusion) detection (T03) with Grad-CAM & 2D FFT
- `fig18_app_invalid_input_handling.png` — Graceful rejection of non-face, unsupported, and corrupted uploads (T05–T07)
