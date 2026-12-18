# Presentation Speaker Script, Slide Ownership & Q&A Prep (`GROUP 08`)

> **Slide Deck:** [`09_presentation/GROUP08_CV_Presentation.pptx`](./GROUP08_CV_Presentation.pptx) & [`GROUP08_CV_Presentation.pdf`](./GROUP08_CV_Presentation.pdf) (16 Slides · 16:9 Widescreen · Highlighted Per-Slide Presenter Footers)  
> **Live Demo URL:** https://huggingface.co/spaces/isthisdeception/ekyc-ai-face-verification  
> **Local Demo Backup:** `streamlit run 07_app/app.py`  
> **Reminder (Assignment Section 8):** Bring slides to the in-class presentation; **do NOT submit the presentation file** (submit ONLY the Final PDF Report).

---

## Speaker Time Allocation (~12–14 Minutes Total)

| Speaker | Slides | Duration | Core Focus |
|---|---|---|---|
| **Member 1 — Md Assaduzzaman** (`0242310005101233`) | Slides 1–4 | ~2.5 min | Cover (Course & Instructor), Team/Contents, e-KYC Problem, KPIs & `DS0001` dataset |
| **Member 2 — Khadijatul Kobra Keya** (`0242310005101223`) | Slides 5–6 | ~2.0 min | Visual EDA, blur/FFT discoveries, leak-free 70/15/15 splits & training-only augmentation |
| **Member 3 — Mymuna Ibnat Priota** (`0242310005101804`) | Slides 7–8 | ~2.0 min | 4 models across 3 families (Traditional CV, CNNs, ViT), Frozen vs. Fine-tuned ResNet-50 |
| **Member 4 — Odito Al Nafiu** (`0242310005101253`) | Slides 9–13 | ~3.5 min | `OPT-1`–`OPT-3`, Ablations (`ABL-1A/B`), 13-generator breakdown, Grad-CAM, FFT & Failure Cases |
| **Member 5 — Ishrat Jahan** (`0242310005101164`) | Slides 14–15 | ~2.5 min | **Live Hugging Face / Streamlit Demo**, 8/8 UAT results, Industry benefits, limitations & roadmap |
| **All 5 Members** | Slide 16 | ~1.0 min | Individual contributions, AI Usage Declaration (`< 25%`), and Q&A |

---

## Slide-by-Slide Key Talking Points

