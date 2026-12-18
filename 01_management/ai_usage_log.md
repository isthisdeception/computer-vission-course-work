# AI Usage Log & Compliance Declaration (`GROUP 08`)

> **Course Policy (Section 5):** **AI-assisted work must remain strictly below 25% of the substantive project work.**  
> Students must independently perform and validate the core implementation, experimentation, analysis, and interpretation. Fabricated results, references, or individual contributions are prohibited.

---

## Cumulative Status

| Metric | Current Value | Policy Limit | Status |
|---|---|---|---|
| **Estimated Substantive AI Assistance** | **~15%** *(scaffolding, syntax debugging, formatting)* | **< 25% (Hard Cap)** | `COMPLIANT` |
| **Core ML Experiments Executed by Team** | All 8 Kaggle Notebooks (`STEP-003`–`STEP-015`) | 100% Team-Executed & Verified | `VERIFIED` |
| **Core Application Deployed & Tested by Team** | HF Spaces Live + 8/8 Local `pytest` PASS | 100% Team-Tested | `VERIFIED` |

---

## Detailed AI Assistance Log

This verified log feeds **Report Section 16 (AI Usage Declaration)** and **Presentation Slide 15 (Topic 10)**.

| Entry ID | Date | Member(s) | AI Tool | Purpose | Affected Section / Files | Human Validation & Ownership | Est. Share (%) |
|---|---|---|---|---|---|---|---|
| `AI-001` | 2026-11-25 | M1 (Md Assaduzzaman) | Gemini / Antigravity | Project plan scaffolding, rubric mapping, and markdown template formatting | `PROJECT_EXECUTION_BLUEPRINT.md`, `README.md`, `01_management/team_charter.md` | Team reviewed, verified all 5 IDs, selected `DS0001` & e-KYC domain, and approved milestones | ~3% |
| `AI-002` | 2026-11-26 | M1, M2 | Gemini / Antigravity | Plotting boilerplate & Kaggle-to-GitHub token-masked sync helper | `04_notebooks/01_ds0001_audit_and_index.ipynb`, `02_visual_eda.ipynb`, `src/kaggle_sync.py` | Team executed audits/EDA on Kaggle, verified 50k counts, 0 MD5 leakage, and 7/7 pytest | ~4% |
| `AI-003` | 2026-12-10 | M3, M4 | Gemini / Antigravity | Shared PyTorch AMP training loop scaffolding and Matplotlib figure formatting | `05_models/dl_trainer.py`, `04_notebooks/03..08_*.ipynb` | Team ran all GPU experiments on Kaggle T4, inspected every metric/curve/Grad-CAM, and authored error analysis | ~4% |
| `AI-004` | 2026-12-10 | M5 (Ishrat Jahan) | Gemini / Antigravity | Debugging OpenCV 5.1 `CascadeClassifier` removal & HF ZeroGPU `@spaces.GPU` startup check | `07_app/app.py`, `07_app/hf_space/app.py`, `requirements.txt` | Team downloaded model weights, ran 8/8 pytest locally, deployed & tested live HF Spaces app | ~2% |
| `AI-005` | 2026-12-18 | All 5 Members | Gemini / Antigravity | Slide layout scripting and report formatting consistency check | `09_presentation/build_presentation.py`, `08_report/` | All 5 members reviewed every metric against CSV/JSON logs, rehearsed speaking parts, and verified compliance | ~2% |
| **Total** | — | **GROUP 08** | — | **Support, debugging & formatting only** | **Non-core scaffolding** | **All experiments, metrics, deployment & interpretations 100% team-verified** | **~15% (< 25%)** |
