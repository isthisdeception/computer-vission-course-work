"""Build the CSE437 Computer Vision Project Report PDF.

Generates `08_report/Final_CV_Project_Report.pdf` via Headless Chrome:
  - Page 1: Official DIU Assignment Evaluation Sheet (kept 100% identical to
            the DIU rubric cover template).
  - Pages 2+: Classic academic serif layout (LaTeX/IEEE booktabs style) covering
              all 16 body sections, tables, figures, and references.
"""
from __future__ import annotations

import csv
import json
import re
import subprocess
import tempfile
from pathlib import Path
from pypdf import PdfReader

REPO = Path(__file__).resolve().parents[1]
FIG_DIR = REPO / "06_evaluation" / "figures"
CLEAN_FIG_DIR = REPO / "08_report" / "assets" / "figures"
TAB_DIR = REPO / "06_evaluation" / "tables"
MET_DIR = REPO / "06_evaluation" / "metrics"
LOGO_PATH = REPO / "08_report" / "assets" / "diu_logo.png"
OUT_PDF = REPO / "08_report" / "Final_CV_Project_Report.pdf"
CHROME = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")

LIVE_URL = "https://huggingface.co/spaces/isthisdeception/ekyc-ai-face-verification"
REPO_URL = "https://github.com/isthisdeception/computer-vission-course-work"
KAGGLE_URL = "https://www.kaggle.com/datasets/isthisdeception/ds0001-artifact-face-subset"

PROJECT_TITLE = "AI-Generated Face Detection for Digital Identity Verification (e-KYC) and Fraud Prevention"
COURSE_CODE = "CSE437"
COURSE_TITLE = "Computer Vision"
SEMESTER = "Fall 2026"
SECTION = "H"
GROUP_NO = "GROUP 08"

INSTRUCTOR_NAME = "Mr. Md. Shahriar Shakil"
INSTRUCTOR_DESIG = "Lecturer (Senior Scale), Department of CSE, DIU"
INSTRUCTOR_EMAIL = "shakil.cse@diu.edu.bd"

TEAM = [
    (
        1,
        "0242310005101233",
        "Md Assaduzzaman",
        "Problem framing, dataset audit, MIT license documentation, and split design",
        "Problem specification, 50,000-image audit and metadata index, MD5 deduplication check, canonical stratified and unseen-generator splits",
    ),
    (
        2,
        "0242310005101223",
        "Khadijatul Kobra Keya",
        "Visual EDA, frequency/sharpness analysis, preprocessing, and augmentation",
        "Stratified pixel/blur/FFT analysis, EDA figures, deterministic evaluation transforms, training-only augmentation pipeline, and 7/7 transform unit tests",
    ),
    (
        3,
        "0242310005101804",
        "Mymuna Ibnat Priota",
        "Multi-family model architectures and baseline benchmarking",
        "Handcrafted 46-feature RBF-SVM baseline, frozen and fine-tuned ResNet-50, EfficientNet-B0, ViT-B/16 training runs, and baseline comparison plots",
    ),
    (
        4,
        "0242310005101253",
        "Odito Al Nafiu",
        "Model optimization, ablation experiments, evaluation, and explainability",
        "AdamW/cosine schedule tuning, degradation augmentation, validation threshold calibration, unseen-generator ablation, per-generator evaluation, Grad-CAM/FFT visuals, and error analysis",
    ),
    (
        5,
        "0242310005101164",
        "Ishrat Jahan",
        "End-to-end application development, testing, and cloud deployment",
        "Input validation module, OpenCV face-crop integration, local Streamlit and Hugging Face Spaces Gradio applications, and 8/8 automated UAT test suite",
    ),
]


def img_uri(rel: str) -> str:
    """Use clean-titled local regenerated figure if available, else original."""
    clean_candidate = (CLEAN_FIG_DIR / Path(rel).name).resolve()
    if clean_candidate.is_file():
        return clean_candidate.as_uri()
    p = (FIG_DIR / rel).resolve()
    assert p.is_file(), f"Missing figure: {p}"
    return p.as_uri()


def load_csv(name: str) -> list[dict[str, str]]:
    p = TAB_DIR / name
    assert p.is_file(), f"Missing table CSV: {p}"
    with p.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def verify_evidence() -> dict:
    assert LOGO_PATH.is_file(), f"Missing DIU logo: {LOGO_PATH}"
    summary = json.loads((MET_DIR / "FINAL_model_summary.json").read_text(encoding="utf-8"))
    opt3 = json.loads((MET_DIR / "OPT3_threshold_and_ablation.json").read_text(encoding="utf-8"))
    m1 = json.loads((MET_DIR / "M1_traditional_metrics.json").read_text(encoding="utf-8"))
    assert abs(summary["clean_test_metrics"]["accuracy"] - 0.9337) < 1e-4
    assert abs(opt3["test_at_low_fpr"]["precision"] - 0.9714) < 1e-4
    assert abs(m1["selected_test"]["accuracy"] - 0.7439) < 1e-4
    return {
        "summary": summary,
        "opt3": opt3,
        "m1": m1,
        "t1": load_csv("table01_baseline_4model_comparison.csv"),
        "t2": load_csv("table02_optimization_before_after.csv"),
        "t3": load_csv("table03_ablation_results.csv"),
        "t4": load_csv("table04_final_model_comparison.csv"),
        "t5": load_csv("table05_per_generator_accuracy.csv"),
    }


def fig_block(num: int, rel: str, caption: str, *, max_h: str = "3.45in", width_pct: str = "100%") -> str:
    return (
        f'<figure class="fig-box">'
        f'  <img src="{img_uri(rel)}" style="max-height:{max_h};max-width:{width_pct};" />'
        f'  <figcaption><b>Figure {num}:</b> {caption}</figcaption>'
        f'</figure>'
    )


def build_architecture_svg() -> str:
    """Clean monochrome/slate IEEE-style block diagram for Section 4."""
    return """
    <figure class="fig-box">
      <svg viewBox="0 0 920 202" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">
        <defs>
          <marker id="arr-k" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
            <path d="M 0 1 L 10 5 L 0 9 z" fill="#222222"/>
          </marker>
          <marker id="arr-g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
            <path d="M 0 1 L 10 5 L 0 9 z" fill="#555555"/>
          </marker>
        </defs>
        <!-- Stage 1 -->
        <rect x="8" y="16" width="154" height="104" rx="2" fill="#FFFFFF" stroke="#222222" stroke-width="1.2"/>
        <rect x="8" y="16" width="154" height="25" fill="#F0F0F0" stroke="#222222" stroke-width="1.2"/>
        <text x="85" y="33" text-anchor="middle" fill="#111111" font-size="11" font-weight="700" font-family="Times New Roman, Georgia, serif">1. Input Validation</text>
        <text x="85" y="60" text-anchor="middle" fill="#111111" font-size="10" font-family="Times New Roman, Georgia, serif">Extension &amp; size (&le;15 MB)</text>
        <text x="85" y="76" text-anchor="middle" fill="#111111" font-size="10" font-family="Times New Roman, Georgia, serif">RGB decode check</text>
        <text x="85" y="92" text-anchor="middle" fill="#111111" font-size="10" font-family="Times New Roman, Georgia, serif">Min resolution 64&times;64 px</text>
        <text x="85" y="110" text-anchor="middle" fill="#444444" font-size="9" font-style="italic" font-family="Times New Roman, Georgia, serif">Validation module</text>

        <!-- Error path 1 -->
        <line x1="85" y1="120" x2="85" y2="148" stroke="#555555" stroke-width="1.1" stroke-dasharray="3,2" marker-end="url(#arr-g)"/>
        <rect x="14" y="152" width="142" height="36" rx="2" fill="#FAFAFA" stroke="#555555" stroke-width="1.0"/>
        <text x="85" y="168" text-anchor="middle" fill="#222222" font-size="9.5" font-weight="700" font-family="Times New Roman, Georgia, serif">Reject Invalid File</text>
        <text x="85" y="181" text-anchor="middle" fill="#444444" font-size="8.8" font-family="Times New Roman, Georgia, serif">Return format/byte error</text>

        <!-- Arrow 1->2 -->
        <line x1="162" y1="68" x2="188" y2="68" stroke="#222222" stroke-width="1.4" marker-end="url(#arr-k)"/>

        <!-- Stage 2 -->
        <rect x="192" y="16" width="156" height="104" rx="2" fill="#FFFFFF" stroke="#222222" stroke-width="1.2"/>
        <rect x="192" y="16" width="156" height="25" fill="#F0F0F0" stroke="#222222" stroke-width="1.2"/>
        <text x="270" y="33" text-anchor="middle" fill="#111111" font-size="11" font-weight="700" font-family="Times New Roman, Georgia, serif">2. Face Cropping</text>
        <text x="270" y="60" text-anchor="middle" fill="#111111" font-size="10" font-family="Times New Roman, Georgia, serif">OpenCV Haar Cascade</text>
        <text x="270" y="76" text-anchor="middle" fill="#111111" font-size="10" font-family="Times New Roman, Georgia, serif">Primary face localization</text>
        <text x="270" y="92" text-anchor="middle" fill="#111111" font-size="10" font-family="Times New Roman, Georgia, serif">+25% context margin</text>
        <text x="270" y="110" text-anchor="middle" fill="#444444" font-size="9" font-style="italic" font-family="Times New Roman, Georgia, serif">Face detection module</text>

        <!-- Error path 2 -->
        <line x1="270" y1="120" x2="270" y2="148" stroke="#555555" stroke-width="1.1" stroke-dasharray="3,2" marker-end="url(#arr-g)"/>
        <rect x="198" y="152" width="144" height="36" rx="2" fill="#FAFAFA" stroke="#555555" stroke-width="1.0"/>
        <text x="270" y="168" text-anchor="middle" fill="#222222" font-size="9.5" font-weight="700" font-family="Times New Roman, Georgia, serif">No Face Detected</text>
        <text x="270" y="181" text-anchor="middle" fill="#444444" font-size="8.8" font-family="Times New Roman, Georgia, serif">Prompt user for portrait</text>

        <!-- Arrow 2->3 -->
        <line x1="348" y1="68" x2="374" y2="68" stroke="#222222" stroke-width="1.4" marker-end="url(#arr-k)"/>

        <!-- Stage 3 -->
        <rect x="378" y="16" width="168" height="104" rx="2" fill="#FFFFFF" stroke="#111111" stroke-width="1.6"/>
        <rect x="378" y="16" width="168" height="25" fill="#E6E6E6" stroke="#111111" stroke-width="1.6"/>
        <text x="462" y="33" text-anchor="middle" fill="#111111" font-size="11" font-weight="700" font-family="Times New Roman, Georgia, serif">3. ResNet-50 (OPT-2)</text>
        <text x="462" y="60" text-anchor="middle" fill="#111111" font-size="10" font-family="Times New Roman, Georgia, serif">224&times;224 bicubic + norm</text>
        <text x="462" y="76" text-anchor="middle" fill="#111111" font-size="10" font-family="Times New Roman, Georgia, serif">23.51M params (89.69 MB)</text>
        <text x="462" y="92" text-anchor="middle" fill="#111111" font-size="10" font-family="Times New Roman, Georgia, serif">70.38 ms CPU / 6.17 ms GPU</text>
        <text x="462" y="110" text-anchor="middle" fill="#222222" font-size="9" font-style="italic" font-family="Times New Roman, Georgia, serif">PyTorch inference engine</text>

        <!-- Arrow 3->4 -->
        <line x1="546" y1="68" x2="572" y2="68" stroke="#222222" stroke-width="1.4" marker-end="url(#arr-k)"/>

        <!-- Stage 4 -->
        <rect x="576" y="16" width="158" height="104" rx="2" fill="#FFFFFF" stroke="#222222" stroke-width="1.2"/>
        <rect x="576" y="16" width="158" height="25" fill="#F0F0F0" stroke="#222222" stroke-width="1.2"/>
        <text x="655" y="33" text-anchor="middle" fill="#111111" font-size="11" font-weight="700" font-family="Times New Roman, Georgia, serif">4. Risk Calibration</text>
        <text x="655" y="60" text-anchor="middle" fill="#111111" font-size="9.8" font-family="Times New Roman, Georgia, serif">Low (&lt;0.35): Approve</text>
        <text x="655" y="76" text-anchor="middle" fill="#111111" font-size="9.8" font-family="Times New Roman, Georgia, serif">Medium (0.35–0.75): Review</text>
        <text x="655" y="92" text-anchor="middle" fill="#111111" font-size="9.8" font-family="Times New Roman, Georgia, serif">High (&ge;0.75): Flag / Reject</text>
        <text x="655" y="110" text-anchor="middle" fill="#444444" font-size="9" font-style="italic" font-family="Times New Roman, Georgia, serif">Modes: t = 0.49 / t = 0.75</text>

        <!-- Arrow 4->5 -->
        <line x1="734" y1="68" x2="760" y2="68" stroke="#222222" stroke-width="1.4" marker-end="url(#arr-k)"/>

        <!-- Stage 5 -->
        <rect x="764" y="16" width="148" height="104" rx="2" fill="#FFFFFF" stroke="#222222" stroke-width="1.2"/>
        <rect x="764" y="16" width="148" height="25" fill="#F0F0F0" stroke="#222222" stroke-width="1.2"/>
        <text x="838" y="33" text-anchor="middle" fill="#111111" font-size="11" font-weight="700" font-family="Times New Roman, Georgia, serif">5. Visual Output</text>
        <text x="838" y="60" text-anchor="middle" fill="#111111" font-size="10" font-family="Times New Roman, Georgia, serif">Grad-CAM (layer4[-1])</text>
        <text x="838" y="76" text-anchor="middle" fill="#111111" font-size="10" font-family="Times New Roman, Georgia, serif">2D FFT log-spectrum</text>
        <text x="838" y="92" text-anchor="middle" fill="#111111" font-size="10" font-family="Times New Roman, Georgia, serif">Probability &amp; latency</text>
        <text x="838" y="110" text-anchor="middle" fill="#444444" font-size="9" font-style="italic" font-family="Times New Roman, Georgia, serif">In-memory processing</text>

        <!-- Deployment footer strip -->
        <rect x="378" y="152" width="534" height="36" rx="2" fill="#F7F7F7" stroke="#444444" stroke-width="1.0"/>
        <text x="645" y="167" text-anchor="middle" fill="#111111" font-size="9.8" font-weight="700" font-family="Times New Roman, Georgia, serif">Deployment Targets: Hugging Face Spaces (Gradio ZeroGPU) &amp; Local Streamlit CPU App</text>
        <text x="645" y="181" text-anchor="middle" fill="#333333" font-size="9.0" font-family="Times New Roman, Georgia, serif">Measured End-to-End CPU Runtime (Face Crop + Inference + Grad-CAM + FFT): 203–347 ms per image</text>
      </svg>
      <figcaption><b>Figure 1:</b> Five-stage e-KYC face verification architecture combining input validation, OpenCV face cropping, fine-tuned ResNet-50 inference, threshold-calibrated risk routing, and Grad-CAM plus 2D FFT visualization.</figcaption>
    </figure>
    """


