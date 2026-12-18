"""Build the 17-Section Final Computer Vision Project Report PDF (`STEP-019`).

Generates `08_report/Final_CV_Project_Report.pdf` via Headless Chrome from
semantic HTML/CSS with:
  - Page 1: Exact Official DIU Assignment Evaluation Sheet Cover Page
            (matching `08_report/demo/2. Assignment Top Sheet, Rubric-wise.docx`,
            including official DIU crest logo, Course Code CSE437, Section H,
            Instructor Mr. Md. Shahriar Shakil, GROUP 08 roster, and the
            Rubric-wise Marks table).
  - Sections 1–16: All remaining mandatory report sections in exact rubric order,
            incorporating verified metrics directly from `06_evaluation/tables/`
            and `06_evaluation/metrics/`, plus all 19 verified figures (`FIG00`–`FIG18`).
"""
from __future__ import annotations

import csv
import json
import subprocess
import tempfile
from pathlib import Path
from pypdf import PdfReader

REPO = Path(__file__).resolve().parents[1]
FIG_DIR = REPO / "06_evaluation" / "figures"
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
    (1, "0242310005101233", "Md Assaduzzaman", "Industry problem, DS0001 dataset & MIT license audit, leak-free splits", "STEP-001 team charter, STEP-003 50k audit & index, STEP-005 canonical & unseen-gen splits (0 MD5 overlap)"),
    (2, "0242310005101223", "Khadijatul Kobra Keya", "Visual EDA, frequency/blur analysis, preprocessing & training-only augmentation", "STEP-004 visual EDA (fig01–fig05, eda_report.md), STEP-006 transforms/dataset, fig06 & 7/7 pytest PASS"),
    (3, "0242310005101804", "Mymuna Ibnat Priota", "4 vision models across 3 families (Traditional CV, CNNs, ViT) & baseline runs", "STEP-007 M1 RBF-SVM, STEP-008 M2a/M2b ResNet-50, STEP-009 M3 EfficientNet-B0, STEP-010 M4 ViT-B/16, table01 & fig08"),
    (4, "0242310005101253", "Odito Al Nafiu", "3 optimizations (OPT-1..3), ablations (ABL-1A/B), evaluation & XAI diagnostics", "STEP-011..013 OPT-1..3 & unseen-gen ablation (table02/03, fig09/10), STEP-014..015 table04/05, fig11–fig15 & error taxonomy"),
    (5, "0242310005101164", "Ishrat Jahan", "Working vision application (Streamlit & Gradio), face-crop pipeline, UAT & HF deploy", "STEP-016..018 validator, OpenCV face cropper, Grad-CAM/FFT app, 8/8 pytest PASS, fig16–fig18 & live HF Spaces deploy"),
]


def img_uri(rel: str) -> str:
    p = (FIG_DIR / rel).resolve()
    assert p.is_file(), f"Missing figure: {p}"
    return p.as_uri()


def load_csv(name: str) -> list[dict[str, str]]:
    p = TAB_DIR / name
    assert p.is_file(), f"Missing table CSV: {p}"
    with p.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def verify_evidence() -> dict:
    """Sanity-check all required files and load verified JSON summaries."""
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
    return """
    <div class="svg-wrap">
      <svg viewBox="0 0 920 205" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">
        <defs>
          <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
            <path d="M 0 1 L 10 5 L 0 9 z" fill="#0D7A5F"/>
          </marker>
          <marker id="arr-red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
            <path d="M 0 1 L 10 5 L 0 9 z" fill="#B42318"/>
          </marker>
        </defs>
        <!-- Stage 1 -->
        <rect x="8" y="20" width="152" height="104" rx="7" fill="#FFFFFF" stroke="#0F2942" stroke-width="1.6"/>
        <rect x="8" y="20" width="152" height="27" rx="7" fill="#0F2942"/>
        <rect x="8" y="38" width="152" height="9" fill="#0F2942"/>
        <text x="84" y="38" text-anchor="middle" fill="#FFFFFF" font-size="11" font-weight="700" font-family="Segoe UI, Arial">1. Input Validator</text>
        <text x="84" y="66" text-anchor="middle" fill="#17212B" font-size="10" font-family="Segoe UI, Arial">Format, size (&le;15 MB),</text>
        <text x="84" y="81" text-anchor="middle" fill="#17212B" font-size="10" font-family="Segoe UI, Arial">RGB decode &amp; min</text>
        <text x="84" y="96" text-anchor="middle" fill="#17212B" font-size="10" font-family="Segoe UI, Arial">64&times;64 px check</text>
        <text x="84" y="114" text-anchor="middle" fill="#475569" font-size="9" font-family="Consolas">validator.py</text>

        <!-- Error path 1 -->
        <line x1="84" y1="124" x2="84" y2="152" stroke="#B42318" stroke-width="1.4" marker-end="url(#arr-red)"/>
        <rect x="14" y="156" width="140" height="36" rx="5" fill="#FEE2E2" stroke="#B42318" stroke-width="1.1"/>
        <text x="84" y="172" text-anchor="middle" fill="#991B1B" font-size="9.5" font-weight="700" font-family="Segoe UI, Arial">Reject Corrupt / .txt</text>
        <text x="84" y="185" text-anchor="middle" fill="#991B1B" font-size="8.8" font-family="Segoe UI, Arial">Clean UI Error Banner</text>

        <!-- Arrow 1->2 -->
        <line x1="160" y1="72" x2="188" y2="72" stroke="#0D7A5F" stroke-width="2" marker-end="url(#arr)"/>

        <!-- Stage 2 -->
        <rect x="192" y="20" width="156" height="104" rx="7" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="1.6"/>
        <rect x="192" y="20" width="156" height="27" rx="7" fill="#1E3A5F"/>
        <rect x="192" y="38" width="156" height="9" fill="#1E3A5F"/>
        <text x="270" y="38" text-anchor="middle" fill="#FFFFFF" font-size="11" font-weight="700" font-family="Segoe UI, Arial">2. Face Detection</text>
        <text x="270" y="66" text-anchor="middle" fill="#17212B" font-size="10" font-family="Segoe UI, Arial">OpenCV Haar Cascade</text>
        <text x="270" y="81" text-anchor="middle" fill="#17212B" font-size="10" font-family="Segoe UI, Arial">Primary Face + 25%</text>
        <text x="270" y="96" text-anchor="middle" fill="#17212B" font-size="10" font-family="Segoe UI, Arial">Context Margin Crop</text>
        <text x="270" y="114" text-anchor="middle" fill="#475569" font-size="9" font-family="Consolas">face_detector.py</text>

        <!-- Error path 2 -->
        <line x1="270" y1="124" x2="270" y2="152" stroke="#B45309" stroke-width="1.4" marker-end="url(#arr-red)"/>
        <rect x="198" y="156" width="144" height="36" rx="5" fill="#FEF3C7" stroke="#B45309" stroke-width="1.1"/>
        <text x="270" y="172" text-anchor="middle" fill="#92400E" font-size="9.5" font-weight="700" font-family="Segoe UI, Arial">No Face Detected</text>
        <text x="270" y="185" text-anchor="middle" fill="#92400E" font-size="8.8" font-family="Segoe UI, Arial">Warning (Zero Guess)</text>

        <!-- Arrow 2->3 -->
        <line x1="348" y1="72" x2="376" y2="72" stroke="#0D7A5F" stroke-width="2" marker-end="url(#arr)"/>

        <!-- Stage 3 -->
        <rect x="380" y="20" width="166" height="104" rx="7" fill="#FFFFFF" stroke="#0D7A5F" stroke-width="1.8"/>
        <rect x="380" y="20" width="166" height="27" rx="7" fill="#0D7A5F"/>
        <rect x="380" y="38" width="166" height="9" fill="#0D7A5F"/>
        <text x="463" y="38" text-anchor="middle" fill="#FFFFFF" font-size="11" font-weight="700" font-family="Segoe UI, Arial">3. ResNet-50 (OPT-2)</text>
        <text x="463" y="66" text-anchor="middle" fill="#17212B" font-size="10" font-family="Segoe UI, Arial">224&times;224 Bicubic + Norm</text>
        <text x="463" y="81" text-anchor="middle" fill="#17212B" font-size="10" font-family="Segoe UI, Arial">23.51M Params (89.7 MB)</text>
        <text x="463" y="96" text-anchor="middle" fill="#17212B" font-size="10" font-family="Segoe UI, Arial">70.4 ms CPU / 6.2 ms GPU</text>
        <text x="463" y="114" text-anchor="middle" fill="#0D7A5F" font-size="9" font-weight="700" font-family="Consolas">final_resnet50_ekyc.pt</text>

        <!-- Arrow 3->4 -->
        <line x1="546" y1="72" x2="574" y2="72" stroke="#0D7A5F" stroke-width="2" marker-end="url(#arr)"/>

        <!-- Stage 4 -->
        <rect x="578" y="20" width="156" height="104" rx="7" fill="#FFFFFF" stroke="#1D4ED8" stroke-width="1.6"/>
        <rect x="578" y="20" width="156" height="27" rx="7" fill="#1D4ED8"/>
        <rect x="578" y="38" width="156" height="9" fill="#1D4ED8"/>
        <text x="656" y="38" text-anchor="middle" fill="#FFFFFF" font-size="11" font-weight="700" font-family="Segoe UI, Arial">4. e-KYC Calibration</text>
        <text x="656" y="64" text-anchor="middle" fill="#0D7A5F" font-size="9.8" font-weight="700" font-family="Segoe UI, Arial">LOW (&lt;0.35): Approve</text>
        <text x="656" y="80" text-anchor="middle" fill="#B45309" font-size="9.8" font-weight="700" font-family="Segoe UI, Arial">MED (0.35–0.75): Review</text>
        <text x="656" y="96" text-anchor="middle" fill="#B42318" font-size="9.8" font-weight="700" font-family="Segoe UI, Arial">HIGH (&ge;0.75): Reject</text>
        <text x="656" y="114" text-anchor="middle" fill="#475569" font-size="9" font-family="Consolas">t=0.49 / t=0.75 modes</text>

        <!-- Arrow 4->5 -->
        <line x1="734" y1="72" x2="762" y2="72" stroke="#0D7A5F" stroke-width="2" marker-end="url(#arr)"/>

        <!-- Stage 5 -->
        <rect x="766" y="20" width="146" height="104" rx="7" fill="#FFFFFF" stroke="#0D7A5F" stroke-width="1.6"/>
        <rect x="766" y="20" width="146" height="27" rx="7" fill="#0D7A5F"/>
        <rect x="766" y="38" width="146" height="9" fill="#0D7A5F"/>
        <text x="839" y="38" text-anchor="middle" fill="#FFFFFF" font-size="11" font-weight="700" font-family="Segoe UI, Arial">5. Dual XAI Proof</text>
        <text x="839" y="66" text-anchor="middle" fill="#17212B" font-size="10" font-family="Segoe UI, Arial">Grad-CAM (layer4[-1])</text>
        <text x="839" y="81" text-anchor="middle" fill="#17212B" font-size="10" font-family="Segoe UI, Arial">+ 2D FFT Log-Spectrum</text>
        <text x="839" y="96" text-anchor="middle" fill="#17212B" font-size="10" font-family="Segoe UI, Arial">+ Latency &amp; Audit Card</text>
        <text x="839" y="114" text-anchor="middle" fill="#475569" font-size="9" font-family="Consolas">Zero Image Storage</text>

        <!-- Bottom note -->
        <rect x="380" y="156" width="532" height="36" rx="5" fill="#E6F4EF" stroke="#0D7A5F" stroke-width="1.1"/>
        <text x="646" y="171" text-anchor="middle" fill="#0F2942" font-size="9.8" font-weight="700" font-family="Segoe UI, Arial">Dual Production Deployment: Live Hugging Face Spaces (Gradio ZeroGPU) &amp; Local Streamlit CPU App</text>
        <text x="646" y="185" text-anchor="middle" fill="#0D7A5F" font-size="9" font-family="Consolas">End-to-End CPU Inference + Face Crop + Grad-CAM + FFT: 203–347 ms/image (8/8 Automated UAT PASS)</text>
      </svg>
    </div>
    """


