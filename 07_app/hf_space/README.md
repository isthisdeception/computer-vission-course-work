---
title: e-KYC AI Face Verification (GROUP 08)
emoji: 🛡️
colorFrom: green
colorTo: blue
sdk: streamlit
sdk_version: 1.41.1
app_file: app.py
pinned: false
license: mit
---

# AI-Generated Face Detection for Digital Identity Verification (e-KYC)

**GROUP 08 — Computer Vision Project-Based Assignment (Fall 2026)**  
**Source Repository:** https://github.com/isthisdeception/computer-vission-course-work

## Features
- **Trained Model:** Fine-tuned `ResNet-50` (`OPT-2` AdamW + CosineAnnealingLR + Label Smoothing + Robustness Augmentation) trained on `DS0001` (ArtiFact 50,000 faces across 13 synthetic generators, MIT License).
- **Benchmark Performance (Canonical Test n=7,500):** `93.37%` Accuracy · `0.9331` F1 · `0.9796` ROC-AUC · `97.14%` Precision at Strict Low-FPR (`t=0.75`).
- **End-to-End Pipeline:** Input validation → Automatic OpenCV Face Detection & 25%-margin Cropping → Calibrated Inference → Native PyTorch **Grad-CAM** Heatmap + **2D FFT** Frequency Spectrum.
- **Privacy Notice:** Uploaded photos are processed strictly in memory and never stored.