def build_html(ev: dict) -> str:
    # Table 5 rows (Baseline 4-model comparison)
    t1_rows = ""
    for r in ev["t1"]:
        emp = ' class="emp"' if r["model_id"] == "M2b" else ""
        params = f'{float(r["params_M"]):.2f}M' if float(r["params_M"]) > 0 else "-"
        size = f'{float(r["size_MB"]):.2f} MB' if float(r["size_MB"]) > 0 else "-"
        t1_rows += (
            f'<tr{emp}><td>{r["model_id"]}</td><td>{r["model_name"]}</td><td>{r["family"]}</td>'
            f'<td class="num">{params}</td><td class="num">{size}</td>'
            f'<td class="num">{float(r["val_f1"]):.4f}</td>'
            f'<td class="num">{float(r["test_acc"])*100:.2f}%</td>'
            f'<td class="num">{float(r["test_precision"])*100:.2f}%</td>'
            f'<td class="num">{float(r["test_recall"])*100:.2f}%</td>'
            f'<td class="num">{float(r["test_f1"]):.4f}</td>'
            f'<td class="num">{float(r["test_roc_auc"]):.4f}</td></tr>'
        )

    # Table 6 rows (OPT-1..3 before/after)
    t2_rows = ""
    for idx, r in enumerate(ev["t2"]):
        emp = ' class="emp"' if idx in (1, 5, 6) else ""
        t2_rows += (
            f'<tr{emp}><td>{r["optimization"]}</td><td>{r["stage"]}</td><td>{r["test_condition"]}</td>'
            f'<td class="num">{float(r["acc"])*100:.2f}%</td>'
            f'<td class="num">{float(r["precision"])*100:.2f}%</td>'
            f'<td class="num">{float(r["recall"])*100:.2f}%</td>'
            f'<td class="num">{float(r["f1"]):.4f}</td>'
            f'<td class="num">{float(r["roc_auc"]):.4f}</td></tr>'
        )

    # Table 7 rows (Ablation)
    t3_rows = ""
    for idx, r in enumerate(ev["t3"]):
        emp = ' class="emp"' if idx in (3, 5) else ""
        t3_rows += (
            f'<tr{emp}><td>{r["ablation"]}</td><td>{r["config"]}</td><td>{r["eval_split"]}</td>'
            f'<td class="num">{float(r["acc"])*100:.2f}%</td>'
            f'<td class="num">{float(r["f1"]):.4f}</td>'
            f'<td class="num">{float(r["roc_auc"]):.4f}</td></tr>'
        )

    # Table 8 rows (Final comparison)
    t4_rows = ""
    for r in ev["t4"]:
        emp = ' class="emp"' if r["model_id"] == "FINAL" else ""
        params = f'{float(r["params_M"]):.2f}M' if float(r["params_M"]) > 0 else "-"
        size = f'{float(r["size_MB"]):.2f} MB' if float(r["size_MB"]) > 0 else "-"
        gpu_ms = f'{float(r["gpu_ms_per_img"]) + 1e-9:.2f}' if r["gpu_ms_per_img"] else "-"
        cpu_ms = f'{float(r["cpu_ms_per_img"]) + 1e-9:.2f}' if r["cpu_ms_per_img"] else "-"
        t4_rows += (
            f'<tr{emp}><td>{r["model_id"]}</td><td>{r["model_name"]}</td>'
            f'<td class="num">{params}</td><td class="num">{size}</td>'
            f'<td class="num">{float(r["test_acc"])*100:.2f}%</td>'
            f'<td class="num">{float(r["test_precision"])*100:.2f}%</td>'
            f'<td class="num">{float(r["test_recall"])*100:.2f}%</td>'
            f'<td class="num">{float(r["test_f1"]):.4f}</td>'
            f'<td class="num">{float(r["test_roc_auc"]):.4f}</td>'
            f'<td class="num">{gpu_ms}</td><td class="num">{cpu_ms}</td></tr>'
        )

    # Table 9 rows (Per-generator detection rate)
    gen_meta = {
        "stylegan3": "Alias-free GAN (v3)",
        "stylegan2": "Style-based GAN (v2)",
        "mat": "Mask-Aware Transformer Inpainting",
        "projected_gan": "Feature-Projected GAN",
        "lama": "Large-Mask Fourier Inpainting",
        "gansformer": "Bipartite Transformer-GAN",
        "stylegan1": "Style-based GAN (v1)",
        "sfhq": "Synthetic Faces High Quality",
        "stable_diffusion": "Latent Diffusion Model",
        "taming_transformer": "VQGAN + Autoregressive Transformer",
        "cips": "Conditionally-Independent Pixel Synth.",
        "face_synthetics": "Procedural 3D Graphics Faces",
        "stargan": "Multi-Domain Facial Attribute GAN",
        "none": "Real Human Photographs (Specificity)",
    }
    t5_rows = ""
    for r in ev["t5"]:
        g = r["generator"]
        rate = float(r["detection_rate_or_specificity"]) * 100.0
        emp = ' class="emp"' if g == "none" else ""
        missed = int(r["test_count"]) - int(r["correct_count"])
        t5_rows += (
            f'<tr{emp}><td><span class="code-inline">{g}</span></td><td>{gen_meta.get(g, "-")}</td>'
            f'<td>{r["class"].capitalize()}</td>'
            f'<td class="num">{int(r["test_count"]):,}</td>'
            f'<td class="num">{int(r["correct_count"]):,}</td>'
            f'<td class="num">{missed}</td>'
            f'<td class="num">{rate:.2f}%</td>'
            f'<td class="num">{float(r["mean_prob_fake"]):.4f}</td></tr>'
        )

    # Cover Sheet Submitted By & Rubric rows (UNCHANGED)
    sub_by_rows = "".join(
        f'<tr><td class="c">{sl}</td><td class="c mono">{sid}</td><td>{name}</td></tr>'
        for sl, sid, name, _, _ in TEAM
    )
    rubric_rows = ""
    for idx, (sl, sid, _, _, _) in enumerate(TEAM):
        if idx == 0:
            rubric_rows += (
                f'<tr><td class="c">{sl}</td><td class="c mono">{sid}</td><td></td>'
                f'<td rowspan="5"></td><td rowspan="5"></td><td rowspan="5"></td>'
                f'<td></td><td></td></tr>'
            )
        else:
            rubric_rows += f'<tr><td class="c">{sl}</td><td class="c mono">{sid}</td><td></td><td></td><td></td></tr>'

    # Team Contributions rows (Section 14)
    contrib_rows = "".join(
        f'<tr><td class="c">M{sl}</td><td><b>{name}</b><br><span class="sid-text">{sid}</span></td>'
        f'<td>{resp}</td><td>{deliv}</td><td class="num">20%</td></tr>'
        for sl, sid, name, resp, deliv in TEAM
    )

    # CSS: Page 1 rules preserved 100% verbatim; Pages 2+ scoped inside `.report-body`
    css = f"""
    @page {{
      size: A4 portrait;
      margin: 0.85in 0.85in 0.85in 0.85in;
      @top-left {{
        content: "{COURSE_CODE} Computer Vision Project Report · {GROUP_NO}";
        font-family: "Times New Roman", Georgia, serif;
        font-size: 8.5pt;
        color: #555555;
        border-bottom: 0.5pt solid #CCCCCC;
        padding-bottom: 4pt;
        margin-bottom: 10pt;
      }}
      @top-right {{
        content: "AI-Generated Face Detection for e-KYC";
        font-family: "Times New Roman", Georgia, serif;
        font-size: 8.5pt;
        color: #555555;
        border-bottom: 0.5pt solid #CCCCCC;
        padding-bottom: 4pt;
        margin-bottom: 10pt;
      }}
      @bottom-left {{
        content: "Department of CSE, Daffodil International University · {SEMESTER} (Section {SECTION})";
        font-family: "Times New Roman", Georgia, serif;
        font-size: 8.5pt;
        color: #555555;
        border-top: 0.5pt solid #CCCCCC;
        padding-top: 4pt;
      }}
      @bottom-right {{
        content: "Page " counter(page) " of " counter(pages);
        font-family: "Times New Roman", Georgia, serif;
        font-size: 8.5pt;
        color: #222222;
        border-top: 0.5pt solid #CCCCCC;
        padding-top: 4pt;
      }}
    }}
    @page cover {{
      size: A4 portrait;
      margin: 0.45in 0.55in 0.42in 0.55in;
      @top-left {{ content: none; }}
      @top-right {{ content: none; }}
      @bottom-left {{ content: none; }}
      @bottom-right {{ content: none; }}
    }}
    * {{ box-sizing: border-box; }}
    body {{
      font-family: "Segoe UI", Calibri, Arial, sans-serif;
      font-size: 9.8pt;
      line-height: 1.48;
      color: #17212B;
      margin: 0;
      padding: 0;
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }}

    /* ===== COVER PAGE (Official DIU Assignment Evaluation Sheet — UNTOUCHED) ===== */
    .cover-page {{
      page: cover;
      page-break-after: always;
      font-family: "Times New Roman", Georgia, serif;
      color: #111827;
    }}
    .cover-page .mono {{ font-family: Consolas, "Courier New", monospace; font-size: 0.90em; }}
    .diu-header {{ text-align: center; margin-bottom: 8pt; }}
    .diu-logo {{ width: 62pt; height: auto; display: block; margin: 0 auto 4pt auto; }}
    .diu-uni {{ font-size: 16pt; font-weight: 700; color: #0F2942; letter-spacing: 0.2pt; }}
    .diu-dept {{ font-size: 12.2pt; font-weight: 700; color: #1E3A5F; margin-top: 1pt; }}
    .diu-fac {{ font-size: 11.5pt; color: #334155; margin-top: 1pt; }}
    .diu-sheet {{
      font-size: 13.5pt; font-weight: 700; color: #0F2942;
      margin-top: 7pt; padding: 3pt 12pt; display: inline-block;
      border-top: 1.4pt solid #0F2942; border-bottom: 1.4pt solid #0F2942;
      letter-spacing: 0.6pt;
    }}
    .diu-sub {{ font-size: 10pt; font-style: italic; color: #334155; margin-top: 3pt; }}

    .diu-tbl {{
      width: 100%; border-collapse: collapse; margin-top: 7pt;
      font-size: 10pt; line-height: 1.32;
    }}
    .diu-tbl th, .diu-tbl td {{
      border: 0.8pt solid #334155; padding: 4pt 7pt; vertical-align: middle;
    }}
    .diu-tbl .shd {{ background: #DBE5F1; font-weight: 700; color: #0F2942; }}
    .diu-tbl .shd-val {{ background: #DBE5F1; color: #111827; }}
    .diu-tbl .rub-hdr {{ background: #E6EEF5; font-weight: 700; text-align: center; font-size: 8.6pt; color: #0F2942; padding: 3.5pt 4pt; }}
    .diu-tbl .c {{ text-align: center; }}
    .rubric-label {{
      margin-top: 8pt; margin-bottom: 2pt;
      font-size: 9.8pt; font-weight: 700; color: #0F2942;
    }}
    .rubric-note {{
      margin-top: 6pt; font-size: 8.8pt; text-align: justify; line-height: 1.35; color: #1F2937;
    }}
    .sig-line {{
      margin-top: 16pt; font-size: 10pt; font-weight: 700; color: #0F2942;
      display: flex; justify-content: space-between; align-items: baseline; gap: 8pt;
    }}
    .sig-left {{ white-space: nowrap; }}
    .sig-meta {{ font-size: 8.2pt; font-weight: 400; color: #475569; font-family: "Segoe UI", Arial, sans-serif; white-space: nowrap; }}

    /* ===== ACADEMIC REPORT BODY (PAGES 2+) — CLASSIC LATEX / WORD STYLE ===== */
    .report-body {{
      font-family: "Times New Roman", Georgia, "Liberation Serif", serif;
      font-size: 10.5pt;
      line-height: 1.44;
      color: #111111;
    }}
    .report-body h1.sec-h {{
      font-family: "Times New Roman", Georgia, "Liberation Serif", serif;
      font-size: 13pt;
      font-weight: 700;
      color: #111111;
      border-bottom: 0.75pt solid #333333;
      padding-bottom: 2.5pt;
      margin: 15pt 0 7pt 0;
      break-after: avoid;
      page-break-after: avoid;
    }}
    .report-body h2.sub-h {{
      font-family: "Times New Roman", Georgia, "Liberation Serif", serif;
      font-size: 11pt;
      font-weight: 700;
      color: #1A1A1A;
      margin: 10pt 0 4pt 0;
      break-after: avoid;
      page-break-after: avoid;
    }}
    .report-body p {{
      margin: 0 0 7pt 0;
      text-align: justify;
      hyphens: none;
    }}
    .report-body ul, .report-body ol {{
      margin: 0 0 7pt 0;
      padding-left: 18pt;
    }}
    .report-body li {{
      margin-bottom: 3.5pt;
      text-align: justify;
      hyphens: none;
    }}
    .report-body .code-inline {{
      font-family: Consolas, "Courier New", monospace;
      font-size: 8.9pt;
      color: #1A1A1A;
    }}
    .report-body .sid-text {{
      font-family: Consolas, "Courier New", monospace;
      font-size: 8.2pt;
      color: #333333;
    }}
    .report-body .url {{
      font-family: "Times New Roman", Georgia, serif;
      color: #111111;
      text-decoration: underline;
      word-break: break-all;
    }}
    .report-body .abstract-wrap {{
      margin: 2pt 0 11pt 0;
      padding: 0 6pt;
    }}
    .report-body .abstract-meta {{
      font-size: 9.8pt;
      margin-top: 6pt;
      margin-bottom: 0;
      text-align: left;
    }}
    .report-body .formula-box {{
      margin: 7pt 0 9pt 0;
      padding: 5pt 8pt;
      text-align: center;
      font-family: "Times New Roman", Cambria, Georgia, serif;
      font-size: 10.5pt;
      color: #111111;
      break-inside: avoid;
    }}
    .report-body .code-box {{
      background: #FAFAFA;
      border-top: 0.6pt solid #CCCCCC;
      border-bottom: 0.6pt solid #CCCCCC;
      padding: 5.5pt 8pt;
      margin: 6pt 0 8pt 0;
      font-family: Consolas, "Courier New", monospace;
      font-size: 8.2pt;
      line-height: 1.38;
      color: #1A1A1A;
      white-space: pre-wrap;
      break-inside: avoid;
    }}

    /* Booktabs Academic Tables */
    .report-body .tbl-cap {{
      font-size: 9.5pt;
      font-weight: 700;
      color: #111111;
      margin: 9pt 0 3.5pt 0;
      text-align: left;
      break-after: avoid;
      page-break-after: avoid;
    }}
    .report-body table.acad-tbl {{
      width: 100%;
      border-collapse: collapse;
      margin: 0 0 10pt 0;
      font-size: 8.8pt;
      line-height: 1.32;
      background: #FFFFFF;
      border-top: 1.4pt solid #111111;
      border-bottom: 1.4pt solid #111111;
      break-inside: avoid;
      page-break-inside: avoid;
    }}
    .report-body table.acad-tbl.compact {{
      font-size: 8.2pt;
      line-height: 1.26;
    }}
    .report-body table.acad-tbl.compact td {{
      padding: 3.1pt 5pt;
    }}
    .report-body table.acad-tbl thead th {{
      background: #F5F5F5;
      color: #111111;
      font-weight: 700;
      text-align: left;
      padding: 4.5pt 5pt;
      border-bottom: 0.9pt solid #222222;
      border-left: none;
      border-right: none;
    }}
    .report-body table.acad-tbl td {{
      padding: 3.8pt 5pt;
      border-bottom: 0.45pt solid #D9D9D9;
      border-left: none;
      border-right: none;
      vertical-align: middle;
      color: #111111;
    }}
    .report-body table.acad-tbl tbody tr:last-child td {{
      border-bottom: none;
    }}
    .report-body table.acad-tbl tbody tr.emp td {{
      font-weight: 700;
    }}
    .report-body table.acad-tbl tbody tr.group-top td {{
      border-top: 0.8pt solid #888888;
    }}
    .report-body table.acad-tbl .num {{
      text-align: right;
      font-variant-numeric: tabular-nums;
      white-space: nowrap;
    }}
    .report-body table.acad-tbl .c {{
      text-align: center;
    }}

    /* Clean Academic Figures */
    .report-body figure.fig-box {{
      margin: 8pt 0 11pt 0;
      padding: 4pt 0;
      background: #FFFFFF;
      border: none;
      text-align: center;
      break-inside: avoid;
      page-break-inside: avoid;
    }}
    .report-body figure.fig-box img {{
      width: auto;
      height: auto;
      display: block;
      margin: 0 auto;
      object-fit: contain;
    }}
    .report-body figure.fig-box figcaption {{
      margin-top: 5pt;
      font-size: 9pt;
      color: #222222;
      text-align: justify;
      line-height: 1.36;
    }}
    .report-body .refs ol {{
      padding-left: 18pt;
      font-size: 9.0pt;
      line-height: 1.34;
    }}
    .report-body .refs li {{
      margin-bottom: 3.2pt;
    }}
    """

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>{PROJECT_TITLE} — {GROUP_NO} Final Report</title>
  <style>{css}</style>
