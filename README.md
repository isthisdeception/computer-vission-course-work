# AI-Generated Face Detection for e-KYC Fraud Prevention

End-to-end computer vision pipeline and web application for screening authentic human portraits against AI-generated synthetic faces in digital identity verification (e-KYC) workflows.

**Live Demo (Hugging Face Spaces):** https://huggingface.co/spaces/isthisdeception/ekyc-ai-face-verification  
**Dataset:** ArtiFact Face Subset (`DS0001`, 50,000 images across 13 synthetic generators, MIT License)  
**Group:** GROUP 08 (Fall 2026 Computer Vision Course Project)

---

## Live Application Preview

![e-KYC Application Output on Stable Diffusion Sample](06_evaluation/figures/app/fig17_app_fake_prediction_gradcam.png)

The deployed application validates uploaded or webcam portraits, crops the primary face via OpenCV to align with the training domain, runs calibrated `ResNet-50` inference, and renders both a native PyTorch **Grad-CAM** heatmap (`layer4[-1]`) and a **2D FFT** log-magnitude spectrum. Non-face images, corrupted payloads, and unsupported file types are rejected cleanly without crashing.

---

## Benchmark Results (Canonical Test Set, n = 7,500)

All models were trained and evaluated on the same leak-free stratified split (`35,000` train / `7,500` validation / `7,500` test, verified `0` MD5 and path overlap across splits).

| ID | Model | Family | Params | Size | Test Acc | Precision | Recall | Test F1 | ROC-AUC | Latency |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `M1` | RBF-SVM (46 FFT + LBP + Color features) | Traditional CV | — | — | 74.39% | 76.76% | 69.95% | 0.7320 | 0.8177 | 18.9 ms (CPU) |
| `M2a` | ResNet-50 (Frozen ImageNet probe) | Classic CNN | 23.51M | 89.7 MB | 76.97% | 76.87% | 77.17% | 0.7702 | 0.8499 | — |
| `M2b` | ResNet-50 (Full fine-tuned baseline) | Classic CNN | 23.51M | 89.7 MB | 91.31% | 90.96% | 91.73% | 0.9134 | 0.9726 | 6.3 ms (GPU) |
| `M3` | EfficientNet-B0 | Lightweight CNN | 4.01M | 15.3 MB | 89.27% | 91.61% | 86.45% | 0.8896 | 0.9595 | 8.0 ms (GPU) |
| `M4` | ViT-B/16 | Vision Transformer | 85.80M | 327.3 MB | 90.76% | 92.42% | 88.80% | 0.9058 | 0.9695 | 18.3 ms (GPU) |
| `OPT-1` | ResNet-50 (`AdamW` + Cosine LR + LS) | Classic CNN | 23.51M | 89.7 MB | **93.75%** | 93.97% | **93.49%** | **0.9373** | **0.9810** | 6.2 ms (GPU) / 70.4 ms (CPU) |
| `FINAL` | **ResNet-50 (`OPT-2` Robust + Calib `t=0.49`)** | **Selected Model** | 23.51M | 89.7 MB | 93.37% | 94.16% | 92.48% | 0.9331 | 0.9796 | 6.2 ms (GPU) / 70.4 ms (CPU) |
| `OPT-3` | ResNet-50 (`OPT-2` Strict Low-FPR `t=0.75`) | Banking Operating Point | 23.51M | 89.7 MB | 92.68% | **97.14%** | 87.95% | 0.9232 | 0.9796 | 6.2 ms (GPU) / 70.4 ms (CPU) |

![4-Model Baseline Comparison](06_evaluation/figures/models/fig08_baseline_model_comparison.png)

---

## Key Empirical Findings & Limitations