- **Slide 1 (M1):** Introduce `GROUP 08`, all 5 members, the Cybersecurity / Finance e-KYC domain, and our single multi-generator dataset `DS0001`.
- **Slide 2 (M1):** Explain why synthetic AI faces break digital onboarding (EXIF metadata gets stripped; humans guess near chance), introduce the 5-stage system architecture, and highlight that we met every KPI (`0.9331` F1, `97.14%` strict precision, `70.4 ms` CPU).
- **Slide 3 (M1):** Present `DS0001` (50,000 balanced 200×200 faces, 13 diverse generators, MIT license, `0` corrupt, `0` duplicate MD5s). Point out the crucial domain insight: `DS0001` has cropped faces, so our live app uses OpenCV face detection + 25% cropping.
- **Slide 4 (M2):** Walk through `fig01` (exact 50/50 split & 13 balanced generators) and `fig03` (dark/bright/blurry/color-cast variations). Highlight the real EDA discovery: brightness is nearly identical (`0.458` vs. `0.449`), but **real faces have nearly 2× higher median Laplacian sharpness** (`0.0085` vs. `0.0046`).
- **Slide 5 (M2):** Show `fig05` (2D FFT high-frequency tail: Real `1.488`, All Fake `1.266`, Stable Diffusion `1.778` — different generators leave opposite spectral footprints!). Explain leak-free 70/15/15 splits (`0` MD5 overlap) and strictly training-only augmentation (`fig06`, 7/7 pytest PASS).
- **Slide 6 (M3):** Contrast the **3 distinct families**: (1) Traditional CV 46 FFT+LBP+Color features → RBF-SVM/RF, (2) CNNs (`ResNet-50` Frozen vs. Fine-tuned + lightweight `EfficientNet-B0`), (3) Vision Transformer (`ViT-B/16`). Emphasize strict validation-only checkpoint selection (`SEED=42`).
- **Slide 7 (M3):** Walk through `table01` & `fig08`: `M1` RBF-SVM (`0.7320` F1), `M2a` Frozen ResNet-50 (`0.7702` F1) → **`M2b` Fine-Tuned ResNet-50 (`0.9134` F1, `+14.32%` jump!)**, beating `EfficientNet-B0` (`0.8896`, 15.3 MB) and `ViT-B/16` (`0.9058`, 327 MB, 2.9× slower).
- **Slide 8 (M4):** Present all **3 optimizations before vs. after**: `OPT-1` AdamW + Cosine LR + Label Smoothing boosts Clean Acc from `91.31% → 93.75%` (`0.9810` AUC); `OPT-2` tests real-world JPEG+Blur degradation (`fig09`); `OPT-3` calibrates e-KYC thresholds strictly on Val (`t=0.49` Best-F1; **`t=0.75` raises Precision to `97.14%` at `2.59%` FPR**, `fig10`).
- **Slide 9 (M4):** Discuss both controlled ablations honestly: heavy simultaneous blur+JPEG drops accuracy to `55.8%`, and unseen-generator hold-out (`stable_diffusion` + `stylegan3`) drops accuracy from `94.33% → 56.76%` (`AUC 0.617`). Highlight `fig11` (74% fewer errors than `M1`) and fast hardware latency (`6.17 ms` GPU / `70.38 ms` CPU).
- **Slide 10 (M4):** Walk through `fig12` across all 13 generators: `98–100%` on 8 generators (`cips`, `stargan`, `face_synthetics`, `stable_diffusion`, `taming_transformer`, etc.) vs. harder alias-free `stylegan3` (`74.3%`) and partial inpainting `mat` (`81.3%`).
- **Slide 11 (M4):** Show `fig13` (Grad-CAM on `layer4[-1]`) & `fig15` (2D FFT). Explain how analysts verify *where* the model looked (eyes, hairline, skin micro-texture) plus spectral evidence.
- **Slide 12 (M4):** Present `fig14` (hardest FP & FN): `215` FP caused by beauty-filter/soft-focus real portraits; `282` FN where `93.3%` come from top 5 photorealistic/inpainting generators. Explain 3-tier e-KYC routing (`Approve / Review / Reject`) as practical risk control.
- **Slide 13 (M5 — LIVE DEMO):** Open https://huggingface.co/spaces/isthisdeception/ekyc-ai-face-verification (or local `streamlit run 07_app/app.py` backup). Demo: (1) Real face → `LOW RISK`, (2) Stable Diffusion face → `HIGH RISK` + Grad-CAM + FFT, (3) Non-face landscape / `.txt` file → clean warning banner, (4) Switch Balanced vs. Strict Banking `t=0.75`.
- **Slide 14 (M5):** Summarize industry benefits, honest validated limitations, and concrete next steps (dual-stream spatial+frequency fusion, FairFace bias audit, active sharpness capture gate).
- **Slide 15 (All):** Confirm each member's verified 20% contribution, transparently state AI Usage Declaration (`< 25%` policy compliance), and open for Q&A.

---

## Likely Examiner Q&A (Quick Cheat Sheet)

1. **Q: Why did you choose ResNet-50 over ViT-B/16?**  
   *A:* ResNet-50 achieved higher Test F1 (`0.9134` vs `0.9058`) and ROC-AUC (`0.9726` vs `0.9695`) while being **3.6× smaller (`89.7 MB` vs `327.3 MB`)** and **2.9× faster (`6.3 ms` vs `18.3 ms` GPU; `70.4 ms` CPU)** — crucial for low-cost e-KYC deployment. Convolutional layers also excel at local pixel-level synthesis artifacts.
2. **Q: Why did accuracy drop on the degraded JPEG+Blur test even after OPT-2?**  
   *A:* Simultaneous strong Gaussian blur (`r=0.8`) and JPEG `q=60` erases high-frequency skin pores from real portraits, shifting them toward the smoother synthetic texture distribution (Recall stayed `98.8%`, but real FPs rose). In production e-KYC, this motivates a pre-inference Laplacian sharpness quality gate rather than relying on augmentation alone.
3. **Q: Why did unseen-generator accuracy drop to 56.76% in ABL-1B?**  
   *A:* Holding out `stable_diffusion` (Diffusion) and `stylegan3` (alias-free GAN) removes entire generator paradigms from training. Different generators produce distinct spectral footprints (as shown in `fig05`), proving that single-snapshot classifiers need continual fine-tuning and multi-layer liveness verification in real banking.
4. **Q: How did you guarantee zero data leakage?**  
   *A:* We audited all 50,000 images with MD5 hashes (`0` duplicates), performed joint `(label, generator)` stratified splitting (`SEED=42`), enforced strictly training-only augmentation (`pytest` verified deterministic eval transforms), and calibrated `OPT-3` thresholds strictly on Validation before touching Test.
5. **Q: What happens if a user uploads an uncropped full-body photo or a `.pdf` file?**  
   *A:* `validator.py` immediately rejects non-image extensions, 0-byte, >15 MB, and corrupted bytes; `face_detector.py` detects and crops the primary face with a 25% margin (aligning to `DS0001`), and safely rejects non-face images with a clear UI warning instead of guessing.