</head>
<body>

<!-- ====================================================================== -->
<!-- COVER PAGE (EXACT OFFICIAL DIU ASSIGNMENT EVALUATION SHEET — UNTOUCHED)-->
<!-- ====================================================================== -->
<section class="cover-page">
  <div class="diu-header">
    <img class="diu-logo" src="{LOGO_PATH.resolve().as_uri()}" alt="Daffodil International University Logo" />
    <div class="diu-uni">Daffodil International University</div>
    <div class="diu-dept">Department of Computer Science and Engineering</div>
    <div class="diu-fac">Faculty of Science and Information Technology</div>
    <div class="diu-sheet">ASSIGNMENT EVALUATION SHEET</div>
    <div class="diu-sub">Group Assessment &ndash; Individual Student Rubric-wise Marks</div>
  </div>

  <table class="diu-tbl">
    <tr>
      <td class="shd-val" style="width:50%;"><b>Course Code:</b> &nbsp;{COURSE_CODE}</td>
      <td class="shd-val" style="width:50%;"><b>Course Title:</b> &nbsp;{COURSE_TITLE}</td>
    </tr>
    <tr>
      <td class="shd-val"><b>Semester:</b> &nbsp;{SEMESTER}</td>
      <td class="shd-val"><b>Section:</b> &nbsp;{SECTION} &nbsp;&nbsp;|&nbsp;&nbsp; <b>Group:</b> &nbsp;{GROUP_NO}</td>
    </tr>
    <tr>
      <td class="shd-val" colspan="2"><b>Topic/Title:</b> &nbsp;{PROJECT_TITLE}</td>
    </tr>
  </table>

  <table class="diu-tbl">
    <tr><td class="shd" colspan="2">Submitted To</td></tr>
    <tr><td style="width:26%;"><b>Teacher Name:</b></td><td>{INSTRUCTOR_NAME}</td></tr>
    <tr><td><b>Designation:</b></td><td>{INSTRUCTOR_DESIG} &nbsp;(<span class="mono">{INSTRUCTOR_EMAIL}</span>)</td></tr>
  </table>

  <table class="diu-tbl">
    <tr><td class="shd" colspan="3">Submitted By ({GROUP_NO} &mdash; Exactly 5 Students)</td></tr>
    <tr><th class="c" style="width:8%;">SL</th><th class="c" style="width:32%;">ID</th><th style="width:60%;text-align:left;">Name</th></tr>
    {sub_by_rows}
  </table>

  <div class="rubric-label">Group Members Rubric-wise Marks: <span style="font-weight:400;font-style:italic;">(To be filled out by the course teacher)</span></div>
  <table class="diu-tbl">
    <tr>
      <th class="rub-hdr" colspan="2">Assessment Type</th>
      <th class="rub-hdr">Individual (1)</th>
      <th class="rub-hdr" colspan="3">Group Assessment (4)</th>
      <th class="rub-hdr" rowspan="2" style="width:9%;">Total<br>(5)</th>
      <th class="rub-hdr" rowspan="2" style="width:12%;">Remarks</th>
    </tr>
    <tr>
      <th class="rub-hdr" style="width:6%;">SL</th>
      <th class="rub-hdr" style="width:22%;">Student ID</th>
      <th class="rub-hdr" style="width:13%;">Relevant<br>Knowledge (1)</th>
      <th class="rub-hdr" style="width:13%;">Defining<br>Problem<br>Statement (1)</th>
      <th class="rub-hdr" style="width:14%;">Use of<br>Appropriate<br>Method /<br>Formula (2)</th>
      <th class="rub-hdr" style="width:11%;">Findings /<br>Solution (1)</th>
    </tr>
    {rubric_rows}
  </table>

  <div class="rubric-note">
    <b>Assessment Note:</b> Relevant Knowledge (1 mark) will be assessed individually through questions on each student&rsquo;s contribution and understanding. The remaining criteria (4 marks) will be assessed as a group.
  </div>

  <div class="sig-line">
    <div class="sig-left">Course Teacher Signature with Date: ______________________</div>
    <div class="sig-meta">Live App: <span class="mono">hf.co/spaces/isthisdeception/ekyc-ai-face-verification</span></div>
  </div>
</section>

<!-- ====================================================================== -->
<!-- REPORT BODY (PAGES 2–21)                                               -->
<!-- ====================================================================== -->
<div class="report-body">

<!-- SECTION 1: ABSTRACT -->
<h1 class="sec-h" style="margin-top:0;">1. Abstract</h1>
<div class="abstract-wrap">
  <p>Electronic Know Your Customer (e-KYC) workflows in banking, fintech, and telecommunications face growing exposure to synthetic identity fraud driven by modern face-generation models. Human reviewers struggle to distinguish photorealistic AI faces from real portraits, and standard web upload pipelines strip EXIF camera metadata during compression. This report presents an end-to-end computer vision system developed by GROUP 08 to screen uploaded portraits for synthetic manipulation. All models are trained and evaluated on DS0001 (the ArtiFact Face Subset, MIT License), which contains 50,000 balanced RGB face images: 25,000 real human faces and 25,000 synthetic faces drawn evenly from 13 generative models spanning GANs, Latent Diffusion, Transformers, neural inpainting, and 3D synthesis. MD5-deduplicated, jointly stratified 70/15/15 splits (35,000 train, 7,500 validation, and 7,500 test images) prevent overlap across partitions.</p>
  <p>We compare four vision architectures across three model families on the same canonical test set: a 46-feature handcrafted frequency, texture, and color RBF-SVM (M1: 74.39% accuracy, 0.7320 F1), ResNet-50 under frozen linear probing (M2a: 76.97% accuracy) and full fine-tuning (M2b: 91.31% accuracy, 0.9134 F1, a +14.32% F1 improvement), lightweight EfficientNet-B0 (M3: 89.27% accuracy, 15.30 MB), and Vision Transformer ViT-B/16 (M4: 90.76% accuracy, 327.30 MB). Three optimization stages on the fine-tuned ResNet-50 backbone, namely OPT-1 (AdamW, cosine learning-rate decay, and label smoothing), OPT-2 (JPEG, Gaussian blur, and color-jitter training augmentation), and OPT-3 (validation-only threshold calibration), reach 93.75% peak clean accuracy (0.9810 ROC-AUC) under OPT-1 and 93.37% accuracy with 0.9331 F1 (0.9796 ROC-AUC) for the deployed OPT-2 model. Applying a validation-calibrated low-FPR banking threshold (<i>t</i> = 0.75) raises precision to 97.14% with a 2.59% false positive rate. Ablation experiments also measure performance limits under combined JPEG <i>q</i> = 60 and Gaussian blur <i>r</i> = 0.8 degradation (55.76% accuracy) as well as zero-shot testing on two held-out generators, Stable Diffusion and StyleGAN3 (56.76% accuracy). The selected ResNet-50 model is integrated with file validation, OpenCV face cropping, Grad-CAM heatmaps, and 2D FFT spectra into a working web application that passes 8/8 automated end-to-end tests in 203 to 347 ms on a standard CPU (70.38 ms model inference) and runs publicly on Hugging Face Spaces.</p>
  <p class="abstract-meta"><b>Keywords:</b> Computer Vision, Synthetic Face Detection, e-KYC Security, ResNet-50, Vision Transformer, 2D FFT Frequency Analysis, Grad-CAM, Threshold Calibration.<br>
  <b>Live Application:</b> <span class="url">{LIVE_URL}</span><br>
  <b>Source Repository:</b> <span class="url">{REPO_URL}</span></p>