def build_html(ev: dict) -> str:
    # Build Table 1 rows (Baseline 4-model comparison)
    t1_rows = ""
    for r in ev["t1"]:
        hl = ' class="hl"' if r["model_id"] == "M2b" else ""
        params = f'{float(r["params_M"]):.2f}M' if float(r["params_M"]) > 0 else "—"
        size = f'{float(r["size_MB"]):.2f} MB' if float(r["size_MB"]) > 0 else "—"
        t1_rows += (
            f'<tr{hl}><td><b>{r["model_id"]}</b></td><td>{r["model_name"]}</td><td>{r["family"]}</td>'
            f'<td class="num">{params}</td><td class="num">{size}</td>'
            f'<td class="num">{float(r["val_f1"]):.4f}</td>'
            f'<td class="num">{float(r["test_acc"])*100:.2f}%</td>'
            f'<td class="num">{float(r["test_precision"])*100:.2f}%</td>'
            f'<td class="num">{float(r["test_recall"])*100:.2f}%</td>'
            f'<td class="num"><b>{float(r["test_f1"]):.4f}</b></td>'
            f'<td class="num">{float(r["test_roc_auc"]):.4f}</td></tr>'
        )

    # Build Table 2 rows (OPT-1..3 before/after)
    t2_rows = ""
    for idx, r in enumerate(ev["t2"]):
        hl = ' class="hl"' if idx in (1, 5, 6) else ""
        t2_rows += (
            f'<tr{hl}><td><b>{r["optimization"]}</b></td><td>{r["stage"]}</td><td>{r["test_condition"]}</td>'
            f'<td class="num">{float(r["acc"])*100:.2f}%</td>'
            f'<td class="num">{float(r["precision"])*100:.2f}%</td>'
            f'<td class="num">{float(r["recall"])*100:.2f}%</td>'
            f'<td class="num"><b>{float(r["f1"]):.4f}</b></td>'
            f'<td class="num">{float(r["roc_auc"]):.4f}</td></tr>'
        )

    # Build Table 3 rows (Ablation)
    t3_rows = ""
    for idx, r in enumerate(ev["t3"]):
        hl = ' class="warn-row"' if idx in (3, 5) else ""
        t3_rows += (
            f'<tr{hl}><td><b>{r["ablation"]}</b></td><td>{r["config"]}</td><td>{r["eval_split"]}</td>'
            f'<td class="num">{float(r["acc"])*100:.2f}%</td>'
            f'<td class="num"><b>{float(r["f1"]):.4f}</b></td>'
            f'<td class="num">{float(r["roc_auc"]):.4f}</td></tr>'
        )

    # Build Table 4 rows (Master final comparison)
    t4_rows = ""
    for r in ev["t4"]:
        hl = ' class="hl"' if r["model_id"] == "FINAL" else ""
        params = f'{float(r["params_M"]):.2f}M' if float(r["params_M"]) > 0 else "—"
        size = f'{float(r["size_MB"]):.2f} MB' if float(r["size_MB"]) > 0 else "—"
        gpu_ms = f'{float(r["gpu_ms_per_img"]):.2f}' if r["gpu_ms_per_img"] else "—"
        cpu_ms = f'{float(r["cpu_ms_per_img"]):.2f}' if r["cpu_ms_per_img"] else "—"
        t4_rows += (
            f'<tr{hl}><td><b>{r["model_id"]}</b></td><td>{r["model_name"]}</td>'
            f'<td class="num">{params}</td><td class="num">{size}</td>'
            f'<td class="num">{float(r["test_acc"])*100:.2f}%</td>'
            f'<td class="num">{float(r["test_precision"])*100:.2f}%</td>'
            f'<td class="num">{float(r["test_recall"])*100:.2f}%</td>'
            f'<td class="num"><b>{float(r["test_f1"]):.4f}</b></td>'
            f'<td class="num">{float(r["test_roc_auc"]):.4f}</td>'
            f'<td class="num">{gpu_ms}</td><td class="num">{cpu_ms}</td></tr>'
        )

    # Build Table 5 rows (Per-generator detection rate)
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
        cls_attr = ' class="hl"' if g == "none" else (' class="warn-row"' if rate < 89.0 else "")
        missed = int(r["test_count"]) - int(r["correct_count"])
        t5_rows += (
            f'<tr{cls_attr}><td><span class="mono">{g}</span></td><td>{gen_meta.get(g, "—")}</td>'
            f'<td>{r["class"].capitalize()}</td>'
            f'<td class="num">{int(r["test_count"]):,}</td>'
            f'<td class="num">{int(r["correct_count"]):,}</td>'
            f'<td class="num">{missed}</td>'
            f'<td class="num"><b>{rate:.2f}%</b></td>'
            f'<td class="num">{float(r["mean_prob_fake"]):.4f}</td></tr>'
        )

    # Build Cover Sheet Submitted By & Rubric rows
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

    # Build Team Contributions rows (Section 14)
    contrib_rows = "".join(
        f'<tr><td class="c"><b>M{sl}</b></td><td><b>{name}</b><br><span class="mono">{sid}</span></td>'
        f'<td>{resp}</td><td>{deliv}</td><td class="num"><b>20%</b></td></tr>'
        for sl, sid, name, resp, deliv in TEAM
    )

    css = f"""
    @page {{
      size: A4 portrait;
      margin: 0.72in 0.65in 0.72in 0.65in;
      @top-left {{
        content: "{COURSE_CODE} Computer Vision Project Report · {GROUP_NO}";
        font-family: "Segoe UI", Arial, sans-serif;
        font-size: 8pt;
        color: #64748B;
        border-bottom: 0.6pt solid #CBD5E1;
        padding-bottom: 4pt;
        margin-bottom: 8pt;
      }}
      @top-right {{
        content: "AI-Generated Face Detection for e-KYC";
        font-family: "Segoe UI", Arial, sans-serif;
        font-size: 8pt;
        color: #64748B;
        border-bottom: 0.6pt solid #CBD5E1;
        padding-bottom: 4pt;
        margin-bottom: 8pt;
      }}
      @bottom-left {{
        content: "Department of CSE, Daffodil International University · {SEMESTER} (Section {SECTION})";
        font-family: "Segoe UI", Arial, sans-serif;
        font-size: 8pt;
        color: #64748B;
        border-top: 0.6pt solid #CBD5E1;
        padding-top: 4pt;
      }}
      @bottom-right {{
        content: "Page " counter(page) " of " counter(pages);
        font-family: "Segoe UI", Arial, sans-serif;
        font-size: 8pt;
        font-weight: 700;
        color: #0F2942;
        border-top: 0.6pt solid #CBD5E1;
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

    /* ===== COVER PAGE (Official DIU Assignment Evaluation Sheet) ===== */
    .cover-page {{
      page: cover;
      page-break-after: always;
      font-family: "Times New Roman", Georgia, serif;
      color: #111827;
    }}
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

    /* ===== BODY TYPOGRAPHY & SECTIONS ===== */
    h1.sec-h {{
      font-size: 13.5pt; font-weight: 800; color: #0F2942;
      border-bottom: 1.8pt solid #0D7A5F; padding-bottom: 3pt;
      margin: 16pt 0 7pt 0; break-after: avoid; page-break-after: avoid;
    }}
    h1.sec-h .sec-num {{ color: #0D7A5F; margin-right: 4pt; }}
    h2.sub-h {{
      font-size: 10.8pt; font-weight: 700; color: #1E3A5F;
      margin: 10pt 0 4pt 0; break-after: avoid; page-break-after: avoid;
    }}
    p {{ margin: 0 0 6.5pt 0; text-align: justify; }}
    ul, ol {{ margin: 0 0 7pt 0; padding-left: 16pt; }}
    li {{ margin-bottom: 3pt; text-align: justify; }}
    .mono {{ font-family: Consolas, "Courier New", monospace; font-size: 0.90em; }}
    .url {{ color: #0D7A5F; font-weight: 600; text-decoration: none; word-break: break-all; }}

    /* Callouts & KPI Strips */
    .abstract-box {{
      background: #F6F9FC; border: 1pt solid #CBD5E1; border-left: 4pt solid #0D7A5F;
      border-radius: 4pt; padding: 9pt 12pt; margin: 4pt 0 10pt 0;
    }}
    .kpi-grid {{
      display: grid; grid-template-columns: repeat(4, 1fr); gap: 7pt;
      margin: 8pt 0 10pt 0; break-inside: avoid;
    }}
    .kpi-card {{
      background: #FFFFFF; border: 0.8pt solid #CBD5E1; border-top: 3pt solid #0D7A5F;
      border-radius: 4pt; padding: 6pt 8pt; text-align: center;
    }}
    .kpi-card.blue {{ border-top-color: #1D4ED8; }}
    .kpi-card.navy {{ border-top-color: #0F2942; }}
    .kpi-val {{ font-size: 13.5pt; font-weight: 800; color: #0F2942; line-height: 1.15; }}
    .kpi-lbl {{ font-size: 7.8pt; color: #475569; margin-top: 2pt; }}

    .callout {{
      background: #E6F4EF; border: 0.8pt solid #0D7A5F; border-left: 3.5pt solid #0D7A5F;
      border-radius: 4pt; padding: 7pt 10pt; margin: 7pt 0 9pt 0;
      font-size: 9.2pt; break-inside: avoid;
    }}
    .callout.amber {{ background: #FEF3C7; border-color: #B45309; }}
    .callout.blue {{ background: #EBF2FF; border-color: #1D4ED8; }}
    .formula-box {{
      background: #F8FAFC; border: 0.8pt solid #CBD5E1; border-radius: 4pt;
      padding: 6pt 10pt; margin: 6pt 0 8pt 0; font-family: Cambria, Georgia, serif;
      font-size: 9.8pt; text-align: center; color: #0F2942; break-inside: avoid;
    }}
    .code-box {{
      background: #F8FAFC; border: 0.8pt solid #CBD5E1; border-radius: 4pt;
      padding: 6pt 9pt; margin: 5pt 0 8pt 0; font-family: Consolas, monospace;
      font-size: 8.1pt; line-height: 1.38; color: #1E293B; white-space: pre-wrap;
      break-inside: avoid;
    }}

    /* Data Tables */
    .tbl-cap {{
      font-size: 8.8pt; font-weight: 700; color: #0F2942;
      margin: 8pt 0 3pt 0; break-after: avoid; page-break-after: avoid;
    }}
    table.data-tbl {{
      width: 100%; border-collapse: collapse; margin: 0 0 9pt 0;
      font-size: 8.2pt; line-height: 1.30; break-inside: avoid;
    }}
    table.data-tbl.compact {{ font-size: 7.7pt; }}
    table.data-tbl thead th {{
      background: #0F2942; color: #FFFFFF; font-weight: 700;
      text-align: left; padding: 4.5pt 5.5pt; border: 0.6pt solid #0F2942;
    }}
    table.data-tbl td {{
      padding: 3.8pt 5.5pt; border: 0.5pt solid #CBD5E1; vertical-align: middle;
    }}
    table.data-tbl tbody tr:nth-child(even) {{ background: #F8FAFC; }}
    table.data-tbl tbody tr.hl {{ background: #E6F4EF; }}
    table.data-tbl tbody tr.warn-row {{ background: #FEF3C7; }}
    table.data-tbl .num {{ text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }}
    table.data-tbl .c {{ text-align: center; }}

    /* Figures */
    figure.fig-box {{
      margin: 7pt 0 10pt 0; padding: 6pt 7pt;
      background: #FFFFFF; border: 0.7pt solid #CBD5E1; border-radius: 4pt;
      text-align: center; break-inside: avoid; page-break-inside: avoid;
    }}
    figure.fig-box img {{
      width: auto; height: auto; display: block; margin: 0 auto; object-fit: contain;
    }}
    figure.fig-box figcaption {{
      margin-top: 5pt; font-size: 8.4pt; color: #334155; text-align: left; line-height: 1.34;
    }}
    .svg-wrap {{
      margin: 7pt 0 10pt 0; padding: 7pt; background: #F8FAFC;
      border: 0.8pt solid #CBD5E1; border-radius: 5pt; break-inside: avoid;
    }}
    .refs ol {{ padding-left: 18pt; font-size: 8.8pt; line-height: 1.42; }}
    .refs li {{ margin-bottom: 4.5pt; }}
    .pb {{ page-break-before: always; }}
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
<!-- COVER PAGE (EXACT OFFICIAL DIU ASSIGNMENT EVALUATION SHEET)            -->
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
<!-- SECTION 1: ABSTRACT                                                    -->
<!-- ====================================================================== -->
<h1 class="sec-h" style="margin-top:0;"><span class="sec-num">1.</span> Abstract</h1>
<div class="abstract-box">
  <p>Electronic Know Your Customer (e-KYC) identity verification systems in banking, fintech, and telecommunications increasingly face synthetic identity fraud powered by photorealistic AI face generators. Because human reviewers perform near chance level on modern synthetic portraits and upload pipelines strip EXIF metadata, an automated, calibrated, and explainable Computer Vision defense is essential. In this project, <b>GROUP 08</b> designs, benchmarks, optimizes, and deploys an end-to-end AI-generated face detection pipeline trained on the <b>DS0001 (ArtiFact Face Subset)</b> dataset comprising <b>50,000 balanced RGB face images</b> (25,000 authentic human faces and 25,000 synthetic faces spanning <b>13 generative paradigms</b>, including GANs, Latent Diffusion, Vision Transformers, neural inpainting, and 3D procedural synthesis, MIT License). Strict MD5-deduplicated, jointly stratified 70/15/15 splits (35,000 Train / 7,500 Val / 7,500 Test) guarantee zero data leakage.</p>
  <p>We systematically benchmark <b>four vision architectures across three distinct methodological families</b>: a handcrafted frequency/texture/color <b>RBF-SVM</b> baseline (M1: 74.39% Acc, 0.7320 F1), <b>ResNet-50</b> comparing frozen linear probing (M2a: 76.97% Acc) against full fine-tuning (M2b: 91.31% Acc, 0.9134 F1, +14.32% F1 jump), lightweight <b>EfficientNet-B0</b> (M3: 89.27% Acc, 15.30 MB), and Vision Transformer <b>ViT-B/16</b> (M4: 90.76% Acc, 327.30 MB). Three controlled optimizations on the winning ResNet-50 backbone&mdash;<b>OPT-1</b> (AdamW + CosineAnnealingLR + Label Smoothing), <b>OPT-2</b> (JPEG/blur/jitter robustness augmentation), and <b>OPT-3</b> (validation-only threshold calibration)&mdash;achieve <b>93.75% peak clean accuracy (0.9810 ROC-AUC)</b> under OPT-1 and <b>93.37% accuracy / 0.9331 F1 (0.9796 ROC-AUC)</b> in the deployed OPT-2 model, while a strict banking threshold (<span class="mono">t = 0.75</span>) elevates precision to <b>97.14%</b> at only <b>2.59% false positive rate</b>. Controlled ablations candidly expose real-world limits under severe blur+JPEG degradation (55.76% Acc) and unseen-generator hold-out (56.76% Acc on withheld Stable Diffusion and StyleGAN3). Finally, we deploy the calibrated ResNet-50 model with automated OpenCV face detection, strict input validation, <b>Grad-CAM</b> heatmaps, and <b>2D FFT</b> frequency plots as a working application verified via <b>8/8 automated UAT tests</b> (203&ndash;347 ms end-to-end on standard CPU) and hosted live on Hugging Face Spaces.</p>
  <p style="margin-bottom:0;font-size:8.9pt;"><b>Keywords:</b> Computer Vision, Synthetic Face Detection, e-KYC Cybersecurity, ResNet-50, Vision Transformer, Frequency Forensics (2D FFT), Grad-CAM Explainability, Threshold Calibration.<br>
  <b>Live Vision Application:</b> <span class="url">{LIVE_URL}</span> &nbsp;|&nbsp; <b>Reproducible Repository:</b> <span class="url">{REPO_URL}</span></p>
</div>

<div class="kpi-grid">
  <div class="kpi-card"><div class="kpi-val">93.75%</div><div class="kpi-lbl">Peak Clean Test Acc<br>(0.9810 ROC-AUC, OPT-1)</div></div>
  <div class="kpi-card blue"><div class="kpi-val">97.14%</div><div class="kpi-lbl">Strict e-KYC Precision<br>(2.59% FPR @ t=0.75)</div></div>
  <div class="kpi-card navy"><div class="kpi-val">70.4 ms</div><div class="kpi-lbl">CPU Model Latency<br>(203–347 ms End-to-End)</div></div>
  <div class="kpi-card"><div class="kpi-val">8 / 8 PASS</div><div class="kpi-lbl">Automated App UAT<br>(Live on HF Spaces)</div></div>
</div>

<!-- ====================================================================== -->
<!-- SECTION 2: INDUSTRY BACKGROUND & PROBLEM STATEMENT                     -->
<!-- ====================================================================== -->
<h1 class="sec-h"><span class="sec-num">2.</span> Industry Background and Computer Vision Problem Statement</h1>

<h2 class="sub-h">2.1 Industry Context: Synthetic Identity Fraud in Digital Onboarding (e-KYC)</h2>
<p>Financial institutions, mobile banking providers, fintech lenders, and telecommunications operators rely on <b>electronic Know Your Customer (e-KYC)</b> pipelines to verify remote applicants from uploaded selfie portraits and identity documents. Advances in generative vision models&mdash;spanning StyleGAN architectures, Latent Diffusion Models (LDMs), autoregressive Vision Transformers, and neural inpainting&mdash;now enable adversaries to synthesize photorealistic, non-existent human faces at negligible cost. Synthetic identities constructed with AI-generated portraits facilitate fraudulent bank account openings, money-mule networks, synthetic loan defaults, payment chargebacks, and account-takeover impersonation.</p>

<h2 class="sub-h">2.2 Why Conventional Defenses and Manual Review Fail</h2>
<ul>
  <li><b>Human Perceptual Ceiling:</b> Empirical studies confirm that untrained human reviewers distinguish modern StyleGAN and Diffusion portraits from real camera photographs near random chance (~50% accuracy), making manual visual inspection neither scalable nor reliable.</li>
  <li><b>Loss of File Metadata:</b> Web browsers, mobile apps, and messaging relays strip EXIF camera headers and re-encode portraits into JPEG streams during upload, invalidating naive metadata forensics.</li>
  <li><b>Multi-Generator Diversity:</b> Fraudsters do not rely on a single generator. A detector trained exclusively on one GAN family fails sharply when confronted with Diffusion or partial-inpainting attacks.</li>
  <li><b>Opaque Risk Scoring:</b> Compliance officers and fraud analysts cannot act confidently on an unexplained binary flag; operational banking workflows require calibrated risk tiers and human-interpretable visual evidence.</li>
</ul>

<h2 class="sub-h">2.3 Formal Problem Formulation, Stakeholders and Measurable KPIs</h2>
<p>We formulate the e-KYC face authenticity task as a calibrated binary Computer Vision classification and visual-explanation problem: given an arbitrary uploaded portrait <i>I</i>, the system validates file integrity, localizes and crops the primary human face <i>I<sub>face</sub> &isin; &Ropf;<sup>224&times;224&times;3</sup></i>, predicts calibrated fraud probability <i>p = P(y = 1 | I<sub>face</sub>)</i> (where <i>y = 0</i> denotes an authentic human face and <i>y = 1</i> denotes an AI-generated synthetic face), maps <i>p</i> to a three-tier banking risk decision (<b>Approve / Manual Review / Flag &amp; Reject</b>), and emits both spatial (<b>Grad-CAM</b>) and spectral (<b>2D FFT</b>) diagnostic artifacts.</p>

<div class="tbl-cap">Table 1: Intended Industry Stakeholders and Verified System KPI Targets</div>
<table class="data-tbl">
  <thead><tr><th style="width:24%;">Stakeholder / KPI</th><th style="width:38%;">Operational Requirement &amp; Target</th><th style="width:38%;">Verified Project Outcome (GROUP 08)</th></tr></thead>
  <tbody>
    <tr><td><b>e-KYC Fraud Analysts</b></td><td>Fast triage with visual proof instead of opaque black-box scores</td><td>Grad-CAM + 2D FFT visual evidence + 3-tier risk routing in live app</td></tr>
    <tr><td><b>Banks &amp; Fintech Teams</b></td><td>Test F1 &ge; 0.92, ROC-AUC &ge; 0.96, strict low-FPR operating point</td><td><b>0.9331 F1</b>, <b>0.9796 AUC</b>; strict <span class="mono">t=0.75</span> achieves <b>97.14% Precision</b> (2.59% FPR)</td></tr>
    <tr><td><b>Cybersecurity Engineers</b></td><td>CPU-deployable (&lt; 500 ms end-to-end) with strict invalid-input defense</td><td><b>70.38 ms</b> model / <b>203&ndash;347 ms</b> E2E on CPU; <b>8/8 pytest UAT PASS</b></td></tr>
    <tr><td><b>Compliance Auditors</b></td><td>Documented MIT dataset rights, zero retention, honest limitation audit</td><td>MIT-licensed DS0001; zero image storage; explicit ablation &amp; error taxonomy</td></tr>
  </tbody>
</table>

<!-- ====================================================================== -->
<!-- SECTION 3: RELATED WORK                                                -->
<!-- ====================================================================== -->
<h1 class="sec-h"><span class="sec-num">3.</span> Related Work</h1>
<p>Synthetic image forensics has evolved rapidly alongside generative modeling. Early breakthroughs in StyleGAN3 [9] eliminated spatial aliasing to remove conventional GAN grid artifacts, while Latent Diffusion Models such as Stable Diffusion [10] introduced iterative denoising trajectories with fundamentally distinct texture statistics. Against this evolving landscape, four major lines of Computer Vision research inform our architecture:</p>
<ol>
  <li><b>CNN Spatial Forensics &amp; Transfer Learning:</b> Wang et al. [6] demonstrated that a standard ImageNet-pretrained ResNet-50 [2] trained with careful JPEG and Gaussian blur data augmentation generalizes remarkably well across diverse CNN generators. Subsequent efficiency studies explored compound-scaled lightweight CNNs (EfficientNet-B0 [3]) and Vision Transformers (ViT-B/16 [4]) to weigh local pixel-level inductive biases against global patch-based self-attention.</li>
  <li><b>Frequency-Domain Artifact Analysis:</b> Durall et al. [7] and Frank et al. [8] showed that transposed convolutions and upsampling layers induce measurable high-frequency azimuthal roll-off anomalies in 2D Discrete Fourier Transform (DFT/FFT) power spectra. Our Visual EDA directly validates this phenomenon on DS0001 while revealing an essential modern twist: StyleGAN2 suppresses high-frequency energy whereas Stable Diffusion elevates it.</li>
  <li><b>Large-Scale Multi-Generator Benchmarks:</b> Rahman et al. [1] introduced <i>ArtiFact</i> (IEEE ICIP 2023), a multi-domain benchmark covering 25+ GAN, Diffusion, Transformer, and inpainting generators, exposing severe cross-generator degradation when detectors are evaluated outside their training generator distribution.</li>
  <li><b>Visual Explainability for High-Stakes AI:</b> Selvaraju et al. [5] introduced Grad-CAM, enabling class-discriminative localization directly from the final convolutional feature map without architectural modification&mdash;critical for human-in-the-loop e-KYC compliance review.</li>
</ol>
<p><b>Identified Gap Addressed by Our Work:</b> Academic papers typically optimize clean test accuracy on cropped benchmark tensors without addressing production e-KYC realities: uncropped user uploads, strict invalid/non-face rejection, validation-calibrated banking FPR thresholds, CPU deployment latency, and paired spatial+spectral analyst explainability. Our system bridges this gap end-to-end on DS0001.</p>

<!-- ====================================================================== -->
<!-- SECTION 4: PROPOSED VISION SOLUTION & SYSTEM ARCHITECTURE              -->
<!-- ====================================================================== -->
<h1 class="sec-h"><span class="sec-num">4.</span> Proposed Vision Solution and System Architecture</h1>
<p>Figure 1 illustrates our five-stage production Computer Vision architecture designed to eliminate training-to-deployment domain shift while delivering millisecond-scale CPU throughput and auditable visual explanations.</p>

{build_architecture_svg()}
<div style="font-size:8.4pt;color:#334155;margin:-4pt 0 9pt 0;"><b>Figure 1:</b> End-to-End 5-Stage e-KYC Synthetic Face Verification Architecture integrating strict file validation, automated OpenCV face cropping, fine-tuned ResNet-50 inference, validation-calibrated 3-tier risk routing, and dual Grad-CAM + 2D FFT analyst explainability.</div>

<ul>
  <li><b>Stage 1 &mdash; Strict Input Validator (<span class="mono">07_app/validator.py</span>):</b> Blocks non-image extensions (<span class="mono">.txt</span>, <span class="mono">.pdf</span>), 0-byte files, oversized uploads (&gt; 15 MB), corrupted byte streams, and low-resolution images (&lt; 64&times;64 px) before tensor allocation.</li>
  <li><b>Stage 2 &mdash; Domain-Aligning Face Detector (<span class="mono">07_app/face_detector.py</span>):</b> Because DS0001 consists of tightly cropped faces, real-world selfies or ID portraits undergo OpenCV Haar Cascade detection selecting the largest frontal face with a <b>+25% contextual margin crop</b> (capturing hairline and jaw boundaries). Non-face scenes trigger a clean warning rather than a forced guess.</li>
  <li><b>Stage 3 &mdash; Fine-Tuned ResNet-50 Backbone (<span class="mono">07_app/inference.py</span>):</b> Resizes the aligned face deterministically to <span class="mono">224&times;224</span> RGB using bicubic interpolation, applies ImageNet standardization, and executes our OPT-2 fine-tuned ResNet-50 (<span class="mono">23.51M</span> parameters, <span class="mono">89.69 MB</span>) exported in PyTorch format.</li>
  <li><b>Stage 4 &mdash; Calibrated e-KYC Risk Router (<span class="mono">07_app/model_config.json</span>):</b> Supports both <b>Balanced Mode (<span class="mono">t = 0.49</span>)</b> and <b>Strict Banking Low-FPR Mode (<span class="mono">t = 0.75</span>)</b>, mapping probabilities into <b>LOW RISK</b> (<span class="mono">&lt; 0.35</span>, Auto-Approve), <b>MEDIUM RISK</b> (<span class="mono">0.35&ndash;0.75</span>, Manual Analyst Review), and <b>HIGH RISK</b> (<span class="mono">&ge; 0.75</span>, Flag &amp; Reject).</li>
  <li><b>Stage 5 &mdash; Dual Visual Explainability:</b> Computes <b>Grad-CAM</b> over <span class="mono">layer4[-1]</span> activations alongside the centered <b>2D FFT log-magnitude spectrum</b> <span class="mono">log(1 + |FFT(I<sub>gray</sub>)|)</span> in a single inference pass without persisting user photographs to disk.</li>
</ul>

<!-- ====================================================================== -->
<!-- SECTION 5: DATASET, ANNOTATION FORMAT & DATA SPLITS                    -->
<!-- ====================================================================== -->
<h1 class="sec-h"><span class="sec-num">5.</span> Image/Video Dataset, Annotation Format and Data Splits</h1>

<h2 class="sub-h">5.1 Dataset Provenance, Rights, Privacy and Safety</h2>
<p>We train, validate, and evaluate exclusively on <b>DS0001 &mdash; ArtiFact Face Subset</b> (<span class="url">{KAGGLE_URL}</span>), a curated 50,000-image facial subset derived from Rahman et al. (IEEE ICIP 2023) [1].</p>
<ul>
  <li><b>Usage Rights &amp; Licensing:</b> Distributed under the permissive <b>MIT License</b> (archived verbatim in <span class="mono">02_data/DS0001_LICENSE.txt</span>), granting full rights for academic research, model training, evaluation, and open-source educational applications with copyright notice retention.</li>
  <li><b>Integrity Audit:</b> Our automated audit (<span class="mono">04_notebooks/01_ds0001_audit_and_index.ipynb</span>) verified all <b>50,000 RGB JPEG images</b> at uniform <span class="mono">200&times;200</span> resolution with <b>0 corrupt files, 0 empty files, 0 unsupported extensions, and 0 duplicate MD5 checksums</b>.</li>
  <li><b>Privacy &amp; Safety Considerations:</b> DS0001 contains exclusively public research imagery (FFHQ/CelebA-HQ real lineage and synthetic faces). Crucially, our model performs strictly <b>binary authenticity screening</b> (Real vs. Synthetic)&mdash;it never performs biometric face identification or stores user templates. Both the Streamlit and Hugging Face Spaces applications process uploads strictly in ephemeral memory with zero disk retention.</li>
</ul>

<h2 class="sub-h">5.2 Annotation Format and 13-Generator Distribution</h2>
<p>Every image is indexed in <span class="mono">02_data/ds0001_index.csv</span> with nine canonical metadata fields including a 32-character MD5 digest used for leakage verification:</p>
<div class="code-box">image_id,rel_path,label,label_name,generator,width,height,file_ext,md5_hash
DS0001_000001,real/00001.jpg,0,real,none,200,200,.jpg,4f8a...c91e
DS0001_025001,fake/00001.jpg,1,fake,stable_diffusion,200,200,.jpg,9b12...0e4a
DS0001_026924,fake/01924.jpg,1,fake,stylegan2,200,200,.jpg,7c44...a21f</div>

{fig_block(2, "eda/ds0001_annotation_examples.png", "Verified DS0001 annotation preview showing canonical image IDs, ground-truth binary labels, uniform 200×200 RGB dimensions, and source generator tags across authentic real faces and diverse synthetic generators.", max_h="2.85in")}

<h2 class="sub-h">5.3 Leak-Free Stratified Splits &amp; Unseen-Generator Ablation Split</h2>
<p>Using <span class="mono">03_preprocessing/create_splits.py</span> (<span class="mono">SEED = 42</span>), we generated two immutable CSV split manifests verified with programmatic assertions guaranteeing <span class="mono">train &cap; val = &empty;</span>, <span class="mono">train &cap; test = &empty;</span>, and <span class="mono">val &cap; test = &empty;</span> across <span class="mono">image_id</span>, <span class="mono">rel_path</span>, and <span class="mono">md5_hash</span>:</p>
<ul>
  <li><b>Canonical Split (<span class="mono">ds0001_split_v1.csv</span>):</b> Jointly stratified by <span class="mono">(label, generator)</span> into <b>35,000 Train (70%)</b>, <b>7,500 Validation (15%)</b>, and <b>7,500 Test (15%)</b>&mdash;maintaining exact 50.00% / 50.00% class balance and 1,346&ndash;1,347 train / 288&ndash;289 val / 288&ndash;289 test samples for every one of the 13 synthetic generators.</li>
  <li><b>Unseen-Generator Split (<span class="mono">ds0001_unseen_gen_split.csv</span>):</b> Completely withholds <b><span class="mono">stable_diffusion</span></b> (Latent Diffusion) and <b><span class="mono">stylegan3</span></b> (alias-free GAN) from training/validation (35,961 Train / 6,347 Val across 11 seen generators) and evaluates zero-shot generalization on a balanced <b>7,692-image Unseen Test set</b> (3,846 Real + 3,846 unseen fakes).</li>
</ul>

<div class="tbl-cap">Table 2: DS0001 Split Manifest Summary and Zero-Leakage Verification (<span class="mono">SEED = 42</span>)</div>
<table class="data-tbl">
  <thead><tr><th>Split Manifest</th><th>Partition</th><th class="num">Total Images</th><th class="num">Real (0)</th><th class="num">Fake (1)</th><th class="num">Fake Share</th><th class="num">Fake Generators</th><th class="c">MD5 Overlap</th></tr></thead>
  <tbody>
    <tr><td rowspan="4"><b>Canonical Stratified</b><br><span class="mono">ds0001_split_v1.csv</span></td><td>Train (70%)</td><td class="num">35,000</td><td class="num">17,500</td><td class="num">17,500</td><td class="num">50.00%</td><td class="num">13 (uniform)</td><td class="c">0 (PASS)</td></tr>
    <tr><td>Validation (15%)</td><td class="num">7,500</td><td class="num">3,750</td><td class="num">3,750</td><td class="num">50.00%</td><td class="num">13 (uniform)</td><td class="c">0 (PASS)</td></tr>
    <tr><td>Test (15%)</td><td class="num">7,500</td><td class="num">3,750</td><td class="num">3,750</td><td class="num">50.00%</td><td class="num">13 (uniform)</td><td class="c">0 (PASS)</td></tr>
    <tr class="hl"><td><b>Total Canonical</b></td><td class="num"><b>50,000</b></td><td class="num"><b>25,000</b></td><td class="num"><b>25,000</b></td><td class="num"><b>50.00%</b></td><td class="num"><b>13</b></td><td class="c"><b>0 (PASS)</b></td></tr>
    <tr><td rowspan="3"><b>Unseen-Generator Hold-Out</b><br><span class="mono">ds0001_unseen_gen_split.csv</span></td><td>Train (Seen 11)</td><td class="num">35,961</td><td class="num">17,980</td><td class="num">17,981</td><td class="num">50.00%</td><td class="num">11 seen</td><td class="c">0 (PASS)</td></tr>
    <tr><td>Validation (Seen 11)</td><td class="num">6,347</td><td class="num">3,174</td><td class="num">3,173</td><td class="num">50.00%</td><td class="num">11 seen</td><td class="c">0 (PASS)</td></tr>
    <tr class="warn-row"><td><b>Test (Unseen 2: SD + SG3)</b></td><td class="num"><b>7,692</b></td><td class="num"><b>3,846</b></td><td class="num"><b>3,846</b></td><td class="num"><b>50.00%</b></td><td class="num"><b>2 held-out</b></td><td class="c"><b>0 (PASS)</b></td></tr>
  </tbody>
</table>

<!-- ====================================================================== -->
<!-- SECTION 6: VISUAL DATASET EXPLORATION & SAMPLE IMAGES                  -->
<!-- ====================================================================== -->
<h1 class="sec-h"><span class="sec-num">6.</span> Visual Dataset Exploration and Sample Images</h1>
<p>Before training any classifier, we conducted quantitative and visual exploratory data analysis (<span class="mono">04_notebooks/02_visual_eda.ipynb</span>) on a stratified sample of <b>n = 4,000 images</b> (2,000 Real + 2,000 Fake balanced across all 13 generators) alongside full-dataset distribution plots.</p>

{fig_block(3, "eda/fig01_class_generator_distribution.png", "Canonical 70/15/15 leak-free split balance (Panel A) and uniform distribution of 25,000 synthetic images across all 13 generative models (Panel B: 1,923 per generator; stylegan2 = 1,924).", max_h="2.55in")}

{fig_block(4, "eda/fig02_sample_grid_real_vs_fake.png", "4×4 visual sample gallery contrasting authentic human faces (top row) against 12 distinct synthetic generators (rows 2–4), highlighting visual photorealism and consistent tightly cropped facial framing.", max_h="3.40in")}

<div class="tbl-cap">Table 3: Quantitative Pixel, Sharpness and Spectral Forensics EDA Summary (Stratified Sample n = 4,000)</div>
<table class="data-tbl">
  <thead><tr><th>Visual / Spectral Metric</th><th class="num">Authentic Real (n=2,000)</th><th class="num">AI-Generated (n=2,000)</th><th>Analytical Interpretation</th></tr></thead>
  <tbody>
    <tr><td><b>Mean Luminance (Brightness)</b></td><td class="num">0.4583 &plusmn; 0.1092</td><td class="num">0.4487 &plusmn; 0.1102</td><td>Nearly identical distributions; global brightness cannot separate classes</td></tr>
    <tr><td><b>Mean Contrast (Luminance Std)</b></td><td class="num">0.2250 &plusmn; 0.0479</td><td class="num">0.2120 &plusmn; 0.0494</td><td>Heavy overlap across low-key, studio, and outdoor lighting</td></tr>
    <tr class="hl"><td><b>Median Sharpness (Laplacian Var)</b></td><td class="num"><b>0.008465</b></td><td class="num"><b>0.004592</b></td><td><b>1.84&times; texture sharpness gap</b>: real faces retain finer micro-texture</td></tr>
    <tr><td><b>Mean RGB Intensities [R, G, B]</b></td><td class="num">[0.546, 0.430, 0.373]</td><td class="num">[0.526, 0.424, 0.375]</td><td>Minimal global channel shift; color alone is insufficient</td></tr>
    <tr class="hl"><td><b>2D FFT High-Freq Tail (r = 70&ndash;99)</b></td><td class="num"><b>1.4877</b></td><td class="num"><b>1.2660</b> (All)<br>1.3910 (SG2) / <b>1.7784 (SD)</b></td><td><b>Divergent spectral signatures</b>: GANs roll off steeper while Stable Diffusion elevates high-frequency energy (+19%)</td></tr>
  </tbody>
</table>

{fig_block(5, "eda/fig03_environmental_variations.png", "Data-driven environmental variation examples across DS0001 spanning low-light, high-key, soft-focus blur, ultra-sharp micro-texture, contrast extremes, and warm/cool color casts.", max_h="2.55in")}

{fig_block(6, "eda/fig04_pixel_brightness_blur_stats.png", "Normalized luminance, contrast, log10 Laplacian sharpness variance, and RGB intensity distributions (n = 4,000), quantifying the 1.84× higher median sharpness of real camera faces.", max_h="2.70in")}

{fig_block(7, "eda/fig05_average_fft_spectrum.png", "Mean 2D FFT log-magnitude spectra (Real, StyleGAN2, Stable Diffusion) and 1D azimuthal radial power profiles revealing divergent high-frequency spectral behavior between GAN and Diffusion generators.", max_h="2.25in")}

<!-- ====================================================================== -->
<!-- SECTION 7: PREPROCESSING & AUGMENTATION                                -->
<!-- ====================================================================== -->
<h1 class="sec-h"><span class="sec-num">7.</span> Image/Video Preprocessing and Augmentation</h1>
<p>All preprocessing and augmentation pipelines are implemented modularly in <span class="mono">03_preprocessing/transforms.py</span> and <span class="mono">03_preprocessing/dataset.py</span> with strict separation between stochastic training pipelines and deterministic evaluation pipelines:</p>
<ul>
  <li><b>Deterministic Evaluation Pipeline (<span class="mono">get_eval_transforms</span>):</b> Applies exact <span class="mono">224&times;224</span> bicubic resizing, RGB tensor conversion (<span class="mono">[0, 1]</span>), and ImageNet standardization (<span class="mono">mean = [0.485, 0.456, 0.406]</span>, <span class="mono">std = [0.229, 0.224, 0.225]</span>). Zero randomness is permitted on validation or test partitions.</li>
  <li><b>Basic Training Augmentation (<span class="mono">get_train_transforms_basic</span>):</b> Used for controlled baseline benchmarking (<span class="mono">M2a/b</span>, <span class="mono">M3</span>, <span class="mono">M4</span>, <span class="mono">OPT-1</span>): deterministic resize + <span class="mono">RandomHorizontalFlip(p=0.5)</span> + ImageNet normalization.</li>
  <li><b>Robustness-Aware Training Augmentation (<span class="mono">get_train_transforms_robust</span>):</b> Used in <span class="mono">OPT-2</span> and <span class="mono">ABL-1B</span> to simulate real-world web/mobile e-KYC degradation: <span class="mono">RandomHorizontalFlip(p=0.5)</span>, stochastic in-memory PIL <b>JPEG recompression</b> (<span class="mono">q &isin; [40, 95]</span>, <span class="mono">p=0.5</span>), <b>Gaussian Blur</b> (<span class="mono">r &isin; [0.3, 1.2]</span>, <span class="mono">p=0.35</span>), and gentle <b>ColorJitter</b> (brightness/contrast/saturation <span class="mono">0.12</span>, hue <span class="mono">0.03</span>, <span class="mono">p=0.4</span>).</li>
  <li><b>Automated Verification:</b> <span class="mono">pytest -v 03_preprocessing/test_transforms.py</span> passes <b>7/7 unit tests</b>, mathematically verifying exact tensor shapes (<span class="mono">[3, 224, 224]</span>), zero NaN/Inf values, identical byte-for-byte determinism on repeated eval calls, and active stochastic diversity during training.</li>
</ul>

{fig_block(8, "eda/fig06_augmentation_preview.png", "Visual verification of deterministic 224×224 resizing versus strictly training-only robustness augmentations (horizontal flip, JPEG q≈45 recompression, Gaussian blur, and combined robust augmentation) on authentic Real and Stable Diffusion faces.", max_h="2.55in")}

<!-- ====================================================================== -->
<!-- SECTION 8: VISION MODELS, BASELINES & EXPERIMENTAL SETUP               -->
<!-- ====================================================================== -->
<h1 class="sec-h"><span class="sec-num">8.</span> Vision Models, Baselines and Experimental Setup</h1>

<h2 class="sub-h">8.1 Multi-Family Model Selection (4 Models Across 3 Distinct Families)</h2>
<p>To avoid single-family bias and systematically test local convolutional texture cues, global transformer attention, and handcrafted frequency features, we implemented and trained four models across three distinct Computer Vision families:</p>
<ol>
  <li><b>Family 1 &mdash; Traditional Handcrafted CV (<span class="mono">M1</span>: RBF-SVM &amp; Random Forest):</b> Implemented in <span class="mono">05_models/traditional_features.py</span> without pre-trained weights. Extracts <b>46 forensic features per image</b>: 16 azimuthal 2D FFT radial power bins, 10 uniform Local Binary Pattern (LBP) micro-texture histogram bins, 15 RGB/YCbCr/HSV mean &amp; standard deviation color statistics, 3 cross-channel correlations, and 2 Laplacian sharpness metrics (variance and mean absolute gradient). Features are standardized (<span class="mono">StandardScaler</span>) and evaluated with RBF-SVM (<span class="mono">C=10</span>) and Random Forest (<span class="mono">n=300</span>) on a 15,001-image stratified train subset and the full 7,500-image test set. RBF-SVM outperformed Random Forest on validation F1 (0.7324 vs. 0.7110) and was selected as M1.</li>
  <li><b>Family 2A &mdash; Classic Residual CNN (<span class="mono">M2a</span> Frozen Probe vs. <span class="mono">M2b</span> Fine-Tuned ResNet-50 [2]):</b> ImageNet-1K pretrained ResNet-50 (<span class="mono">23.51M</span> params, <span class="mono">89.69 MB</span>). To quantify transfer-learning benefit explicitly, <span class="mono">M2a</span> freezes all convolutional layers and trains only the 2-class linear head (<span class="mono">4,098</span> trainable parameters), whereas <span class="mono">M2b</span> unfreezes and fine-tunes all 50 layers end-to-end.</li>
  <li><b>Family 2B &mdash; Lightweight Industry CNN (<span class="mono">M3</span>: EfficientNet-B0 [3]):</b> Compound-scaled mobile CNN (<span class="mono">4.01M</span> params, <span class="mono">15.30 MB</span>&mdash;5.9&times; smaller than ResNet-50) fine-tuned end-to-end to test edge-deployment accuracy-efficiency trade-offs.</li>
  <li><b>Family 3 &mdash; Vision Transformer (<span class="mono">M4</span>: ViT-B/16 [4]):</b> Patch-based Transformer (<span class="mono">16&times;16</span> patch tokens, 12 multi-head self-attention layers, <span class="mono">85.80M</span> params, <span class="mono">327.30 MB</span>) fine-tuned to test whether global self-attention surpasses convolutional local artifact sensitivity.</li>
</ol>

<h2 class="sub-h">8.2 Experimental Setup &amp; Reproducibility Protocol</h2>
<p>All deep learning experiments ran on Kaggle NVIDIA Tesla T4 GPUs (16 GB VRAM) using PyTorch Automatic Mixed Precision (<span class="mono">torch.cuda.amp</span>), deterministic seeding (<span class="mono">SEED = 42</span>), Cross-Entropy loss, and identical canonical splits (<span class="mono">ds0001_split_v1.csv</span>). Best checkpoints were saved exclusively by <b>Validation F1-Score</b>; the 7,500-image Test set remained untouched until final evaluation.</p>

<div class="tbl-cap">Table 4: Training Configurations Across All Baseline and Optimized Experiments</div>
<table class="data-tbl compact">
  <thead><tr><th>Exp ID</th><th>Architecture</th><th>Pretrained</th><th>Augmentation</th><th>Optimizer &amp; Schedule</th><th class="num">LR</th><th class="num">Epochs</th><th class="num">Batch</th></tr></thead>
  <tbody>
    <tr><td><b>M1</b></td><td>RBF-SVM (46 FFT+LBP+Color)</td><td>No</td><td>None</td><td>scikit-learn RBF (<span class="mono">C=10</span>)</td><td class="num">&mdash;</td><td class="num">&mdash;</td><td class="num">15k train</td></tr>
    <tr><td><b>M2a</b></td><td>ResNet-50 (Frozen Probe)</td><td>ImageNet-1K</td><td>Basic (Flip)</td><td>Adam (head only)</td><td class="num">1e-3</td><td class="num">3</td><td class="num">64</td></tr>
    <tr class="hl"><td><b>M2b</b></td><td>ResNet-50 (Fine-Tuned)</td><td>ImageNet-1K</td><td>Basic (Flip)</td><td>Adam (constant LR)</td><td class="num">1e-4</td><td class="num">5</td><td class="num">64</td></tr>
    <tr><td><b>M3</b></td><td>EfficientNet-B0</td><td>ImageNet-1K</td><td>Basic (Flip)</td><td>Adam (constant LR)</td><td class="num">1e-4</td><td class="num">5</td><td class="num">64</td></tr>
    <tr><td><b>M4</b></td><td>ViT-B/16</td><td>ImageNet-1K</td><td>Basic (Flip)</td><td>Adam (constant LR)</td><td class="num">3e-5</td><td class="num">5</td><td class="num">32</td></tr>
    <tr><td><b>OPT-1</b></td><td>ResNet-50 (Optimized LR)</td><td>ImageNet-1K</td><td>Basic (Flip)</td><td>AdamW + Warmup + CosineLR + LS 0.05</td><td class="num">2e-4</td><td class="num">7</td><td class="num">64</td></tr>
    <tr class="hl"><td><b>OPT-2</b></td><td>ResNet-50 (Robust Final)</td><td>ImageNet-1K</td><td>Robust (JPEG+Blur+Jitter)</td><td>AdamW + Warmup + CosineLR + LS 0.05</td><td class="num">2e-4</td><td class="num">7</td><td class="num">64</td></tr>
    <tr><td><b>ABL-1B</b></td><td>ResNet-50 (Unseen-Gen)</td><td>ImageNet-1K</td><td>Robust (JPEG+Blur+Jitter)</td><td>AdamW + Warmup + CosineLR + LS 0.05</td><td class="num">2e-4</td><td class="num">5</td><td class="num">64</td></tr>
  </tbody>
</table>

{fig_block(9, "models/fig07_m1_feature_importance.png", "Top 15 handcrafted forensic features ranked by Random Forest Gini importance for Family 1 (M1). Six high-frequency 2D FFT radial bins (bins 10–15) occupy the top 6 positions, confirming spectral synthesis artifacts alongside YCbCr chrominance and Laplacian sharpness.", max_h="2.50in")}

<div class="tbl-cap">Table 5: Part 3 Baseline 4-Model Comparison Across 3 Distinct Families (Canonical Test Set n = 7,500)</div>
<table class="data-tbl compact">
  <thead><tr><th>ID</th><th>Model</th><th>Family</th><th class="num">Params</th><th class="num">Size</th><th class="num">Val F1</th><th class="num">Test Acc</th><th class="num">Prec.</th><th class="num">Recall</th><th class="num">Test F1</th><th class="num">ROC-AUC</th></tr></thead>
  <tbody>{t1_rows}</tbody>
</table>

{fig_block(10, "models/fig08_baseline_model_comparison.png", "Baseline comparison across all 4 models / 3 families on canonical Test n = 7,500 (Panel A) and Validation F1 learning trajectories across epochs (Panel B). Full ResNet-50 fine-tuning (M2b) achieves +14.32% F1 gain over frozen probing (M2a) and outperforms both EfficientNet-B0 and ViT-B/16.", max_h="2.50in")}

<!-- ====================================================================== -->
<!-- SECTION 9: OPTIMIZATION, FINE-TUNING & ABLATION RESULTS                -->
<!-- ====================================================================== -->
<h1 class="sec-h"><span class="sec-num">9.</span> Optimization, Fine-Tuning and Ablation Results</h1>
<p>Starting from our winning baseline <span class="mono">M2b</span> (ResNet-50 fine-tuned with constant Adam LR, Test Acc 91.31%, F1 0.9134, ROC-AUC 0.9726), we executed three systematic optimizations and two controlled ablations (<span class="mono">04_notebooks/07_optimizations_and_ablation.ipynb</span>):</p>
<ul>
  <li><b>OPT-1 (Optimizer, Cosine Schedule &amp; Regularization):</b> Replacing constant-LR Adam (<span class="mono">1e-4</span>, 5 epochs) with decoupled <b>AdamW</b> (<span class="mono">lr=2e-4</span>, <span class="mono">weight_decay=1e-2</span>), 1-epoch linear warmup + <b>CosineAnnealingLR</b>, and <b>Label Smoothing (<span class="mono">0.05</span>)</b> over 7 epochs lifts Clean Test Accuracy from <b>91.31% &rarr; 93.75% (+2.44%)</b>, F1 from <b>0.9134 &rarr; 0.9373 (+0.0239)</b>, and ROC-AUC from <b>0.9726 &rarr; 0.9810</b>.</li>
  <li><b>OPT-2 (Degradation-Robust Augmentation &amp; Diagnostic Finding):</b> Training with stochastic JPEG (<span class="mono">q=40&ndash;95</span>), Gaussian blur (<span class="mono">r=0.3&ndash;1.2</span>), and ColorJitter preserves strong clean accuracy (<b>93.40% Acc</b>, <b>0.9796 AUC</b>). However, evaluating both models on an aggressive <b>simultaneous JPEG q=60 + Gaussian Blur r=0.8</b> stress test exposes an important physical phenomenon: accuracy drops to <b>56.33%</b> (OPT-1) and <b>55.76%</b> (OPT-2) with <b>98.83% fake recall</b> and high real false positives (<span class="mono">FP = 3,274 / 3,750</span>). Strong simultaneous blurring destroys natural camera skin pores on authentic faces, shifting them into the smoother synthetic texture distribution discovered in Section 6 (1.84&times; sharpness gap). This proves that production e-KYC pipelines must pair augmentation with an upstream <b>capture sharpness quality gate</b>.</li>
  <li><b>OPT-3 (Validation-Calibrated e-KYC Operating Thresholds):</b> Sweeping thresholds strictly on the 7,500-image Validation set (zero test leakage) yielded two operational points: <b>Balanced Best-F1 (<span class="mono">t = 0.49</span>)</b> delivering <b>93.37% Acc / 0.9331 F1 / 94.16% Precision / 92.48% Recall</b>, and <b>Strict Banking Low-FPR (<span class="mono">t = 0.75</span>)</b> elevating Precision to <b>97.14%</b> while slashing false rejections of real customers by more than half (<b>FPR = 2.59%</b>, only <span class="mono">97 / 3,750</span> real faces flagged).</li>
  <li><b>ABL-1B (Unseen-Generator Hold-Out Ablation):</b> Training strictly on 11 seen generators achieves <b>94.33% Val Acc (0.9857 AUC)</b>, but zero-shot testing on completely unseen <b><span class="mono">stable_diffusion</span></b> and <b><span class="mono">stylegan3</span></b> drops accuracy to <b>56.76% (F1 0.2989, AUC 0.6168)</b>&mdash;with unseen Stable Diffusion recall at <b>8.68%</b> and unseen StyleGAN3 recall at <b>28.19%</b>. This quantitatively confirms why single-snapshot detectors require continual retraining as new generators emerge.</li>
</ul>

<div class="tbl-cap">Table 6: Before vs. After Quantitative Optimization Results (OPT-1, OPT-2, OPT-3 on Test n = 7,500)</div>
<table class="data-tbl compact">
  <thead><tr><th>Optimization Strategy</th><th>Before / After Stage</th><th>Evaluation Condition</th><th class="num">Acc</th><th class="num">Prec.</th><th class="num">Recall</th><th class="num">F1-Score</th><th class="num">ROC-AUC</th></tr></thead>
  <tbody>{t2_rows}</tbody>
</table>

<div class="tbl-cap">Table 7: Controlled Ablation Study (ABL-1A Degradation Stress Test &amp; ABL-1B Unseen-Generator Hold-Out)</div>
<table class="data-tbl compact">
  <thead><tr><th>Ablation Study</th><th>Configuration</th><th>Evaluation Split</th><th class="num">Accuracy</th><th class="num">F1-Score</th><th class="num">ROC-AUC</th></tr></thead>
  <tbody>{t3_rows}</tbody>
</table>

{fig_block(11, "models/fig09_robustness_before_after.png", "Clean versus heavy degraded (simultaneous JPEG q=60 + Gaussian blur r=0.8) F1 and ROC-AUC before (OPT-1) and after (OPT-2) robustness augmentation.", max_h="2.45in")}

{fig_block(12, "models/fig10_threshold_pr_roc_curve.png", "Test ROC curve annotated with Default (t=0.50), Balanced Best-F1 (t=0.49), and Strict Banking Low-FPR (t=0.75) operating points (Panel A), alongside the leak-free Validation threshold calibration sweep (Panel B).", max_h="2.45in")}

<!-- ====================================================================== -->
<!-- SECTION 10: TASK-SPECIFIC EVALUATION & MODEL COMPARISON                -->
<!-- ====================================================================== -->
<h1 class="sec-h"><span class="sec-num">10.</span> Task-Specific Evaluation and Model Comparison</h1>
<p>We evaluate all models jointly on classification fidelity (Accuracy, Precision, Recall, F1, ROC-AUC), e-KYC error profile (False Positive Rate vs. False Negative Rate), per-generator generalization across all 13 synthetic families, model footprint (MB), and inference latency (ms/image) on both GPU and standard CPU:</p>

<div class="formula-box">
  F1 = 2 &middot; (Precision &middot; Recall) / (Precision + Recall) &nbsp;&nbsp;&nbsp;|&nbsp;&nbsp;&nbsp; FPR = FP / (FP + TN) &nbsp;&nbsp;&nbsp;|&nbsp;&nbsp;&nbsp; Specificity = TN / (TN + FP)
</div>

<div class="tbl-cap">Table 8: Master End-to-End Model Comparison — Classification Quality, Footprint &amp; Inference Latency (Test n = 7,500)</div>
<table class="data-tbl compact">
  <thead><tr><th>ID</th><th>Model Configuration</th><th class="num">Params</th><th class="num">Size</th><th class="num">Acc</th><th class="num">Prec.</th><th class="num">Rec.</th><th class="num">F1</th><th class="num">AUC</th><th class="num">GPU ms</th><th class="num">CPU ms</th></tr></thead>
  <tbody>{t4_rows}</tbody>
</table>

<p><b>Final Model Selection Rationale:</b> We select <b>ResNet-50 (OPT-2 Robust + Validation-Calibrated Thresholds)</b> as our production e-KYC model. It surpasses Traditional CV by <b>+20.11% F1</b>, cuts total errors by <b>74.1%</b> (from 1,921 down to 497 on 7,500 test faces; Figure 13), outperforms ViT-B/16 while being <b>3.6&times; smaller</b> (89.69 MB vs. 327.30 MB) and <b>2.9&times; faster on GPU</b> (6.17 ms vs. 18.25 ms), delivers <b>70.38 ms/image on standard CPU</b> (~14.2 FPS, requiring no expensive GPU server), and natively produces crisp spatial Grad-CAM overlays.</p>

{fig_block(13, "eval/fig11_confusion_matrices.png", "Confusion matrix comparison on the canonical 7,500-image Test set contrasting M1 Traditional CV (1,921 total errors) against Final Optimized ResNet-50 at t=0.49 (497 total errors: 215 FP + 282 FN — a 74.1% error reduction).", max_h="2.55in")}

<div class="tbl-cap">Table 9: Per-Generator Detection Rate Across All 13 Synthetic Generators &amp; Authentic Real Specificity (Final ResNet-50, t = 0.49)</div>
<table class="data-tbl compact">
  <thead><tr><th>Generator Tag</th><th>Generative Paradigm</th><th>Class</th><th class="num">Test n</th><th class="num">Correct</th><th class="num">Missed</th><th class="num">Rate (%)</th><th class="num">Mean P(Fake)</th></tr></thead>
  <tbody>{t5_rows}</tbody>
</table>

{fig_block(14, "eval/fig12_per_generator_performance.png", "Per-generator detection rate across all 13 synthetic families and Real face specificity (green bar, 94.3%) relative to overall Test Accuracy (93.37%, dashed red line). Eight generators achieve 97.9%–100.0% detection.", max_h="2.95in")}

<!-- ====================================================================== -->
<!-- SECTION 11: PREDICTION VISUALIZATIONS, EXPLAINABILITY & ERROR ANALYSIS -->
<!-- ====================================================================== -->
<h1 class="sec-h"><span class="sec-num">11.</span> Prediction Visualizations, Explainability and Error Analysis</h1>

<h2 class="sub-h">11.1 Spatial (Grad-CAM) and Frequency-Domain (2D FFT) Explainability</h2>
<p>To prevent black-box failure modes and support e-KYC fraud analysts during manual review, we pair spatial <b>Grad-CAM</b> [5] computed on ResNet-50&rsquo;s final convolutional block (<span class="mono">layer4[-1]</span>) with individual <b>2D FFT log-magnitude spectra</b> (<span class="mono">04_notebooks/08_final_evaluation_and_xai.ipynb</span>). As demonstrated in Figure 15, ResNet-50 concentrates its evidence on genuine biometric-forensic facial regions&mdash;specular eye reflections, cheek/forehead micro-texture, jawline transitions, and hairline blending boundaries&mdash;rather than spurious background borders. Figure 16 complements this spatially by displaying generator-specific spectral cues across authentic, StyleGAN2, Stable Diffusion, and Taming Transformer portraits.</p>

{fig_block(15, "xai/fig13_gradcam_correct_predictions.png", "Grad-CAM (layer4[-1]) spatial explainability overlays on high-confidence correct predictions for authentic Real faces (top two rows, P(Fake) = 0.001–0.003) and synthetic generators (bottom two rows: Stable Diffusion, StyleGAN2, Taming Transformer, StarGAN; P(Fake) = 0.994–0.998).", max_h="3.55in")}

{fig_block(16, "xai/fig15_fft_real_vs_fake_cases.png", "Spatial portraits paired with centered 2D FFT log-magnitude spectra comparing an authentic real face against StyleGAN2 (periodic/roll-off anomalies), Stable Diffusion, and Taming Transformer (elevated high-frequency energy).", max_h="2.45in")}

<h2 class="sub-h">11.2 Quantitative Failure-Case Taxonomy (497 / 7,500 Test Errors)</h2>
<p>Inspecting all <b>497 misclassified test portraits (6.63%)</b> from <span class="mono">06_evaluation/metrics/final_test_predictions.csv</span> reveals highly structured, actionable error mechanisms rather than random noise:</p>
<ul>
  <li><b>False Positives (<span class="mono">215 / 3,750</span> real faces; 5.73% FPR):</b> Highest-confidence false positives (<span class="mono">DS0001_036782</span>, <span class="mono">DS0001_049079</span>, <span class="mono">DS0001_049087</span>, <span class="mono">DS0001_049291</span>; <span class="mono">P(Fake) = 0.980&ndash;0.986</span>) are predominantly soft-focus vintage portraits, painted/engraved historical images, or heavily smoothed portraits whose suppressed skin micro-texture mimics synthetic generation. Switching to Strict Banking mode (<span class="mono">t = 0.75</span>) eliminates <b>54.9% of all false positives</b> (215 &rarr; 97).</li>
  <li><b>False Negatives (<span class="mono">282 / 3,750</span> fake faces; 7.52% FNR):</b> Exactly <b>93.3% of all missed fakes (263 / 282)</b> originate from just five photorealistic or partial-inpainting generators&mdash;while the remaining 8 generators combined account for only <b>19 misses out of 2,308 test images (99.18% recall)</b> (Table 10 and Figure 17).</li>
</ul>

<div class="tbl-cap">Table 10: Root-Cause Taxonomy of All 282 False Negatives on the Canonical Test Set</div>
<table class="data-tbl compact">
  <thead><tr><th>Generator</th><th>Paradigm</th><th class="num">Test n</th><th class="num">Missed (FN)</th><th class="num">Share of All FN</th><th class="num">Detection Rate</th><th>Primary Forensics Root Cause</th></tr></thead>
  <tbody>
    <tr class="warn-row"><td><span class="mono">stylegan3</span></td><td>Alias-free GAN</td><td class="num">288</td><td class="num"><b>74</b></td><td class="num">26.2%</td><td class="num">74.31%</td><td>Alias-free architecture eliminates classic upsampling grid artifacts</td></tr>
    <tr class="warn-row"><td><span class="mono">stylegan2</span></td><td>Style-based GAN</td><td class="num">288</td><td class="num"><b>59</b></td><td class="num">20.9%</td><td class="num">79.51%</td><td>Photorealistic skin pores &amp; lighting closely match FFHQ real portraits</td></tr>
    <tr class="warn-row"><td><span class="mono">mat</span></td><td>Transformer Inpaint</td><td class="num">289</td><td class="num"><b>54</b></td><td class="num">19.1%</td><td class="num">81.31%</td><td>Localized mask inpainting preserves authentic camera noise elsewhere</td></tr>
    <tr class="warn-row"><td><span class="mono">projected_gan</span></td><td>Feature-Projected GAN</td><td class="num">288</td><td class="num"><b>43</b></td><td class="num">15.2%</td><td class="num">85.07%</td><td>Multi-scale discriminator aligns mid-level facial texture statistics</td></tr>
    <tr class="warn-row"><td><span class="mono">lama</span></td><td>Fourier Inpainting</td><td class="num">289</td><td class="num"><b>33</b></td><td class="num">11.7%</td><td class="num">88.58%</td><td>Partial Fourier inpainting retains natural pixel statistics around mask</td></tr>
    <tr class="hl"><td><b>Other 8 Gens</b></td><td>Mixed (SD, CIPS, StarGAN...)</td><td class="num">2,308</td><td class="num"><b>19</b></td><td class="num"><b>6.7%</b></td><td class="num"><b>99.18%</b></td><td>Strong global spectral &amp; semantic synthesis artifacts caught reliably</td></tr>
  </tbody>
</table>

{fig_block(17, "xai/fig14_failure_cases_fp_fn.png", "Hardest failure cases paired with Grad-CAM overlays: top two rows show top-4 False Positives (soft-focus/vintage real portraits); bottom two rows show top-4 False Negatives (photorealistic StyleGAN2/3 and partial-inpainting MAT/LaMa faces).", max_h="3.50in")}

<!-- ====================================================================== -->
<!-- SECTION 12: WORKING APPLICATION & INDUSTRY RELEVANCE                   -->
<!-- ====================================================================== -->
<h1 class="sec-h"><span class="sec-num">12.</span> Working Computer Vision Application and Industry Relevance</h1>

<h2 class="sub-h">12.1 Dual Deployment: Live Hugging Face Spaces App &amp; Local Streamlit Engine</h2>
<p>To demonstrate practical industry readiness, we packaged our calibrated ResNet-50 pipeline into two synchronized, zero-storage user interfaces backed by the exact same core modules (<span class="mono">validator.py</span>, <span class="mono">face_detector.py</span>, <span class="mono">inference.py</span>, <span class="mono">model_config.json</span>):</p>
<ul>
  <li><b>Live Cloud Deployment (Gradio on Hugging Face Spaces ZeroGPU):</b> Publicly accessible at <span class="url">{LIVE_URL}</span> (<span class="mono">07_app/hf_space/</span>, verified <span class="mono">STAGE: RUNNING</span>). Evaluators and bank analysts can upload any portrait, capture via webcam, or test built-in demo faces directly in a browser without installing Python.</li>
  <li><b>Local Production Backup (Streamlit CPU App):</b> Runs offline via <span class="mono">streamlit run 07_app/app.py</span>, supporting uploaded files, webcam capture, built-in Real/Fake demo presets, interactive switching between <b>Balanced (<span class="mono">t=0.49</span>)</b> and <b>Strict Banking (<span class="mono">t=0.75</span>)</b> modes, and real-time latency telemetry.</li>
</ul>

<h2 class="sub-h">12.2 Automated End-to-End UAT Verification &amp; Application Screenshots</h2>
<p>We verified the complete application pipeline against <b>8 automated end-to-end test cases</b> (<span class="mono">pytest -v 07_app/test_app_pipeline.py</span>) covering valid real faces, valid AI faces, non-face landscapes, unsupported extensions, corrupted/empty files, tiny images, and strict-threshold routing. All <b>8/8 tests pass</b> on standard local CPU within <b>203&ndash;347 ms end-to-end</b> (including face detection, cropping, neural inference, Grad-CAM generation, and 2D FFT rendering).</p>

<div class="tbl-cap">Table 11: End-to-End Automated User Acceptance Testing (UAT) Results (<span class="mono">pytest -v 07_app/test_app_pipeline.py</span>)</div>
<table class="data-tbl compact">
  <thead><tr><th style="width:7%;">ID</th><th style="width:27%;">Input Scenario</th><th style="width:21%;">Expected Behavior</th><th style="width:37%;">Observed Result (Local CPU)</th><th class="c" style="width:8%;">Status</th></tr></thead>
  <tbody>
    <tr class="hl"><td><b>T01</b></td><td>Real Face #1 (<span class="mono">real_sample_1.jpg</span>)</td><td>Authentic / LOW RISK</td><td>Authentic Human Face (<span class="mono">P_fake=0.0014</span>, LOW RISK, 237.4 ms)</td><td class="c"><b>PASS</b></td></tr>
    <tr class="hl"><td><b>T02</b></td><td>Real Face #2 (<span class="mono">real_sample_2.jpg</span>)</td><td>Authentic / LOW RISK</td><td>Authentic Human Face (<span class="mono">P_fake=0.0022</span>, LOW RISK, 346.9 ms)</td><td class="c"><b>PASS</b></td></tr>
    <tr class="hl"><td><b>T03</b></td><td>AI Face (<span class="mono">stable_diffusion.jpg</span>)</td><td>AI-Generated / HIGH RISK</td><td>Suspected AI Face (<span class="mono">P_fake=0.9980</span>, HIGH RISK, 281.2 ms)</td><td class="c"><b>PASS</b></td></tr>
    <tr class="hl"><td><b>T04</b></td><td>AI Face (<span class="mono">stylegan2.jpg</span>)</td><td>AI-Generated / HIGH RISK</td><td>Suspected AI Face (<span class="mono">P_fake=0.9976</span>, HIGH RISK, 203.3 ms)</td><td class="c"><b>PASS</b></td></tr>
    <tr class="hl"><td><b>T05</b></td><td>Non-Face Landscape (<span class="mono">.png</span>)</td><td>Graceful no-face warning</td><td><span class="mono">face_found=False</span>; clean warning banner (zero crash)</td><td class="c"><b>PASS</b></td></tr>
    <tr class="hl"><td><b>T06</b></td><td>Unsupported File (<span class="mono">.txt</span> / <span class="mono">.pdf</span>)</td><td>Rejected cleanly</td><td><span class="mono">ok=False</span>; unsupported extension message shown</td><td class="c"><b>PASS</b></td></tr>
    <tr class="hl"><td><b>T07</b></td><td>Corrupted <span class="mono">.jpg</span> &amp; 0-byte file</td><td>Rejected cleanly</td><td><span class="mono">ok=False</span>; <span class="mono">UnidentifiedImageError</span> handled gracefully</td><td class="c"><b>PASS</b></td></tr>
    <tr class="hl"><td><b>T08</b></td><td>Tiny 24&times;24 &amp; Strict <span class="mono">t=0.75</span></td><td>Tiny blocked; strict works</td><td>Tiny rejected; Strict <span class="mono">t=0.75</span> flags AI face (<span class="mono">0.9980</span>)</td><td class="c"><b>PASS</b></td></tr>
  </tbody>
</table>

{fig_block(18, "app/fig16_app_real_prediction.png", "Working e-KYC application output on Authentic Human Face (UAT T01): automated face crop, LOW RISK Auto-Approve verdict (P(Fake) = 0.14%, 237.4 ms CPU), Grad-CAM overlay, and 2D FFT spectrum.", max_h="2.10in")}

{fig_block(19, "app/fig17_app_fake_prediction_gradcam.png", "Working e-KYC application output on Stable Diffusion synthetic portrait (UAT T03): HIGH RISK Flag & Reject verdict (P(Fake) = 99.80%, 281.2 ms CPU) with localized Grad-CAM facial artifact heatmap and 2D FFT spectrum.", max_h="2.10in")}

{fig_block(20, "app/fig18_app_invalid_input_handling.png", "Graceful handling of non-face landscapes (T05), unsupported file extensions (.txt/.pdf, T06), and corrupted/empty files (T07) without application crashes or blind predictions.", max_h="2.00in")}

<h2 class="sub-h">12.3 Practical Industry Relevance</h2>
<p>In operational banking e-KYC workflows, our system acts as a low-cost, real-time pre-screening layer ahead of manual fraud queues: (1) <b>Low customer friction</b> via 97.14% precision / 2.59% FPR in Strict Banking mode, (2) <b>Zero GPU server capital cost</b> thanks to 70.4 ms model / &lt; 350 ms end-to-end CPU latency, (3) <b>Faster analyst resolution</b> using side-by-side Grad-CAM and 2D FFT evidence for Medium-Risk escalations (<span class="mono">0.35 &le; p &lt; 0.75</span>), and (4) <b>Regulatory privacy alignment</b> via ephemeral in-memory inference.</p>

<!-- ====================================================================== -->
<!-- SECTION 13: DISCUSSION, LIMITATIONS & FUTURE WORK                      -->
<!-- ====================================================================== -->
<h1 class="sec-h"><span class="sec-num">13.</span> Discussion, Limitations and Future Work</h1>

<h2 class="sub-h">13.1 Key Technical Findings &amp; Honest Limitations</h2>
<ol>
  <li><b>Severe Simultaneous Compression + Blur Sensitivity (OPT-2):</b> Under heavy JPEG <span class="mono">q=60</span> combined with Gaussian blur <span class="mono">r=0.8</span>, both OPT-1 (56.33%) and OPT-2 (55.76%) suffer high false positives on blurred real faces because blur erases genuine camera micro-texture. Augmentation alone cannot recover destroyed high-frequency signal.</li>
  <li><b>Unseen-Generator Generalization Gap (ABL-1B):</b> Withholding Stable Diffusion and StyleGAN3 completely from training drops test accuracy from 94.33% (seen 11 generators) to 56.76% (AUC 0.6168). Single-snapshot classifiers remain vulnerable to novel generative paradigms until adapted.</li>
  <li><b>Alias-Free GANs &amp; Partial Inpainting Evasion:</b> Even in-distribution, <span class="mono">stylegan3</span> (74.31%), <span class="mono">stylegan2</span> (79.51%), and partial-inpainting <span class="mono">mat</span> (81.31%) represent the hardest threats, driving 93.3% of false negatives.</li>
  <li><b>Dataset Demographic Lineage:</b> Because DS0001 authentic portraits derive from FFHQ/CelebA-HQ web corpora, performance across underrepresented skin tones, ages, and camera sensors requires formal subgroup auditing prior to regulated financial rollout.</li>
</ol>

<h2 class="sub-h">13.2 Concrete Future Work Roadmap</h2>
<ul>
  <li><b>Dual-Stream Spatial + Frequency Fusion:</b> Fuse ResNet-50 spatial embeddings with a dedicated lightweight 2D FFT / SRM noise-residual branch to directly exploit the divergent GAN vs. Diffusion spectral signatures discovered in Section 6.</li>
  <li><b>Capture-Time Sharpness Quality Gate:</b> Enforce a minimum Laplacian variance threshold at e-KYC capture time, prompting users to retake excessively blurred selfies before fraud scoring.</li>
  <li><b>Continual Generator Adaptation &amp; Liveness Fusion:</b> Periodically fine-tune on newly released generators (e.g., Flux, Midjourney v6+, video deepfakes) using replay buffers, and combine static face forensics with active video challenge-response liveness checks.</li>
  <li><b>Subgroup Fairness Evaluation:</b> Benchmark False Positive Rate parity across demographic groups using FairFace before production banking compliance sign-off.</li>
</ul>

<!-- ====================================================================== -->
<!-- SECTION 14: INDIVIDUAL TEAM MEMBER CONTRIBUTIONS                       -->
<!-- ====================================================================== -->
<h1 class="sec-h"><span class="sec-num">14.</span> Individual Team Member Contributions</h1>
<p>All five members of <b>GROUP 08</b> contributed equally (20% each, 100% total) across problem framing, data auditing, visual EDA, multi-family modeling, optimization, explainability, and live application deployment. Every deliverable is directly traceable to notebooks, scripts, metrics, and commits in <span class="url">{REPO_URL}</span>.</p>

<div class="tbl-cap">Table 12: Verified Individual Team Member Contributions (<span class="mono">01_management/team_contributions.csv</span>)</div>
<table class="data-tbl compact">
  <thead><tr><th class="c" style="width:6%;">Role</th><th style="width:21%;">Student Name &amp; Full ID</th><th style="width:30%;">Assigned Technical Ownership</th><th style="width:36%;">Verified Repository Deliverables</th><th class="num" style="width:7%;">Share</th></tr></thead>
  <tbody>
    {contrib_rows}
    <tr class="hl"><td class="c"><b>Total</b></td><td><b>GROUP 08 (5 Students)</b></td><td><b>End-to-End Computer Vision Solution</b></td><td><b>8 Kaggle Notebooks, 5 Evaluation Tables, 20 Annotated Figures, Live App &amp; Report</b></td><td class="num"><b>100%</b></td></tr>
  </tbody>
</table>

<!-- ====================================================================== -->
<!-- SECTION 15: AI USAGE DECLARATION                                       -->
<!-- ====================================================================== -->
<h1 class="sec-h"><span class="sec-num">15.</span> AI Usage Declaration</h1>
<div class="callout">
  <b>Policy Compliance Statement (&lt; 25% Hard Cap):</b> In full accordance with course academic integrity guidelines, cumulative AI-assisted support across this project remained strictly below the 25% cap at approximately <b>~15% of non-core scaffolding, syntax debugging, and formatting work</b>. Every team member independently executed, inspected, and verified all core Kaggle experiments (<span class="mono">STEP-003</span>&ndash;<span class="mono">STEP-015</span>), evaluation metrics, failure analyses, automated UAT suites (<span class="mono">8/8 pytest PASS</span>), and live Hugging Face Spaces deployment. Zero metrics, figures, citations, or individual contributions were fabricated.
</div>

<div class="tbl-cap">Table 13: Transparent Itemized AI Assistance Log (<span class="mono">01_management/ai_usage_log.md</span>)</div>
<table class="data-tbl compact">
  <thead><tr><th style="width:8%;">Entry</th><th style="width:11%;">Date</th><th style="width:14%;">Member(s)</th><th style="width:14%;">AI Tool</th><th style="width:24%;">Scope of Assistance</th><th style="width:22%;">Human Verification &amp; Ownership</th><th class="num" style="width:7%;">Share</th></tr></thead>
  <tbody>
    <tr><td><span class="mono">AI-001</span></td><td>2026-11-25</td><td>M1 (Assaduzzaman)</td><td>Gemini / Antigravity</td><td>Project plan scaffolding &amp; rubric checklist formatting</td><td>Team selected DS0001, locked e-KYC scope &amp; verified all 5 IDs</td><td class="num">~3%</td></tr>
    <tr><td><span class="mono">AI-002</span></td><td>2026-11-26</td><td>M1, M2</td><td>Gemini / Antigravity</td><td>Matplotlib plotting boilerplate &amp; token-masked sync helper</td><td>Team ran Kaggle audits/EDA, verified 50k counts &amp; 7/7 pytest</td><td class="num">~4%</td></tr>
    <tr><td><span class="mono">AI-003</span></td><td>2026-12-10</td><td>M3, M4</td><td>Gemini / Antigravity</td><td>Shared PyTorch AMP training loop &amp; chart layout styling</td><td>Team executed all GPU runs, verified every CSV/JSON &amp; Grad-CAM</td><td class="num">~4%</td></tr>
    <tr><td><span class="mono">AI-004</span></td><td>2026-12-10</td><td>M5 (Ishrat)</td><td>Gemini / Antigravity</td><td>Debugging OpenCV 5.1 Cascade &amp; HF ZeroGPU decorator</td><td>Team exported weights, ran 8/8 local UAT &amp; deployed live HF Space</td><td class="num">~2%</td></tr>
    <tr><td><span class="mono">AI-005</span></td><td>2026-12-18</td><td>All 5 Members</td><td>Gemini / Antigravity</td><td>HTML/PDF report layout scripting &amp; slide formatting</td><td>All 5 members audited every metric against CSV logs &amp; approved final PDF</td><td class="num">~2%</td></tr>
    <tr class="hl"><td colspan="6"><b>Total Cumulative Substantive AI Assistance (Strictly Compliant with &lt; 25% Policy Limit)</b></td><td class="num"><b>~15%</b></td></tr>
  </tbody>
</table>

<!-- ====================================================================== -->
<!-- SECTION 16: REFERENCES                                                 -->
<!-- ====================================================================== -->
<h1 class="sec-h"><span class="sec-num">16.</span> References</h1>
<div class="refs">
  <ol>
    <li>M. A. Rahman, B. Paul, N. H. Sarker, Z. I. A. Hakim, and S. A. Fattah, &ldquo;ArtiFact: A Large-Scale Dataset with Artificial and Factual Images for Generalizable and Robust Synthetic Image Detection,&rdquo; in <i>Proc. IEEE International Conference on Image Processing (ICIP)</i>, Kuala Lumpur, Malaysia, pp. 2200&ndash;2204, 2023. (Dataset Source &mdash; MIT License: <span class="url">{KAGGLE_URL}</span>).</li>
    <li>K. He, X. Zhang, S. Ren, and J. Sun, &ldquo;Deep Residual Learning for Image Recognition,&rdquo; in <i>Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)</i>, Las Vegas, NV, USA, pp. 770&ndash;778, 2016.</li>
    <li>M. Tan and Q. V. Le, &ldquo;EfficientNet: Rethinking Model Scaling for Convolutional Neural Networks,&rdquo; in <i>Proc. 36th International Conference on Machine Learning (ICML)</i>, PMLR vol. 97, pp. 6105&ndash;6114, 2019.</li>
    <li>A. Dosovitskiy, L. Beyer, A. Kolesnikov, D. Weissenborn, X. Zhai, T. Unterthiner, M. Dehghani, M. Minderer, G. Heigold, S. Gelly, J. Uszkoreit, and N. Houlsby, &ldquo;An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale,&rdquo; in <i>Proc. International Conference on Learning Representations (ICLR)</i>, 2021.</li>
    <li>R. R. Selvaraju, M. Cogswell, A. Das, R. Vedantam, D. Parikh, and D. Batra, &ldquo;Grad-CAM: Visual Explanations from Deep Networks via Gradient-Based Localization,&rdquo; in <i>Proc. IEEE International Conference on Computer Vision (ICCV)</i>, Venice, Italy, pp. 618&ndash;626, 2017.</li>
    <li>S.-Y. Wang, O. Wang, R. Zhang, A. Owens, and A. A. Efros, &ldquo;CNN-Generated Images Are Surprisingly Easy to Spot... for Now,&rdquo; in <i>Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)</i>, Seattle, WA, USA, pp. 8695&ndash;8704, 2020.</li>
    <li>R. Durall, M. Keuper, and J. Keuper, &ldquo;Watch Your Up-Convolution: CNN Based Generative Deep Neural Networks Are Failing to Reproduce Spectral Distributions,&rdquo; in <i>Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)</i>, Seattle, WA, USA, pp. 7890&ndash;7899, 2020.</li>
    <li>J. Frank, T. Eisenhofer, L. Sch&ouml;nherr, A. Fischer, D. Kolossa, and T. Holz, &ldquo;Leveraging Frequency Analysis for Deep Fake Image Recognition,&rdquo; in <i>Proc. 37th International Conference on Machine Learning (ICML)</i>, PMLR vol. 119, pp. 3247&ndash;3258, 2020.</li>
    <li>T. Karras, M. Aittala, S. Laine, E. H&auml;rk&ouml;nen, J. Hellsten, J. Lehtinen, and T. Aila, &ldquo;Alias-Free Generative Adversarial Networks (StyleGAN3),&rdquo; in <i>Advances in Neural Information Processing Systems (NeurIPS)</i>, vol. 34, pp. 852&ndash;863, 2021.</li>
    <li>R. Rombach, A. Blattmann, D. Lorenz, P. Esser, and B. Ommer, &ldquo;High-Resolution Image Synthesis with Latent Diffusion Models,&rdquo; in <i>Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)</i>, New Orleans, LA, USA, pp. 10684&ndash;10695, 2022.</li>
    <li>GROUP 08 Reproducible Codebase &amp; Evaluation Artifacts: <span class="url">{REPO_URL}</span> (MIT License) &amp; Live Vision Application: <span class="url">{LIVE_URL}</span>.</li>
  </ol>
</div>

</body>
</html>"""
    return html


def main() -> None:
    assert CHROME.is_file(), f"Chrome not found at {CHROME}"
    ev = verify_evidence()
    html = build_html(ev)
    assert "`" not in html, "Found raw markdown backtick in report HTML!"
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
    reader = PdfReader(str(OUT_PDF))
    mb = OUT_PDF.stat().st_size / (1024 * 1024)
    full_text = "\n".join(p.extract_text() or "" for p in reader.pages)
    # Automated GATE 6 text verification
    for req in [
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
        "93.75%",
        "97.14%",
        "70.38",
        "MIT License",
    ]:
        assert req in full_text, f"Missing required string in generated PDF: {req}"
    print(f"[PASS] Generated {OUT_PDF} ({len(reader.pages)} pages, {mb:.2f} MB) — ALL 17 sections & GATE 6 assertions verified!")


if __name__ == "__main__":
    main()