- **Domain Fine-Tuning vs. Frozen Features:** Unfreezing `ResNet-50` improved Test F1 by **+14.32 percentage points** over a frozen ImageNet linear probe (`0.7702` → `0.9134`), confirming that generic object features do not capture subtle generative synthesis artifacts.
- **Per-Generator Spread:** Across the 13 synthetic generators in `DS0001`, detection reached `99–100%` on `cips`, `face_synthetics`, `stargan`, `stable_diffusion`, and `taming_transformer`, while photorealistic GANs and partial inpainting models accounted for 93.3% of all false negatives (`stylegan3`: 74.3%, `stylegan2`: 79.5%, `mat`: 81.3%, `projected_gan`: 85.1%, `lama`: 88.6%).
- **Compression + Blur Sensitivity (Controlled Ablation):** Applying simultaneous strong Gaussian blur (`r=0.8`) and JPEG `q=60` compression dropped test accuracy to `55.8%` (`AUC=0.709`) because aggressive blurring removes high-frequency skin texture from real faces, pushing them toward the smoother synthetic distribution.
- **Unseen-Generator Generalization Gap:** Holding out `stable_diffusion` and `stylegan3` completely during training reduced accuracy from `94.33%` (11 seen generators) to `56.76%` (`AUC=0.6168`), underscoring the need for continual retraining and multi-signal liveness checks in production e-KYC.

![Grad-CAM Explainability on Correct Predictions](06_evaluation/figures/xai/fig13_gradcam_correct_predictions.png)

---

## Quickstart (Local App & Tests)

1. Clone the repository and install dependencies:
   ```bash
   git clone https://github.com/isthisdeception/computer-vission-course-work.git
   cd computer-vission-course-work
   pip install -r requirements.txt
   ```
2. Download the trained ResNet-50 checkpoint (`final_resnet50_ekyc.pt`, ~90 MB) from the [Hugging Face Space files](https://huggingface.co/spaces/isthisdeception/ekyc-ai-face-verification/tree/main) and place it at:
   ```text
   05_models/exported/final_resnet50_ekyc.pt
   ```
3. Run the automated verification suite (preprocessing + 8-scenario app UAT):
   ```bash
   pytest -v 03_preprocessing/test_transforms.py 07_app/test_app_pipeline.py
   ```
4. Launch the local Streamlit interface:
   ```bash
   streamlit run 07_app/app.py
   ```

---

## Repository Structure

```text
├── 01_management/          # Team charter, contributions CSV, AI usage compliance log
├── 02_data/                # DS0001 dataset card, MIT license, index CSV, EDA reports, frozen splits
├── 03_preprocessing/       # Leak-free split generator, transforms, PyTorch Dataset, unit tests
├── 04_notebooks/           # Reproducible Kaggle notebooks (01 audit -> 08 Grad-CAM & FFT XAI)
├── 05_models/              # Handcrafted feature extractor, shared PyTorch trainer, experiment registry
├── 06_evaluation/          # JSON metrics, comparison tables (table01-05), curves, figures (fig01-18)
├── 07_app/                 # Local Streamlit app, Gradio HF Spaces bundle, face cropper, validator, UAT
├── 08_report/              # Final project report source and PDF
├── 09_presentation/        # Presentation outline and speaker notes
├── src/                    # Global deterministic seeding and Kaggle-GitHub sync utilities
├── PROJECT_EXECUTION_BLUEPRINT.md
├── PROGRESS_TRACKER.md
├── requirements.txt
└── LICENSE
```

Raw dataset images (`DS0001` on Kaggle: `isthisdeception/ds0001-artifact-face-subset`) and large model weights (`*.pt`) are excluded via `.gitignore`.

---

## Contributors (GROUP 08)

| Member | Student ID | Primary Focus |
|---|---|---|
| Md Assaduzzaman | `0242310005101233` | Problem framing, `DS0001` audit & license review, leak-free splits |
| Khadijatul Kobra Keya | `0242310005101223` | Visual EDA, preprocessing, training-only augmentation pipeline |
| Mymuna Ibnat Priota | `0242310005101804` | Multi-family modeling (`M1` RBF-SVM, `M2` ResNet-50, `M3` EfficientNet-B0, `M4` ViT-B/16) |
| Odito Al Nafiu | `0242310005101253` | Optimizations (`OPT-1`–`OPT-3`), ablations, per-generator evaluation, Grad-CAM & FFT XAI |
| Ishrat Jahan | `0242310005101164` | Vision application (`Streamlit` & `Gradio`), face-crop integration, UAT & HF Spaces deploy |

---

## License

Released under the [MIT License](./LICENSE). Dataset imagery (`DS0001`, ArtiFact Face Subset; Rahman et al., 2023) is used under its original MIT License (`02_data/DS0001_LICENSE.txt`).