</div>

<!-- SECTION 2: INDUSTRY BACKGROUND & PROBLEM STATEMENT -->
<h1 class="sec-h">2. Industry Background and Computer Vision Problem Statement</h1>

<h2 class="sub-h">2.1 Industry Context: Synthetic Identity Fraud in Digital Onboarding</h2>
<p>Banks, mobile financial services, fintech lenders, and telecom operators depend on remote electronic Know Your Customer (e-KYC) onboarding, in which new applicants submit selfie photographs and identity documents through web or mobile interfaces. Recent generative models, including StyleGAN variants, Latent Diffusion Models, autoregressive image transformers, and neural inpainting networks, make it inexpensive to create realistic faces of people who do not exist. Attackers combine these synthetic portraits with stolen or fabricated personal details to open mule accounts, obtain fraudulent loans, trigger payment chargebacks, and run phishing or impersonation campaigns.</p>

<h2 class="sub-h">2.2 Limitations of Manual Review and Metadata Checks</h2>
<p>Relying on manual review or file metadata does not reliably stop synthetic identity attacks. Studies on human perception show that untrained reviewers identify modern GAN and Diffusion portraits close to random chance (~50% accuracy), which makes manual screening slow and error-prone at banking scale. Metadata checks are equally fragile because mobile apps, web browsers, and messaging gateways routinely strip EXIF camera headers and re-encode images into JPEG streams before files reach backend servers.</p>
<p>Two additional operational issues complicate deployment. First, real attackers are not restricted to a single generator; a detector fitted to one GAN architecture often loses accuracy when tested against diffusion models or localized facial inpainting. Second, e-KYC fraud teams and compliance auditors require calibrated risk tiers and visual cues that explain why an image was flagged, so that borderline cases can be reviewed consistently.</p>

<h2 class="sub-h">2.3 Problem Formulation, Stakeholders, and Evaluation Metrics</h2>
<p>We formulate synthetic face screening as a calibrated binary classification and visual-localization task. Given an uploaded image <i>I</i>, the pipeline validates the file format and byte integrity, detects and crops the primary face region <i>I<sub>face</sub></i> &isin; &Ropf;<sup>224&times;224&times;3</sup>, estimates the probability <i>p</i> = <i>P</i>(<i>y</i> = 1 | <i>I<sub>face</sub></i>) where <i>y</i> = 0 indicates a real human face and <i>y</i> = 1 indicates an AI-generated face, routes <i>p</i> into three e-KYC decision tiers (Approve, Manual Review, or Flag/Reject), and renders Grad-CAM and 2D FFT plots for analyst inspection. Table 1 summarizes the target stakeholders, engineering goals, and measured results.</p>

<div class="tbl-cap">Table 1: Target Stakeholders and System Evaluation Metrics</div>
<table class="acad-tbl">
  <thead><tr><th style="width:23%;">Stakeholder</th><th style="width:37%;">Operational Requirement and Target</th><th style="width:40%;">Measured System Outcome</th></tr></thead>
  <tbody>
    <tr><td>e-KYC Fraud Analysts</td><td>Rapid screening with visual evidence for escalated cases</td><td>Grad-CAM overlay, 2D FFT spectrum, and three-tier risk routing in the live application</td></tr>
    <tr><td>Banks and Fintech Teams</td><td>Test F1 &ge; 0.92, ROC-AUC &ge; 0.96, and a low-FPR operating point</td><td>0.9331 F1 and 0.9796 ROC-AUC at <i>t</i> = 0.49; 97.14% precision (2.59% FPR) at <i>t</i> = 0.75</td></tr>
    <tr><td>Security Engineers</td><td>CPU latency below 500 ms end-to-end with input validation</td><td>70.38 ms model inference (203 to 347 ms end-to-end on CPU); 8/8 automated UAT pass</td></tr>
    <tr><td>Compliance Auditors</td><td>Clear dataset licensing, no image retention, and documented limits</td><td>MIT-licensed DS0001 dataset; in-memory inference; ablation and error taxonomy reported</td></tr>
  </tbody>
</table>

<!-- SECTION 3: RELATED WORK -->
<h1 class="sec-h">3. Related Work</h1>
<p>Progress in synthetic face generation has steadily raised the difficulty of automated detection. StyleGAN3 [9] redesigned internal signal-processing operations to eliminate spatial aliasing and reduce the periodic upsampling artifacts found in earlier GANs, while Latent Diffusion Models such as Stable Diffusion [10] synthesize faces through iterative denoising in latent space and produce noticeably different pixel statistics.</p>
<p>Several families of vision detectors have been studied in response. Wang et al. [6] showed that an ImageNet-pretrained ResNet-50 [2] fine-tuned with JPEG compression and Gaussian blur augmentation generalizes across multiple CNN-based generators. Subsequent architectures offer distinct capacity and inductive-bias trade-offs: EfficientNet-B0 [3] scales network depth, width, and resolution for compact edge inference, whereas Vision Transformers such as ViT-B/16 [4] apply global self-attention over 16&times;16 image patches. Comparing CNNs against ViTs on the same face-forensics benchmark tests whether local convolutional filters or global patch attention better capture subtle synthesis cues.</p>
<p>A parallel line of research examines frequency-domain artifacts. Durall et al. [7] and Frank et al. [8] observed that convolutional upsampling layers distort the high-frequency azimuthal power spectrum of generated images under a 2D Discrete Fourier Transform. On multi-generator datasets, however, spectral signatures vary across paradigms: Rahman et al. [1] introduced ArtiFact (IEEE ICIP 2023), covering GANs, diffusion models, transformers, and inpainting systems, and demonstrated substantial accuracy drops when classifiers encounter unseen generator families. To make convolutional classifiers auditable in operational review, Selvaraju et al. [5] proposed Grad-CAM, which projects class gradients onto the final convolutional feature map to highlight influential image regions.</p>
<p>Most published detection papers evaluate pre-cropped benchmark tensors under a single default threshold of 0.50 and omit front-end deployment steps. Our work connects these components into one reproducible pipeline on DS0001: comparing traditional frequency features, CNNs, and a Vision Transformer, quantifying blur and unseen-generator failures, calibrating an e-KYC low-FPR threshold on validation data, and pairing live face cropping with Grad-CAM and 2D FFT diagnostics.</p>

<!-- SECTION 4: PROPOSED VISION SOLUTION & SYSTEM ARCHITECTURE -->
<h1 class="sec-h">4. Proposed Vision Solution and System Architecture</h1>
<p>Figure 1 presents our five-stage e-KYC face verification pipeline. Each stage addresses a specific practical requirement between raw user uploads and analyst-facing fraud verdicts.</p>

{build_architecture_svg()}

<p>In the first stage, the input validation module checks file extensions (allowing JPG, JPEG, PNG, BMP, and WEBP while rejecting text, PDF, or binary documents), enforces a 15 MB upper size limit and non-empty byte check, decodes the image into RGB space, and verifies a minimum resolution of 64&times;64 pixels. Invalid or corrupted uploads return a descriptive error message before any neural network computation is invoked.</p>
<p>In the second stage, the face detection module aligns real-world selfies and ID portraits to the tightly framed training domain of DS0001. An OpenCV Haar Cascade frontal-face detector locates candidate faces, selects the largest bounding box, and extracts a crop expanded by a 25% margin around the face so that hairline, forehead, and jaw boundaries remain visible. If no face is found, the pipeline stops and prompts the user for a clear frontal portrait.</p>
<p>In the third stage, the cropped face is resized deterministically to 224&times;224 RGB pixels with bicubic interpolation, standardized with ImageNet channel statistics, and passed through our fine-tuned ResNet-50 model (23.51 million parameters, 89.69 MB on disk). Stage four applies validation-calibrated thresholding, supporting both a Balanced mode (<i>t</i> = 0.49) and a Strict Banking mode (<i>t</i> = 0.75), while mapping the predicted probability <i>p</i> into three operational tiers: Low Risk (<i>p</i> &lt; 0.35, auto-approve), Medium Risk (0.35 &le; <i>p</i> &lt; 0.75, route to analyst review), and High Risk (<i>p</i> &ge; 0.75, flag and reject). Finally, stage five computes a Grad-CAM heatmap from the last convolutional block (<span class="code-inline">layer4[-1]</span>) alongside the centered 2D FFT log-magnitude spectrum log(1 + |FFT(<i>I<sub>gray</sub></i>)|) entirely in memory without saving uploaded images to disk.</p>

<!-- SECTION 5: DATASET, ANNOTATION FORMAT & DATA SPLITS -->
<h1 class="sec-h">5. Image/Video Dataset, Annotation Format and Data Splits</h1>

<h2 class="sub-h">5.1 Dataset Source, Usage Rights, and Privacy Considerations</h2>
<p>All training, validation, testing, and ablation runs use a single curated dataset, DS0001 (the ArtiFact Face Subset), hosted on Kaggle (<span class="url">{KAGGLE_URL}</span>) and derived from the ArtiFact benchmark of Rahman et al. [1]. The dataset is released under the MIT License, which permits academic research, redistribution of derivative code, model training, and educational applications provided the original license notice is retained.</p>
<p>An automated integrity audit scanned all 50,000 JPEG images prior to splitting and confirmed uniform 200&times;200 RGB dimensions with zero corrupted files, zero empty files, zero unexpected file formats, and zero duplicate MD5 checksums. From a privacy and safety perspective, DS0001 consists solely of publicly released research faces (real faces originating from FFHQ and CelebA-HQ alongside synthetic faces). Our classifier performs binary authenticity screening (real versus AI-generated) and does not perform biometric identity recognition or store facial templates. Uploaded user portraits in both the local and cloud applications are processed only in transient RAM and discarded immediately after rendering results.</p>

<h2 class="sub-h">5.2 Annotation Schema and Generator Composition</h2>
<p>The dataset is balanced exactly at 25,000 real human faces (label 0) and 25,000 AI-generated faces (label 1). Synthetic samples are distributed almost identically across 13 generative models: 1,923 images each for <span class="code-inline">cips</span>, <span class="code-inline">face_synthetics</span>, <span class="code-inline">gansformer</span>, <span class="code-inline">lama</span>, <span class="code-inline">mat</span>, <span class="code-inline">projected_gan</span>, <span class="code-inline">sfhq</span>, <span class="code-inline">stable_diffusion</span>, <span class="code-inline">stargan</span>, <span class="code-inline">stylegan1</span>, <span class="code-inline">stylegan3</span>, and <span class="code-inline">taming_transformer</span>, plus 1,924 images for <span class="code-inline">stylegan2</span>. Each record in the master metadata index stores nine fields, including a 32-character MD5 hash used to enforce leakage-free splits:</p>
<div class="code-box">image_id,rel_path,label,label_name,generator,width,height,file_ext,md5_hash
DS0001_000001,real/00001.jpg,0,real,none,200,200,.jpg,4f8a...c91e
DS0001_025001,fake/00001.jpg,1,fake,stable_diffusion,200,200,.jpg,9b12...0e4a
DS0001_026924,fake/01924.jpg,1,fake,stylegan2,200,200,.jpg,7c44...a21f</div>

{fig_block(2, "eda/ds0001_annotation_examples.png", "Annotated DS0001 examples displaying image identifiers, binary class labels, uniform 200×200 RGB dimensions, and source generator tags for real portraits and four representative synthetic models.", max_h="2.80in")}

