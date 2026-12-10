# Final Model Selection, Explainability & Error Analysis (`STEP-015`)

> **Project:** AI-Generated Face Detection for Digital Identity Verification (e-KYC) and Fraud Prevention (`GROUP 08`)  
> **Owner:** Member 4 — Odito Al Nafiu (`0242310005101253`)  
> **Evidence Sources:** `06_evaluation/tables/table01`–`table05`, `06_evaluation/metrics/final_test_predictions.csv`, `06_evaluation/figures/xai/fig13`–`fig15`

---

## 1. Final Model Selection Rationale

Across **4 distinct model architectures spanning 3 methodological families** (`M1` Traditional CV RBF-SVM, `M2` ResNet-50, `M3` EfficientNet-B0, `M4` ViT-B/16) plus **3 controlled optimizations (`OPT-1`–`OPT-3`)**, we select **`ResNet-50` (`OPT-2` AdamW + CosineAnnealingLR + Label Smoothing + Robust Augmentation + Validation-Calibrated Thresholds)** as our final production e-KYC model:

| Selection Criterion | M1 (RBF-SVM) | M3 (EffNet-B0) | M4 (ViT-B/16) | **Selected: ResNet-50 (OPT-2)** |
|---|---:|---:|---:|---:|
| **Test Accuracy** | 74.39% | 89.27% | 90.76% | **93.37%** *(OPT-1: 93.75%)* |
| **Test F1-Score** | 0.7320 | 0.8896 | 0.9058 | **0.9331** *(OPT-1: 0.9373)* |
| **Test ROC-AUC** | 0.8177 | 0.9595 | 0.9695 | **0.9796** *(OPT-1: 0.9810)* |
| **Low-FPR (`t=0.75`) Precision** | — | — | — | **97.14%** (Recall 87.95%) |
| **Model Size** | — | **15.30 MB** | 327.30 MB | **89.69 MB** *(3.6× smaller than ViT)* |
| **GPU / CPU Latency** | 18.9 ms (CPU) | 7.95 ms (GPU) | 18.25 ms (GPU) | **6.17 ms (GPU) / 70.38 ms (CPU)** |

### Why ResNet-50 Wins Over Alternatives
1. **Highest Accuracy & Discriminative Power:** Outperforms Traditional CV (`+20.1%` F1), frozen pre-trained ResNet-50 (`+16.3%` F1), EfficientNet-B0 (`+4.4%` F1), and ViT-B/16 (`+2.7%` F1).
2. **Superior Industry Efficiency:** Achieves **2.9× faster GPU inference** and **3.6× smaller footprint** than ViT-B/16 while delivering **70.38 ms/image on standard CPU** — easily meeting our `< 500 ms` real-time e-KYC target without requiring GPU servers.
3. **Clean Spatial Interpretability:** Convolutional feature maps at `layer4[-1]` produce crisp, localized **Grad-CAM** heatmaps highlighting eye reflections, hairline boundaries, skin micro-texture, and background transitions for human e-KYC analysts.
4. **Dual e-KYC Operating Modes:** Validation-calibrated threshold `t = 0.49` maximizes overall F1 (`0.9331`), while `t = 0.75` raises Precision to **`97.14%`** for strict banking workflows where falsely rejecting legitimate customers is costly.

---

## 2. Quantitative Failure-Case Taxonomy (`Test n = 7,500`)

Out of `7,500` canonical test images (`3,750` Real + `3,750` Fake), the selected model makes **`497` total errors (`6.63%`)**:

- **False Positives (Real flagged as AI-Generated):** **`215 / 3,750` (`5.73%` FPR; `94.27%` Real Specificity)**.
  - Hardest FP examples (`DS0001_036782`, `DS0001_049079`, `DS0001_049087`, `DS0001_049291`, `DS0001_049273`, `P(Fake) = 0.977–0.986`) typically exhibit heavy beauty-filter smoothing, soft-focus blur, or harsh studio lighting that suppresses natural high-frequency skin texture — mimicking synthetic smoothness.
- **False Negatives (AI-Generated missed as Real):** **`282 / 3,750` (`7.52%` FNR; `92.48%` Fake Recall)**.
  - **93.3% of all False Negatives (`263 / 282`) originate from just 5 photorealistic / inpainting generators:**

| Generator | Paradigm | Test Count | Missed (FN) | Detection Rate | Root-Cause Analysis |
|---|---|---:|---:|---:|---|
| `stylegan3` | Alias-free GAN | 288 | **74** | 74.31% | Alias-free design eliminates classic GAN upsampling checkerboard artifacts |
| `stylegan2` | Style-based GAN | 288 | **59** | 79.51% | Highly realistic skin pores & lighting closely matching FFHQ real faces |
| `mat` | Transformer Inpainting | 289 | **54** | 81.31% | Partial inpainting preserves real camera pixels outside masked region |
| `projected_gan` | Feature-projected GAN | 288 | **43** | 85.07% | Multi-scale discriminator aligns mid-level texture statistics |
| `lama` | Fourier Inpainting | 289 | **33** | 88.58% | Localized inpainting leaves most real-image cues intact |
| **Other 8 Generators Combined** (`cips`, `face_synthetics`, `stargan`, `stable_diffusion`, `taming_transformer`, `sfhq`, `stylegan1`, `gansformer`) | Mixed | 2,308 | **19** | **99.18%** | Strong global spectral and semantic synthesis fingerprints |

---

## 3. Practical Limitations & Industry Mitigations

1. **Severe Compression + Blur Vulnerability (`OPT-2` Finding):** Simultaneous heavy Gaussian blur (`r = 0.8`) and JPEG `q = 60` compression reduces test accuracy to `55.76%` (`AUC = 0.7089`) because aggressive blurring erases high-frequency camera texture from real faces, pushing them into the synthetic class (`98.8%` recall, high FPR). *Mitigation:* Enforce minimum image sharpness/resolution gates at e-KYC capture time and route medium-confidence scores (`0.35–0.75`) to human review.
2. **Unseen-Generator Generalization Gap (`ABL-1B` Finding):** Holding out `stable_diffusion` and `stylegan3` completely from training lowers test accuracy from `94.33%` (seen 11 generators) to `56.76%` (`AUC = 0.6168`). *Mitigation:* Periodic continual fine-tuning on newly released generators and combining visual detectors with cryptographic/liveness checks in production e-KYC.
3. **Cropped-Face Domain Shift:** `DS0001` consists of `200×200` cropped faces. *Mitigation:* Our deployed Streamlit app (`07_app/face_detector.py`) automatically detects and crops faces with a 25% margin before inference, and safely rejects non-face uploads.
4. **Demographic Fairness:** Because `DS0001` real faces inherit web/celebrity corpus distributions (FFHQ/CelebA-HQ), subgroup fairness auditing (e.g., on FairFace) is recommended before regulated financial deployment.
