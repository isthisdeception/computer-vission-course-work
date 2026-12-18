# PROGRESS TRACKER — Computer Vision Course Project (Fall 2026)

> **Single Source of Truth:** `https://github.com/isthisdeception/computer-vission-course-work`  
> **Blueprint:** [`PROJECT_EXECUTION_BLUEPRINT.md`](./PROJECT_EXECUTION_BLUEPRINT.md)  
> **Final Deadline:** Monday, 14 December 2026

Update each row immediately after completing a step's Verification Checklist and pushing to GitHub.

| Step | Sheet Milestone | Title | Owner | Target Date | Status | Commit / Evidence |
|---|---|---|---|---|---|---|
| `STEP-001` | M1 (Due 18 Nov — Catch-up) | Team Charter, Industry Problem & Scope Lock | M1 Md Assaduzzaman + All | Nov 25–26 | `DONE` | `01_management/team_charter.md` (2026-11-25) |
| `STEP-002` | M1 (Due 18 Nov — Catch-up) | Repository Skeleton, Registries & Environment Setup | M5 Ishrat Jahan + All | Nov 25–26 | `DONE` | Repo skeleton, registries, `requirements.txt`, `src/seed.py` (2026-11-25) |
| `STEP-003` | M2 (Due 22 Nov — Catch-up) | Kaggle `DS0001` Verification, License & Master Index CSV | M1 Md Assaduzzaman | Nov 26 | `DONE` | `ds0001_index.csv` (50k, 0 corrupt) pushed from Kaggle (2026-11-25) |
| `STEP-004` | M3 (Due **Fri, 27 Nov**) | Visual EDA: Distributions, Image Stats & Sample Grids | M2 Khadijatul Kobra Keya | Nov 26–27 | `DONE` | `fig01`–`fig05`, `eda_summary.json`, `eda_report.md` pushed from Kaggle (2026-11-25) |
| `STEP-005` | M3 (Due **Fri, 27 Nov**) | Leak-Free Stratified Train/Val/Test Split (70/15/15) | M1 + M2 | Nov 27 | `DONE` | `ds0001_split_v1.csv` & `ds0001_unseen_gen_split.csv` verified 0-leakage (2026-11-26) |
| `STEP-006` | M3 (Due **Fri, 27 Nov**) | Preprocessing & Training-Only Augmentation Pipeline | M2 Khadijatul Kobra Keya | Nov 27 | `DONE` | `transforms.py`, `dataset.py`, pytest PASS + `fig06` (2026-11-25) |
| `STEP-007` | M4 (Due **Thu, 03 Dec**) | Model 1 (Traditional CV Baseline): FFT/DCT + LBP + SVM/RF | M3 Mymuna Ibnat Priota | Nov 29 | `DONE` | RBF-SVM (FFT+LBP+Color) Test F1=0.732 AUC=0.8177 (2026-12-10) |
| `STEP-008` | M4 (Due **Thu, 03 Dec**) | Model 2 (CNN): ResNet-50 Frozen Baseline vs. Fine-Tuned | M3 Mymuna Ibnat Priota | Nov 30 | `DONE` | Frozen F1=0.7702 -> Fine-Tuned F1=0.9134 AUC=0.9726 (2026-12-10) |
| `STEP-009` | M4 (Due **Thu, 03 Dec**) | Model 3 (Lightweight CNN): EfficientNet-B0 | M3 Mymuna Ibnat Priota | Dec 01 | `DONE` | Test F1=0.8896 AUC=0.9595 (15.3 MB, 2026-12-10) |
| `STEP-010` | M4 (Due **Thu, 03 Dec**) | Model 4 (Vision Transformer): ViT-B/16 & 4-Model Baseline Table | M3 Mymuna Ibnat Priota | Dec 02–03 | `DONE` | ViT Test F1=0.9058 AUC=0.9695 + table01 & fig08 (2026-12-10) |
| `STEP-011` | M5 (Due **Mon, 07 Dec**) | Optimization 1: Optimizer & Learning Rate Schedule | M4 Odito Al Nafiu | Dec 04 | `DONE` | AdamW+CosineLR Clean F1=0.9373 AUC=0.981 (2026-12-10) |
| `STEP-012` | M5 (Due **Mon, 07 Dec**) | Optimization 2: Robustness-Aware Training Augmentation | M4 Odito Al Nafiu | Dec 05 | `DONE` | Degraded F1 0.6939->0.6908 + fig09 (2026-12-10) |
| `STEP-013` | M5 (Due **Mon, 07 Dec**) | Optimization 3 & Controlled Ablation Study | M4 Odito Al Nafiu | Dec 06 | `DONE` | Calib t=0.49 + Unseen-Gen F1=0.2989 + table02/03/fig10 (2026-12-10) |
| `STEP-014` | M5 (Due **Mon, 07 Dec**) | Final Test Evaluation, Per-Generator Breakdown & Latency | M4 Odito Al Nafiu | Dec 07 | `DONE` | table04/05, fig11/12, GPU 6.172ms / CPU 70.38ms (2026-12-10) |
| `STEP-015` | M5 (Due **Mon, 07 Dec**) | Explainability (Grad-CAM + FFT), Error Analysis & Model Selection | M4 Odito Al Nafiu | Dec 07 | `DONE` | fig13-fig15, error analysis & demo samples pushed from Kaggle (2026-12-10) |
| `STEP-016` | M6 (Due **Fri, 11 Dec**) | Export Final Model, Face-Crop Engine & Input Validator | M5 Ishrat Jahan | Dec 09 | `DONE` | `model_config.json`, `validator.py`, `face_detector.py`, `inference.py` + `final_resnet50_ekyc.pt` (2026-12-10) |
| `STEP-017` | M6 (Due **Fri, 11 Dec**) | Build Streamlit Industry e-KYC Vision Application | M5 Ishrat Jahan | Dec 10–11 | `DONE` | `07_app/app.py` (Upload / Webcam / Demo Gallery + Grad-CAM + FFT + Error Handling) (2026-12-10) |
| `STEP-018` | M7 (Due **Sun, 13 Dec**) | End-to-End App Testing, Screenshots & Live Demo Rehearsal | M5 Ishrat Jahan + All | Dec 12 | `DONE` | 8/8 pytest PASS (203-347 ms CPU), fig16-fig18 & `uat_test_results.md` (2026-12-10) |
| `STEP-019` | M7 (Due **Sun, 13 Dec**) | Compile 17-Section Final Project Report (PDF) & AI Declaration | All 5 Members | Dec 12–13 | `DONE` | `08_report/Final_CV_Project_Report.pdf` (DIU Official Cover Sheet CSE437 Sec H + all 17 mandatory sections, 13 tables, 20 figures, verified) (2026-12-18) |
| `STEP-020` | Final (**Mon, 14 Dec**) | Prepare Presentation Deck (5-ID Footers), Final Audit & Submit | All 5 Members | Dec 13–14 | `DONE` | `09_presentation/GROUP08_CV_Presentation.{pptx,pdf}` (16 slides Detailed) & `GROUP08_CV_Presentation_Visual.{pptx,pdf}` (22 slides Balanced Visual-First) + `speaker_script_and_qa.md` (2026-12-18) |

---

## Gate Summary

- [x] **GATE 1 (After `STEP-002`):** Team charter ratified, repo skeleton pushed, AI usage log active. *(PASS — 2026-11-25)*
- [x] **GATE 2 (After `STEP-006`):** `DS0001` verified, visual EDA complete, zero-leakage split locked, training-only augmentation verified. *(PASS — 2026-11-25)*
- [x] **GATE 3 (After `STEP-010`):** 4 distinct models across 3 families trained & logged reproducibly. *(PASS — 2026-12-10)*
- [x] **GATE 4 (After `STEP-015`):** 3 optimizations + ablation + test metrics + Grad-CAM + failure cases finalized; winning model selected. *(PASS — 2026-12-10)*
- [x] **GATE 5 (After `STEP-018`):** Working Streamlit app verified on real, AI-generated, uncropped, and invalid inputs. *(PASS — 2026-12-10)*
- [x] **GATE 6 (After `STEP-020`):** 17-section PDF report ready (`08_report/Final_CV_Project_Report.pdf`); both Detailed (16s) & Balanced Visual-First (22s) slide decks ready with DIU Cover & highlighted presenter footers; AI usage strictly `< 25%` (~15%). *(PASS — 2026-12-18)*