<h2 class="sub-h">5.3 Stratified and Unseen-Generator Data Splits</h2>
<p>We generated two frozen CSV split manifests using a fixed random seed (<i>SEED</i> = 42) and checked with programmatic set assertions that the training, validation, and test partitions share zero overlapping image IDs, relative paths, or MD5 digests (Table 2). The primary canonical split divides all 50,000 images into 35,000 train (70%), 7,500 validation (15%), and 7,500 test (15%) samples, stratified jointly by class and generator so every synthetic model contributes 1,346 to 1,347 training images, 288 to 289 validation images, and 288 to 289 test images at an exact 50.00% real/fake ratio.</p>
<p>To measure out-of-distribution generalization to unseen generators, we also created a hold-out split that completely excludes <span class="code-inline">stable_diffusion</span> (a diffusion model) and <span class="code-inline">stylegan3</span> (an alias-free GAN) from training and validation. That split allocates 35,961 training images and 6,347 validation images across the remaining 11 generators, leaving 7,692 balanced test images (3,846 real faces and 3,846 faces from the two withheld generators).</p>

<div class="tbl-cap">Table 2: DS0001 Split Manifest Summary and Leakage Checks (<i>SEED</i> = 42)</div>
<table class="acad-tbl compact">
  <thead><tr><th>Split Manifest</th><th>Partition</th><th class="num">Total</th><th class="num">Real (0)</th><th class="num">Fake (1)</th><th class="num">Fake Share</th><th class="num">Generators</th><th class="c">MD5 Overlap</th></tr></thead>
  <tbody>
    <tr><td rowspan="4">Canonical Stratified</td><td>Train (70%)</td><td class="num">35,000</td><td class="num">17,500</td><td class="num">17,500</td><td class="num">50.00%</td><td class="num">13 (uniform)</td><td class="c">0</td></tr>
    <tr><td>Validation (15%)</td><td class="num">7,500</td><td class="num">3,750</td><td class="num">3,750</td><td class="num">50.00%</td><td class="num">13 (uniform)</td><td class="c">0</td></tr>
    <tr><td>Test (15%)</td><td class="num">7,500</td><td class="num">3,750</td><td class="num">3,750</td><td class="num">50.00%</td><td class="num">13 (uniform)</td><td class="c">0</td></tr>
    <tr class="emp"><td>Total Canonical</td><td class="num">50,000</td><td class="num">25,000</td><td class="num">25,000</td><td class="num">50.00%</td><td class="num">13</td><td class="c">0</td></tr>
    <tr class="group-top"><td rowspan="3">Unseen-Generator Hold-Out</td><td>Train (Seen 11)</td><td class="num">35,961</td><td class="num">17,980</td><td class="num">17,981</td><td class="num">50.00%</td><td class="num">11 seen</td><td class="c">0</td></tr>
    <tr><td>Validation (Seen 11)</td><td class="num">6,347</td><td class="num">3,174</td><td class="num">3,173</td><td class="num">50.00%</td><td class="num">11 seen</td><td class="c">0</td></tr>
    <tr class="emp"><td>Test (Unseen SD + SG3)</td><td class="num">7,692</td><td class="num">3,846</td><td class="num">3,846</td><td class="num">50.00%</td><td class="num">2 held-out</td><td class="c">0</td></tr>
  </tbody>
</table>

<!-- SECTION 6: VISUAL DATASET EXPLORATION & SAMPLE IMAGES -->
<h1 class="sec-h">6. Visual Dataset Exploration and Sample Images</h1>
<p>Exploratory visual and statistical analysis was carried out across the full 50,000-image index for class counts and on a stratified subset of <i>n</i> = 4,000 images (2,000 real and 2,000 fake balanced across all 13 generators) for pixel, sharpness, and 2D FFT spectral measurements. Figure 3 confirms the uniform 70/15/15 split balance and generator distribution, while Figure 4 displays a 4&times;4 sample gallery contrasting real faces with 12 synthetic generators.</p>

{fig_block(3, "eda/fig01_class_generator_distribution.png", "Stratified 70/15/15 split counts across real and synthetic classes (Panel A) and balanced representation across all 13 synthetic generators (Panel B: 1,923 images each, 1,924 for stylegan2).", max_h="2.50in")}

{fig_block(4, "eda/fig02_sample_grid_real_vs_fake.png", "Sample gallery comparing four real faces (top row) with portraits from 12 distinct synthetic generators (rows 2–4), illustrating photorealistic quality and tightly cropped facial framing.", max_h="3.35in")}

<p>Table 3 summarizes the pixel-level and spectral findings. Real and synthetic faces show nearly identical mean brightness (0.4583 vs. 0.4487), contrast (0.2250 vs. 0.2120), and mean RGB channel levels, and Figure 5 shows that both classes span dark, high-key, blurred, sharp, and color-cast environments. Global color or brightness thresholds therefore offer little discriminative value. In contrast, two finer-scale signals stand out clearly in Figures 6 and 7: real portraits exhibit 1.84&times; higher median Laplacian sharpness variance than synthetic portraits (0.008465 vs. 0.004592), and high-frequency 2D FFT radial power (radius <i>r</i> = 70 to 99 px) diverges in opposite directions across generator types. Compared with real faces (1.4877), StyleGAN2 rolls off steeper (1.3910, and 1.2660 across all fakes combined), whereas Stable Diffusion carries elevated high-frequency energy (1.7784, +19% above real). This observation explains why simple frequency thresholds fail across mixed generators and motivates both our handcrafted spectral baseline and multi-generator deep learning models.</p>

<div class="tbl-cap">Table 3: Pixel, Sharpness, and 2D FFT Statistics on a Stratified Sample (<i>n</i> = 4,000)</div>
<table class="acad-tbl compact">
  <thead><tr><th style="width:27%;">Image Statistic</th><th class="num" style="width:18%;">Real (<i>n</i> = 2,000)</th><th class="num" style="width:23%;">Synthetic (<i>n</i> = 2,000)</th><th style="width:32%;">Key Observation</th></tr></thead>
  <tbody>
    <tr><td>Mean Luminance (Brightness)</td><td class="num">0.4583 &plusmn; 0.1092</td><td class="num">0.4487 &plusmn; 0.1102</td><td>Nearly identical global brightness distributions</td></tr>
    <tr><td>Mean Contrast (Luminance Std)</td><td class="num">0.2250 &plusmn; 0.0479</td><td class="num">0.2120 &plusmn; 0.0494</td><td>Substantial overlap across lighting conditions</td></tr>
    <tr class="emp"><td>Median Sharpness (Laplacian Var)</td><td class="num">0.008465</td><td class="num">0.004592</td><td>Real faces are 1.84&times; sharper on median texture variance</td></tr>
    <tr><td>Mean RGB Channels [R, G, B]</td><td class="num">[0.546, 0.430, 0.373]</td><td class="num">[0.526, 0.424, 0.375]</td><td>Minimal global channel offset between classes</td></tr>
    <tr class="emp"><td>2D FFT Tail Power (<i>r</i> = 70–99)</td><td class="num">1.4877</td><td class="num">1.2660 (All)<br>1.3910 (SG2) / 1.7784 (SD)</td><td>GANs drop off steeper; Stable Diffusion shows elevated high-frequency tail</td></tr>
  </tbody>
</table>

{fig_block(5, "eda/fig03_environmental_variations.png", "Representative environmental variations in DS0001 covering low-light, high-key exposure, soft-focus blur, sharp skin texture, contrast extremes, and warm/cool lighting casts.", max_h="2.50in")}

{fig_block(6, "eda/fig04_pixel_brightness_blur_stats.png", "Distributions of brightness, contrast, log10 Laplacian sharpness variance, and mean RGB channels on the 4,000-image stratified sample, illustrating the sharpness gap between real and synthetic faces.", max_h="2.65in")}

{fig_block(7, "eda/fig05_average_fft_spectrum.png", "Mean 2D FFT log-magnitude spectra (Real, StyleGAN2, Stable Diffusion) and 1D azimuthal radial power profiles showing opposite high-frequency behavior between GAN and diffusion synthesis.", max_h="2.20in")}

<!-- SECTION 7: PREPROCESSING & AUGMENTATION -->
<h1 class="sec-h">7. Image/Video Preprocessing and Augmentation</h1>
<p>The preprocessing pipeline separates deterministic evaluation transforms from stochastic training augmentations so validation and test measurements remain reproducible across runs. For validation, test, and production inference, every image undergoes 224&times;224 bicubic resizing, conversion to an RGB floating-point tensor in [0, 1], and ImageNet channel normalization (mean = [0.485, 0.456, 0.406], std = [0.229, 0.224, 0.225]).</p>
<p>Two training-only augmentation regimes were implemented. Baseline neural models (M2a, M2b, M3, M4, and OPT-1) use a basic regime consisting of 224&times;224 resizing followed by random horizontal flipping (<i>p</i> = 0.5) and ImageNet normalization. For the OPT-2 optimization and the unseen-generator ablation, we extend training augmentation to simulate web and mobile re-encoding: random horizontal flipping (<i>p</i> = 0.5), in-memory JPEG recompression with quality <i>q</i> sampled uniformly from [40, 95] (<i>p</i> = 0.5), Gaussian blur with radius <i>r</i> in [0.3, 1.2] (<i>p</i> = 0.35), and mild color jitter (brightness, contrast, and saturation factor 0.12; hue 0.03; <i>p</i> = 0.4). Figure 8 illustrates each transformation on a real portrait and a Stable Diffusion portrait. Automated unit tests executed with <span class="code-inline">pytest</span> pass all 7/7 checks, verifying output tensor dimensions (3&times;224&times;224), absence of NaN or infinite values, exact determinism across repeated evaluation calls, and stochastic variation during training.</p>

{fig_block(8, "eda/fig06_augmentation_preview.png", "Visual verification of deterministic 224×224 resizing alongside training-only augmentations (horizontal flip, JPEG q ≈ 45 recompression, Gaussian blur, and combined augmentation) on real and Stable Diffusion faces.", max_h="2.50in")}

<!-- SECTION 8: VISION MODELS, BASELINES & EXPERIMENTAL SETUP -->
<h1 class="sec-h">8. Vision Models, Baselines and Experimental Setup</h1>

<h2 class="sub-h">8.1 Model Families and Architectures</h2>
<p>Four models spanning three distinct vision paradigms were implemented and benchmarked on identical data splits. As a non-deep-learning reference (Family 1), our traditional computer vision baseline (M1) extracts 46 handcrafted forensic features from each 200&times;200 image without pre-trained weights: 16 azimuthal 2D FFT radial power bins, 10 uniform Local Binary Pattern (LBP) texture histogram bins, 15 mean and standard deviation color statistics across RGB, YCbCr, and HSV color spaces, 3 inter-channel color correlations, and 2 Laplacian gradient sharpness measures. After feature standardization, we trained both a Random Forest (300 trees) and an RBF-kernel SVM (<i>C</i> = 10) on a 15,001-image stratified training subset and evaluated on all 7,500 test images. Because the RBF-SVM achieved higher validation F1 than Random Forest (0.7324 vs. 0.7110), RBF-SVM was retained as M1. Figure 9 plots the top 15 features by Random Forest Gini importance, showing that six high-frequency 2D FFT radial bins (bins 10 through 15) rank highest, followed by YCbCr chrominance and Laplacian sharpness terms.</p>
<p>Within the convolutional neural network family (Family 2), we evaluated both a classic residual network and a lightweight mobile architecture initialized from ImageNet-1K weights. ResNet-50 [2] (23.51M parameters, 89.69 MB) was trained in two modes to isolate the value of end-to-end representation adaptation: M2a freezes the entire convolutional backbone and fits only a 2-class linear head (4,098 trainable parameters), while M2b unfreezes all layers for full fine-tuning. EfficientNet-B0 [3] (M3: 4.01M parameters, 15.30 MB, 5.9&times; smaller than ResNet-50) was fine-tuned end-to-end to quantify the accuracy cost of minimizing memory footprint.</p>
<p>To represent attention-based architectures (Family 3), we fine-tuned ViT-B/16 [4] (M4: 85.80M parameters, 327.30 MB), which tokenizes each 224&times;224 face into 16&times;16 patches processed by 12 multi-head self-attention layers. Including ViT-B/16 directly tests whether global patch-level modeling outperforms convolutional local texture extraction on multi-generator face forensics.</p>

<h2 class="sub-h">8.2 Training Configuration and Evaluation Protocol</h2>
<p>All neural networks were trained on Kaggle NVIDIA Tesla T4 GPUs (16 GB VRAM) using PyTorch automatic mixed precision, Cross-Entropy loss, fixed random seed 42, and identical canonical partitions. Model checkpoints were selected solely by highest validation F1-score, keeping the 7,500-image test set isolated until final scoring. Table 4 details the training hyperparameters for all baseline, optimization, and ablation runs, and Table 5 with Figure 10 report the baseline benchmark results.</p>

<div class="tbl-cap">Table 4: Training Hyperparameters Across Baseline, Optimization, and Ablation Runs</div>
<table class="acad-tbl compact">
  <thead><tr><th>Exp ID</th><th>Architecture</th><th>Pretrained</th><th>Augmentation</th><th>Optimizer and Schedule</th><th class="num">LR</th><th class="num">Epochs</th><th class="num">Batch</th></tr></thead>
  <tbody>
    <tr><td>M1</td><td>RBF-SVM (46 FFT+LBP+Color)</td><td>No</td><td>None</td><td>scikit-learn RBF (<i>C</i> = 10)</td><td class="num">-</td><td class="num">-</td><td class="num">15k train</td></tr>
    <tr><td>M2a</td><td>ResNet-50 (Frozen Probe)</td><td>ImageNet-1K</td><td>Basic (Flip)</td><td>Adam (head only)</td><td class="num">1e-3</td><td class="num">3</td><td class="num">64</td></tr>
    <tr class="emp"><td>M2b</td><td>ResNet-50 (Fine-Tuned)</td><td>ImageNet-1K</td><td>Basic (Flip)</td><td>Adam (constant LR)</td><td class="num">1e-4</td><td class="num">5</td><td class="num">64</td></tr>
    <tr><td>M3</td><td>EfficientNet-B0</td><td>ImageNet-1K</td><td>Basic (Flip)</td><td>Adam (constant LR)</td><td class="num">1e-4</td><td class="num">5</td><td class="num">64</td></tr>
    <tr><td>M4</td><td>ViT-B/16</td><td>ImageNet-1K</td><td>Basic (Flip)</td><td>Adam (constant LR)</td><td class="num">3e-5</td><td class="num">5</td><td class="num">32</td></tr>
    <tr><td>OPT-1</td><td>ResNet-50 (Optimized LR)</td><td>ImageNet-1K</td><td>Basic (Flip)</td><td>AdamW + Warmup + CosineLR + LS 0.05</td><td class="num">2e-4</td><td class="num">7</td><td class="num">64</td></tr>
    <tr class="emp"><td>OPT-2</td><td>ResNet-50 (Robust Final)</td><td>ImageNet-1K</td><td>Robust (JPEG+Blur+Jitter)</td><td>AdamW + Warmup + CosineLR + LS 0.05</td><td class="num">2e-4</td><td class="num">7</td><td class="num">64</td></tr>
    <tr><td>ABL-1B</td><td>ResNet-50 (Unseen-Gen)</td><td>ImageNet-1K</td><td>Robust (JPEG+Blur+Jitter)</td><td>AdamW + Warmup + CosineLR + LS 0.05</td><td class="num">2e-4</td><td class="num">5</td><td class="num">64</td></tr>
  </tbody>
</table>

{fig_block(9, "models/fig07_m1_feature_importance.png", "Top 15 handcrafted forensic features ranked by Random Forest Gini importance for M1. Six high-frequency 2D FFT radial bins (bins 10–15) occupy the top six ranks alongside YCbCr chrominance and Laplacian sharpness.", max_h="2.45in")}

<div class="tbl-cap">Table 5: Baseline Comparison Across Four Models and Three Vision Families (Test Set, <i>n</i> = 7,500)</div>
<table class="acad-tbl compact">
  <thead><tr><th>ID</th><th>Model</th><th>Family</th><th class="num">Params</th><th class="num">Size</th><th class="num">Val F1</th><th class="num">Test Acc</th><th class="num">Prec.</th><th class="num">Recall</th><th class="num">Test F1</th><th class="num">ROC-AUC</th></tr></thead>
  <tbody>{t1_rows}</tbody>
</table>

{fig_block(10, "models/fig08_baseline_model_comparison.png", "Baseline comparison across all four models and three families on the canonical test set (Panel A) alongside validation F1 learning curves across epochs (Panel B). Full fine-tuning of ResNet-50 (M2b) gains +14.32% F1 over the frozen probe (M2a) and outperforms EfficientNet-B0 and ViT-B/16.", max_h="2.45in")}

<!-- SECTION 9: OPTIMIZATION, FINE-TUNING & ABLATION RESULTS -->
<h1 class="sec-h">9. Optimization, Fine-Tuning and Ablation Results</h1>
<p>Because fine-tuned ResNet-50 (M2b) achieved the highest baseline test accuracy (91.31%), F1-score (0.9134), and ROC-AUC (0.9726) with fast GPU inference (6.30 ms/image), we selected it for three sequential optimization experiments and two controlled ablations (Tables 6 and 7).</p>
<p>In OPT-1, replacing constant-rate Adam (1e-4 for 5 epochs) with AdamW (learning rate 2e-4, weight decay 1e-2), a 1-epoch linear warmup with cosine learning-rate decay, and label smoothing (0.05) over 7 epochs improved clean test accuracy from 91.31% to 93.75% (+2.44%), test F1 from 0.9134 to 0.9373 (+0.0239), and ROC-AUC from 0.9726 to 0.9810.</p>
<p>In OPT-2, adding stochastic JPEG compression (<i>q</i> = 40 to 95), Gaussian blur (<i>r</i> = 0.3 to 1.2), and color jitter during training maintained high clean test performance (93.40% accuracy, 0.9333 F1, 0.9796 ROC-AUC). However, when evaluated on a severe simultaneous degradation stress test (JPEG <i>q</i> = 60 combined with Gaussian blur <i>r</i> = 0.8), both OPT-1 and OPT-2 dropped sharply to 56.33% and 55.76% accuracy (0.7105 and 0.7089 ROC-AUC), as shown in Figure 11. Inspecting the confusion counts explains why: on heavily blurred inputs, OPT-2 retained 98.83% fake recall (only 44 missed fakes out of 3,750) while misclassifying 3,274 of 3,750 real faces as synthetic. Aggressive blurring strips high-frequency skin pores from real photographs, pushing their texture statistics toward the smoother synthetic distribution identified in Section 6 (1.84&times; sharpness difference). Training augmentation alone cannot recover erased high-frequency detail, which indicates that an upstream capture sharpness check is needed in real e-KYC pipelines.</p>
<p>In OPT-3, we swept decision thresholds strictly on the 7,500-image validation set without inspecting test labels (Figure 12). Selecting the validation F1 optimum yields <i>t</i> = 0.49 (Balanced mode), giving 93.37% test accuracy, 0.9331 F1, 94.16% precision, and 92.48% recall. Selecting the lowest false-positive operating point constrained to validation FPR &le; 3% yields <i>t</i> = 0.75 (Strict Banking mode), increasing test precision to 97.14% and reducing false rejections of authentic customers from 215 down to 97 out of 3,750 (2.59% FPR) while retaining 87.95% fake recall.</p>
<p>Finally, the unseen-generator ablation (ABL-1B) trained OPT-2 ResNet-50 solely on 11 generators and evaluated it on the two withheld paradigms (<span class="code-inline">stable_diffusion</span> and <span class="code-inline">stylegan3</span>). Although validation accuracy on the 11 seen generators reached 94.33% (0.9857 ROC-AUC), zero-shot accuracy on the held-out test set fell to 56.76% (0.2989 F1, 0.6168 ROC-AUC), with unseen recall dropping to 8.68% on Stable Diffusion and 28.19% on StyleGAN3. This result quantifies the generalization boundary of static supervised detectors when confronting newly introduced generator architectures.</p>

<div class="tbl-cap">Table 6: Before and After Optimization Results on the Canonical Test Set (<i>n</i> = 7,500)</div>
<table class="acad-tbl compact">
  <thead><tr><th>Optimization</th><th>Before / After Configuration</th><th>Test Condition</th><th class="num">Acc</th><th class="num">Prec.</th><th class="num">Recall</th><th class="num">F1</th><th class="num">ROC-AUC</th></tr></thead>
  <tbody>{t2_rows}</tbody>
</table>

<div class="tbl-cap">Table 7: Ablation Results for Degradation Augmentation (ABL-1A) and Unseen-Generator Hold-Out (ABL-1B)</div>
<table class="acad-tbl compact">
  <thead><tr><th>Ablation Study</th><th>Configuration</th><th>Evaluation Split</th><th class="num">Accuracy</th><th class="num">F1-Score</th><th class="num">ROC-AUC</th></tr></thead>
  <tbody>{t3_rows}</tbody>
</table>

{fig_block(11, "models/fig09_robustness_before_after.png", "Clean versus degraded (JPEG q = 60 and Gaussian blur r = 0.8) test F1 and ROC-AUC before (OPT-1) and after (OPT-2) degradation augmentation.", max_h="2.40in")}

{fig_block(12, "models/fig10_threshold_pr_roc_curve.png", "Test ROC curve marked with Default (t = 0.50), Balanced Best-F1 (t = 0.49), and Strict Banking Low-FPR (t = 0.75) operating points (Panel A), and the validation-only threshold sweep (Panel B).", max_h="2.40in")}

<!-- SECTION 10: TASK-SPECIFIC EVALUATION & MODEL COMPARISON -->
<h1 class="sec-h">10. Task-Specific Evaluation and Model Comparison</h1>
<p>Models are compared across classification metrics (Accuracy, Precision, Recall, F1-score, ROC-AUC), false positive versus false negative trade-offs, per-generator detection rate across all 13 synthetic families, parameter size, and single-image inference latency on GPU and CPU. Standard binary evaluation metrics follow:</p>

<div class="formula-box">
  F1 = 2 &middot; (Precision &middot; Recall) / (Precision + Recall), &nbsp;&nbsp;&nbsp; FPR = FP / (FP + TN), &nbsp;&nbsp;&nbsp; Specificity = TN / (TN + FP).
</div>

<div class="tbl-cap">Table 8: End-to-End Model Comparison on Classification Metrics, Size, and Latency (Test Set, <i>n</i> = 7,500)</div>
<table class="acad-tbl compact">
  <thead><tr><th>ID</th><th>Model Configuration</th><th class="num">Params</th><th class="num">Size</th><th class="num">Acc</th><th class="num">Prec.</th><th class="num">Rec.</th><th class="num">F1</th><th class="num">AUC</th><th class="num">GPU ms</th><th class="num">CPU ms</th></tr></thead>
  <tbody>{t4_rows}</tbody>
</table>

<p>We select ResNet-50 (OPT-2 with validation-calibrated thresholds) for deployment. It outperforms the handcrafted M1 baseline by +20.11 percentage points in F1 and reduces total test errors by 74.1%, from 1,921 errors down to 497 errors across 7,500 images (Figure 13). Compared with ViT-B/16, ResNet-50 delivers higher accuracy and F1 while requiring 3.6&times; less storage (89.69 MB vs. 327.30 MB) and running 2.9&times; faster on GPU (6.17 ms vs. 18.25 ms). On a standard CPU without GPU acceleration, model inference averages 70.38 ms/image (~14.2 FPS), staying well within the 500 ms end-to-end budget. Table 9 and Figure 14 break down detection rates across all 13 synthetic generators and authentic human faces: eight generators reach 97.92% to 100.00% recall, real face specificity stands at 94.27% (rising to 97.41% under Strict Banking mode at <i>t</i> = 0.75), and the remaining errors concentrate in five photorealistic and inpainting models.</p>

{fig_block(13, "eval/fig11_confusion_matrices.png", "Test-set confusion matrices comparing M1 RBF-SVM (1,921 errors) against the final fine-tuned ResNet-50 at t = 0.49 (497 errors: 215 FP and 282 FN, a 74.1% error reduction).", max_h="2.50in")}

<div class="tbl-cap">Table 9: Per-Generator Detection Rate Across 13 Synthetic Generators and Real Specificity (Final ResNet-50, <i>t</i> = 0.49)</div>
<table class="acad-tbl compact">
  <thead><tr><th>Generator</th><th>Generative Paradigm</th><th>Class</th><th class="num">Test <i>n</i></th><th class="num">Correct</th><th class="num">Missed</th><th class="num">Rate (%)</th><th class="num">Mean <i>P</i>(Fake)</th></tr></thead>
  <tbody>{t5_rows}</tbody>
</table>

{fig_block(14, "eval/fig12_per_generator_performance.png", "Detection rate across all 13 synthetic generators and real face specificity (94.3%) plotted against overall test accuracy (93.37%, dashed line).", max_h="2.90in")}

<!-- SECTION 11: PREDICTION VISUALIZATIONS, EXPLAINABILITY & ERROR ANALYSIS -->
<h1 class="sec-h">11. Prediction Visualizations, Explainability and Error Analysis</h1>

<h2 class="sub-h">11.1 Grad-CAM Localization and 2D FFT Spectral Inspection</h2>
<p>Spatial explainability is computed using Grad-CAM [5] on ResNet-50&rsquo;s final convolutional block (<span class="code-inline">layer4[-1]</span>), paired with centered 2D FFT log-magnitude spectra for individual test portraits. Figure 15 shows high-confidence correct predictions across authentic portraits (<i>P</i>(Fake) = 0.001 to 0.003) and four synthetic families (Stable Diffusion, StyleGAN2, Taming Transformer, and StarGAN; <i>P</i>(Fake) = 0.994 to 0.998). Activation maps concentrate directly on facial cues, including specular eye highlights, cheek and forehead skin micro-texture, jawlines, and hairline transitions. Figure 16 displays the paired 2D FFT spectra for individual real and generated portraits, highlighting the periodic roll-off patterns of StyleGAN2 and elevated high-frequency spectral energy in Stable Diffusion and Taming Transformer outputs.</p>

{fig_block(15, "xai/fig13_gradcam_correct_predictions.png", "Grad-CAM (layer4[-1]) overlays for correctly classified authentic portraits (rows 1–2, P(Fake) = 0.001–0.003) and synthetic generators (rows 3–4: Stable Diffusion, StyleGAN2, Taming Transformer, and StarGAN; P(Fake) = 0.994–0.998).", max_h="3.45in")}

{fig_block(16, "xai/fig15_fft_real_vs_fake_cases.png", "Spatial portraits paired with 2D FFT log-magnitude spectra comparing an authentic real face against StyleGAN2, Stable Diffusion, and Taming Transformer portraits.", max_h="2.40in")}

<h2 class="sub-h">11.2 Failure-Case Taxonomy (497 Errors Across 7,500 Test Images)</h2>
<p>Evaluating every prediction on the canonical 7,500-image test set yields 497 misclassifications (6.63%), split between 215 false positives (5.73% of 3,750 real portraits) and 282 false negatives (7.52% of 3,750 synthetic portraits). The highest-confidence false positives (<span class="code-inline">DS0001_036782</span>, <span class="code-inline">DS0001_049079</span>, <span class="code-inline">DS0001_049087</span>, and <span class="code-inline">DS0001_049291</span>, with <i>P</i>(Fake) = 0.980 to 0.986; Figure 17, top rows) consist mainly of soft-focus vintage photographs, painted or engraved portraits, and heavily smoothed faces whose muted high-frequency skin texture resembles synthetic smoothness. Switching to the calibrated Strict Banking threshold (<i>t</i> = 0.75) eliminates 54.9% of these false positives (215 down to 97).</p>
<p>False negatives exhibit an even sharper concentration: 263 of all 282 missed synthetic faces (93.3%) come from just five generators, whereas the other eight generators combined produce only 19 misses out of 2,308 test images (99.18% recall). Table 10 lists the breakdown and primary forensic cause for each difficult generator, and Figure 17 (bottom rows) shows Grad-CAM overlays on the hardest missed fakes.</p>

<div class="tbl-cap">Table 10: Breakdown of All 282 False Negatives on the Canonical Test Set</div>
<table class="acad-tbl compact">
  <thead><tr><th>Generator</th><th>Paradigm</th><th class="num">Test <i>n</i></th><th class="num">Missed (FN)</th><th class="num">Share of FN</th><th class="num">Recall</th><th>Observed Cause</th></tr></thead>
  <tbody>
    <tr><td><span class="code-inline">stylegan3</span></td><td>Alias-free GAN</td><td class="num">288</td><td class="num">74</td><td class="num">26.2%</td><td class="num">74.31%</td><td>Alias-free synthesis removes classic GAN upsampling grid artifacts</td></tr>
    <tr><td><span class="code-inline">stylegan2</span></td><td>Style-based GAN</td><td class="num">288</td><td class="num">59</td><td class="num">20.9%</td><td class="num">79.51%</td><td>Realistic skin pores and lighting closely match FFHQ real portraits</td></tr>
    <tr><td><span class="code-inline">mat</span></td><td>Transformer Inpaint</td><td class="num">289</td><td class="num">54</td><td class="num">19.1%</td><td class="num">81.31%</td><td>Partial inpainting leaves real camera pixels outside the edited mask</td></tr>
    <tr><td><span class="code-inline">projected_gan</span></td><td>Feature-Projected GAN</td><td class="num">288</td><td class="num">43</td><td class="num">15.2%</td><td class="num">85.07%</td><td>Multi-scale discriminators match mid-level facial texture statistics</td></tr>
    <tr><td><span class="code-inline">lama</span></td><td>Fourier Inpainting</td><td class="num">289</td><td class="num">33</td><td class="num">11.7%</td><td class="num">88.58%</td><td>Localized Fourier inpainting preserves real background and skin cues</td></tr>
    <tr class="emp"><td>Other 8 Generators</td><td>Mixed (SD, CIPS, StarGAN...)</td><td class="num">2,308</td><td class="num">19</td><td class="num">6.7%</td><td class="num">99.18%</td><td>Stronger global spectral and semantic synthesis artifacts</td></tr>
  </tbody>
</table>

{fig_block(17, "xai/fig14_failure_cases_fp_fn.png", "Hardest failure cases paired with Grad-CAM overlays: top two rows display the four highest-confidence False Positives (soft-focus and vintage real portraits); bottom two rows display the four lowest-scoring False Negatives (StyleGAN2/3 and partial-inpainting MAT/LaMa portraits).", max_h="3.45in")}

<!-- SECTION 12: WORKING APPLICATION & INDUSTRY RELEVANCE -->
<h1 class="sec-h">12. Working Computer Vision Application and Industry Relevance</h1>

<h2 class="sub-h">12.1 Local and Cloud Deployment</h2>
<p>The calibrated ResNet-50 model and supporting vision modules (input validation, OpenCV face cropping, Grad-CAM localization, and 2D FFT rendering) are deployed through two synchronized interfaces built on the same inference codebase. A public cloud version built with Gradio runs live on Hugging Face Spaces ZeroGPU (<span class="url">{LIVE_URL}</span>), allowing reviewers to test uploaded portraits, webcam captures, or built-in sample faces directly in a browser without local setup. A local Streamlit interface (<span class="code-inline">streamlit run 07_app/app.py</span>) provides an offline backup with identical functionality, including interactive switching between Balanced mode (<i>t</i> = 0.49) and Strict Banking mode (<i>t</i> = 0.75) plus per-request latency reporting.</p>

<h2 class="sub-h">12.2 Automated End-to-End Application Testing</h2>
<p>An automated <span class="code-inline">pytest</span> suite tests eight end-to-end scenarios covering real portraits, synthetic portraits, non-face scenes, unsupported file extensions, corrupted and empty files, undersized images, and strict-threshold inference. All 8/8 tests pass on a standard local CPU within 203.3 to 346.9 ms per image, including face detection, cropping, ResNet-50 forward pass, Grad-CAM generation, and FFT plotting (Table 11). Figures 18, 19, and 20 present the rendered application outputs for authentic approval, Stable Diffusion fraud detection, and invalid-input rejection.</p>

<div class="tbl-cap">Table 11: End-to-End Automated Application UAT Results (Local CPU)</div>
<table class="acad-tbl compact">
  <thead><tr><th style="width:7%;">ID</th><th style="width:27%;">Input Scenario</th><th style="width:21%;">Expected Behavior</th><th style="width:37%;">Observed Result</th><th class="c" style="width:8%;">Status</th></tr></thead>
  <tbody>
    <tr><td>T01</td><td>Real Face #1 (sample portrait)</td><td>Authentic / Low Risk</td><td>Authentic Human Face (<i>P<sub>fake</sub></i> = 0.0014, Low Risk, 237.4 ms)</td><td class="c">PASS</td></tr>
    <tr><td>T02</td><td>Real Face #2 (sample portrait)</td><td>Authentic / Low Risk</td><td>Authentic Human Face (<i>P<sub>fake</sub></i> = 0.0022, Low Risk, 346.9 ms)</td><td class="c">PASS</td></tr>
    <tr><td>T03</td><td>AI Face (Stable Diffusion)</td><td>AI-Generated / High Risk</td><td>Suspected AI Face (<i>P<sub>fake</sub></i> = 0.9980, High Risk, 281.2 ms)</td><td class="c">PASS</td></tr>
    <tr><td>T04</td><td>AI Face (StyleGAN2)</td><td>AI-Generated / High Risk</td><td>Suspected AI Face (<i>P<sub>fake</sub></i> = 0.9976, High Risk, 203.3 ms)</td><td class="c">PASS</td></tr>
    <tr><td>T05</td><td>Non-face landscape image</td><td>No-face warning returned</td><td>Face detector returns false; warning displayed cleanly</td><td class="c">PASS</td></tr>
    <tr><td>T06</td><td>Unsupported file (.txt / .pdf)</td><td>Rejected by validator</td><td>Validation fails; unsupported extension message shown</td><td class="c">PASS</td></tr>
    <tr><td>T07</td><td>Corrupted .jpg and 0-byte file</td><td>Rejected by validator</td><td>Validation fails; decode error caught cleanly</td><td class="c">PASS</td></tr>
    <tr><td>T08</td><td>24&times;24 image &amp; Strict <i>t</i> = 0.75</td><td>Tiny blocked; strict flags AI</td><td>24&times;24 rejected; Strict <i>t</i> = 0.75 flags AI face (0.9980)</td><td class="c">PASS</td></tr>
  </tbody>
</table>

{fig_block(18, "app/fig16_app_real_prediction.png", "Application output on an authentic human face (T01): cropped 224×224 input, Low Risk verdict (P(Fake) = 0.14%, 237.4 ms CPU), Grad-CAM overlay, and 2D FFT spectrum.", max_h="2.05in")}

{fig_block(19, "app/fig17_app_fake_prediction_gradcam.png", "Application output on a Stable Diffusion synthetic portrait (T03): High Risk flag (P(Fake) = 99.80%, 281.2 ms CPU) accompanied by localized Grad-CAM facial artifact heatmap and 2D FFT spectrum.", max_h="2.05in")}

{fig_block(20, "app/fig18_app_invalid_input_handling.png", "Graceful handling of invalid inputs in the web application: non-face landscape rejection (T05), unsupported file format blocking (T06), and corrupted or empty byte stream handling (T07).", max_h="1.95in")}

<h2 class="sub-h">12.3 Practical Industry Relevance</h2>
<p>In production financial onboarding, this pipeline fits directly as a fast pre-screening service in front of manual fraud review queues. Operating at 70.38 ms model inference (and under 350 ms end-to-end with visualizations) on commodity CPU hardware eliminates the need for dedicated GPU inference servers. Strict Banking calibration (<i>t</i> = 0.75) limits false rejections of legitimate applicants to 2.59% while routing ambiguous portraits (0.35 &le; <i>p</i> &lt; 0.75) to human analysts with side-by-side Grad-CAM and 2D FFT evidence. Processing images strictly in memory also aligns with standard financial data-minimization practices.</p>

<!-- SECTION 13: DISCUSSION, LIMITATIONS & FUTURE WORK -->
<h1 class="sec-h">13. Discussion, Limitations and Future Work</h1>

<h2 class="sub-h">13.1 Key Findings and Limitations</h2>
<p>Our experiments confirm that fine-tuned convolutional representations outperform both handcrafted frequency features (+20.11% F1 over M1) and a larger Vision Transformer (+2.73% F1 over M4 at 3.6&times; smaller model size) across 13 diverse face generators. At the same time, four concrete limitations emerged from our quantitative tests.</p>
<p>First, heavy simultaneous image degradation remains a major bottleneck. Under combined JPEG <i>q</i> = 60 compression and Gaussian blur <i>r</i> = 0.8, both OPT-1 (56.33%) and OPT-2 (55.76%) misclassify most blurred real faces as fake because blurring destroys natural high-frequency skin pores. Second, generalization to unseen generator paradigms is limited: holding out Stable Diffusion and StyleGAN3 completely from training lowered test accuracy from 94.33% (on 11 seen generators) to 56.76% (0.6168 ROC-AUC). Third, even when present in training, alias-free GANs (<span class="code-inline">stylegan3</span> at 74.31%, <span class="code-inline">stylegan2</span> at 79.51%) and partial-inpainting methods (<span class="code-inline">mat</span> at 81.31%) remain noticeably harder to detect than full-frame generators and account for 93.3% of all false negatives. Fourth, because the real faces in DS0001 inherit FFHQ and CelebA-HQ web distributions, demographic and camera-sensor skew cannot be ruled out without external subgroup auditing.</p>

<h2 class="sub-h">13.2 Future Work</h2>
<p>Four targeted improvements follow directly from these findings:</p>
<ol>
  <li><b>Dual-Stream Spatial and Frequency Fusion:</b> Combine ResNet-50 spatial features with a lightweight 2D FFT or noise-residual branch so the model explicitly exploits the opposing GAN and Diffusion high-frequency signatures observed during EDA.</li>
  <li><b>Capture-Time Sharpness Gate:</b> Compute Laplacian variance before inference and ask users to retake excessively blurry selfies, preventing low-focus camera captures from triggering false positives.</li>
  <li><b>Continual Adaptation and Active Liveness:</b> Periodically fine-tune on newly released face generators using replay buffers, and combine static portrait screening with short video challenge-response liveness checks.</li>
  <li><b>Demographic Fairness Auditing:</b> Measure false positive rate parity across age, gender, and skin-tone subgroups on external benchmarks such as FairFace prior to regulated banking deployment.</li>
</ol>

<!-- SECTION 14: INDIVIDUAL TEAM MEMBER CONTRIBUTIONS -->
<h1 class="sec-h">14. Individual Team Member Contributions</h1>
<p>All five members of GROUP 08 contributed equally (20% each) across data preparation, modeling, optimization, evaluation, application engineering, and documentation. All code, notebooks, evaluation tables, and figures are archived in the team GitHub repository (<span class="url">{REPO_URL}</span>). Table 12 summarizes each member&rsquo;s responsibilities and deliverables.</p>

<div class="tbl-cap">Table 12: Individual Team Member Contributions</div>
<table class="acad-tbl compact">
  <thead><tr><th class="c" style="width:6%;">Role</th><th style="width:21%;">Student Name and ID</th><th style="width:28%;">Technical Ownership</th><th style="width:38%;">Key Deliverables</th><th class="num" style="width:7%;">Share</th></tr></thead>
  <tbody>
    {contrib_rows}
    <tr class="emp"><td class="c">Total</td><td>GROUP 08 (5 Students)</td><td>End-to-End CV Pipeline and App</td><td>8 reproducible notebooks, 5 evaluation CSV tables, 20 figures, live app, and report</td><td class="num">100%</td></tr>
  </tbody>
</table>

<!-- SECTION 15: AI USAGE DECLARATION -->
<h1 class="sec-h">15. AI Usage Declaration</h1>
<p>In accordance with course academic integrity guidelines, AI assistance was used solely as a secondary productivity aid and remained below the 25% limit, accounting for approximately 15% of overall project effort. Generative AI tools (Gemini/Antigravity) were used for code scaffolding, plotting boilerplate, debugging library compatibility issues, and document layout formatting. All dataset selection, experimental design, Kaggle GPU training runs, metric checks, error analysis, local UAT execution, and Hugging Face Spaces deployment were performed and reviewed by GROUP 08. No experimental results, citations, or contribution records were fabricated. Table 13 summarizes the scope of AI assistance across the project.</p>

<div class="tbl-cap">Table 13: Summary of AI Assistance</div>
<table class="acad-tbl compact">
  <thead><tr><th style="width:11%;">Date</th><th style="width:16%;">Member(s)</th><th style="width:16%;">Tool</th><th style="width:25%;">Assistance Scope</th><th style="width:25%;">Team Review and Ownership</th><th class="num" style="width:7%;">Est.</th></tr></thead>
  <tbody>
    <tr><td>2026-11-25</td><td>Md Assaduzzaman</td><td>Gemini / Antigravity</td><td>Project plan template and documentation outline</td><td>Team selected DS0001, defined e-KYC scope, and confirmed member roles</td><td class="num">~3%</td></tr>
    <tr><td>2026-11-26</td><td>Assaduzzaman, Keya</td><td>Gemini / Antigravity</td><td>Matplotlib boilerplate and Git sync helper</td><td>Team executed Kaggle audits/EDA and verified 50k counts and 7/7 unit tests</td><td class="num">~4%</td></tr>
    <tr><td>2026-12-10</td><td>Priota, Nafiu</td><td>Gemini / Antigravity</td><td>PyTorch AMP training loop scaffolding and plot styling</td><td>Team ran all Kaggle T4 training/ablation jobs and inspected all CSV/JSON logs</td><td class="num">~4%</td></tr>
    <tr><td>2026-12-10</td><td>Ishrat Jahan</td><td>Gemini / Antigravity</td><td>Debugging OpenCV 5.1 Cascade API and HF ZeroGPU setup</td><td>Team exported weights, passed 8/8 local UAT tests, and deployed the live Space</td><td class="num">~2%</td></tr>
    <tr><td>2026-12-18</td><td>All 5 Members</td><td>Gemini / Antigravity</td><td>HTML/PDF report styling and slide layout scripts</td><td>All members cross-checked figures and metrics against raw logs before submission</td><td class="num">~2%</td></tr>
    <tr class="emp"><td colspan="5">Cumulative Estimated AI Assistance (Below 25% Course Limit)</td><td class="num">~15%</td></tr>
  </tbody>
</table>

<!-- SECTION 16: REFERENCES -->
<h1 class="sec-h">16. References</h1>
<div class="refs">
  <ol>
    <li>M. A. Rahman, B. Paul, N. H. Sarker, Z. I. A. Hakim, and S. A. Fattah, &ldquo;ArtiFact: A Large-Scale Dataset with Artificial and Factual Images for Generalizable and Robust Synthetic Image Detection,&rdquo; in <i>Proc. IEEE International Conference on Image Processing (ICIP)</i>, Kuala Lumpur, Malaysia, pp. 2200&ndash;2204, 2023. (Dataset, MIT License: <span class="url">{KAGGLE_URL}</span>).</li>
    <li>K. He, X. Zhang, S. Ren, and J. Sun, &ldquo;Deep Residual Learning for Image Recognition,&rdquo; in <i>Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)</i>, Las Vegas, NV, USA, pp. 770&ndash;778, 2016.</li>
    <li>M. Tan and Q. V. Le, &ldquo;EfficientNet: Rethinking Model Scaling for Convolutional Neural Networks,&rdquo; in <i>Proc. 36th International Conference on Machine Learning (ICML)</i>, PMLR vol. 97, pp. 6105&ndash;6114, 2019.</li>
    <li>A. Dosovitskiy, L. Beyer, A. Kolesnikov, D. Weissenborn, X. Zhai, T. Unterthiner, M. Dehghani, M. Minderer, G. Heigold, S. Gelly, J. Uszkoreit, and N. Houlsby, &ldquo;An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale,&rdquo; in <i>Proc. International Conference on Learning Representations (ICLR)</i>, 2021.</li>
    <li>R. R. Selvaraju, M. Cogswell, A. Das, R. Vedantam, D. Parikh, and D. Batra, &ldquo;Grad-CAM: Visual Explanations from Deep Networks via Gradient-Based Localization,&rdquo; in <i>Proc. IEEE International Conference on Computer Vision (ICCV)</i>, Venice, Italy, pp. 618&ndash;626, 2017.</li>
    <li>S.-Y. Wang, O. Wang, R. Zhang, A. Owens, and A. A. Efros, &ldquo;CNN-Generated Images Are Surprisingly Easy to Spot... for Now,&rdquo; in <i>Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)</i>, Seattle, WA, USA, pp. 8695&ndash;8704, 2020.</li>
    <li>R. Durall, M. Keuper, and J. Keuper, &ldquo;Watch Your Up-Convolution: CNN Based Generative Deep Neural Networks Are Failing to Reproduce Spectral Distributions,&rdquo; in <i>Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)</i>, Seattle, WA, USA, pp. 7890&ndash;7899, 2020.</li>
    <li>J. Frank, T. Eisenhofer, L. Sch&ouml;nherr, A. Fischer, D. Kolossa, and T. Holz, &ldquo;Leveraging Frequency Analysis for Deep Fake Image Recognition,&rdquo; in <i>Proc. 37th International Conference on Machine Learning (ICML)</i>, PMLR vol. 119, pp. 3247&ndash;3258, 2020.</li>
    <li>T. Karras, M. Aittala, S. Laine, E. H&auml;rk&ouml;nen, J. Hellsten, J. Lehtinen, and T. Aila, &ldquo;Alias-Free Generative Adversarial Networks (StyleGAN3),&rdquo; in <i>Advances in Neural Information Processing Systems (NeurIPS)</i>, vol. 34, pp. 852&ndash;863, 2021.</li>
    <li>R. Rombach, A. Blattmann, D. Lorenz, P. Esser, and B. Ommer, &ldquo;High-Resolution Image Synthesis with Latent Diffusion Models,&rdquo; in <i>Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)</i>, New Orleans, LA, USA, pp. 10684&ndash;10695, 2022.</li>
    <li>GROUP 08 Project Repository (MIT License): <span class="url">{REPO_URL}</span> and Live Vision Application: <span class="url">{LIVE_URL}</span>.</li>
  </ol>
</div>

</div><!-- /.report-body -->
</body>
</html>"""
    return html


def self_audit(html: str, pdf_path: Path) -> None:
    """Strict automated audit on generated HTML and PDF text."""
    body_html = html.split('<div class="report-body">', 1)[1]
    body_text_only = re.sub(r"<[^>]+>", " ", body_html)
    assert "`" not in body_text_only, "Found raw markdown backtick in report body!"
    assert "kpi-grid" not in body_html and "kpi-card" not in body_html, "Found removed KPI cards!"

    # Forbidden workflow tags, repo folder paths, and AI-slop phrases in visible body text (Pages 2+)
    forbidden = [
        "STEP-0",
        "Part 3",
        "AI-001",
        "AI-002",
        "AI-003",
        "AI-004",
        "AI-005",
        "Honest Limitations",
        "honest limitation",
        "Transparent Itemized",
        "Verified Project Outcome",
        "Verified Annotated",
        "Verified Individual",
        "Concrete Future Work Roadmap",
        "candidly",
        "actionable error mechanisms",
        "bridges this gap",
        "millisecond-scale",
        "ephemeral in-memory",
        "regulatory privacy alignment",
        "zero-guess",
        "zero crash",
        "zero retention",
        "01_management/",
        "02_data/",
        "03_preprocessing/",
        "04_notebooks/",
        "05_models/",
        "06_evaluation/",
        "08_report/",
        "07_app/validator.py",
        "07_app/face_detector.py",
        "07_app/inference.py",
        "07_app/model_config.json",
        "07_app/test_app_pipeline.py",
    ]
    for bad in forbidden:
        assert bad not in body_text_only, f"Forbidden string found in report body: {bad!r}"

    # Verify zero em-dashes in body prose
    assert "—" not in body_text_only and "&mdash;" not in body_html, "Found em-dash in body prose!"

    # Verify PDF text integrity & all 17 mandatory components + real metrics
    reader = PdfReader(str(pdf_path))
    full_text = "\n".join(p.extract_text() or "" for p in reader.pages)
    required = [
        "Daffodil International University",
        "ASSIGNMENT EVALUATION SHEET",
        "CSE437",
        "Mr. Md. Shahriar Shakil",
        "0242310005101233",
        "0242310005101223",
        "0242310005101804",
        "0242310005101253",
        "0242310005101164",
        "1. Abstract",
        "2. Industry Background and Computer Vision Problem Statement",
        "3. Related Work",
        "4. Proposed Vision Solution and System Architecture",
        "5. Image/Video Dataset, Annotation Format and Data Splits",
        "6. Visual Dataset Exploration and Sample Images",
        "7. Image/Video Preprocessing and Augmentation",
        "8. Vision Models, Baselines and Experimental Setup",
        "9. Optimization, Fine-Tuning and Ablation Results",
        "10. Task-Specific Evaluation and Model Comparison",
        "11. Prediction Visualizations, Explainability and Error Analysis",
        "12. Working Computer Vision Application and Industry Relevance",
        "13. Discussion, Limitations and Future Work",
        "14. Individual Team Member Contributions",
        "15. AI Usage Declaration",
        "16. References",
        "74.39%",
        "76.97%",
        "91.31%",
        "89.27%",
        "90.76%",
        "93.75%",
        "93.37%",
        "97.14%",
        "2.59%",
        "55.76%",
        "56.76%",
        "70.38",
        "6.17",
        "497",
        "215",
        "282",
        "MIT License",
    ]
    for req in required:
        assert req in full_text, f"Missing required text in PDF: {req!r}"

    # Verify Pages 2+ extracted text also contains zero STEP-0 / Part 3
    body_pdf_text = "\n".join(p.extract_text() or "" for p in reader.pages[1:])
    for bad in ("STEP-0", "Part 3", "Honest Limitations", "Transparent Itemized", "Verified Project Outcome", "candidly"):
        assert bad not in body_pdf_text, f"Forbidden text leaked into PDF pages 2+: {bad!r}"

    mb = pdf_path.stat().st_size / (1024 * 1024)
    print(f"[PASS] Generated {pdf_path} ({len(reader.pages)} pages, {mb:.2f} MB) — strict academic self-audit PASSED!")


def main() -> None:
    assert CHROME.is_file(), f"Chrome not found at {CHROME}"
    ev = verify_evidence()
    html = build_html(ev)
    OUT_PDF.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        hp = Path(td) / "final_report.html"
        hp.write_text(html, encoding="utf-8")
        cmd = [
            str(CHROME),
            "--headless=new",
            "--disable-gpu",
            "--allow-file-access-from-files",
            "--no-pdf-header-footer",
            f"--print-to-pdf={OUT_PDF}",
            hp.as_uri(),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, check=False)
        if res.returncode != 0 or not OUT_PDF.is_file():
            raise RuntimeError(f"Chrome PDF generation failed: {res.stderr}")
    self_audit(html, OUT_PDF)


if __name__ == "__main__":
    main()
