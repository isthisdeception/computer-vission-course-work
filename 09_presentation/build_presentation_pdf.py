"""STEP-020: Render pixel-perfect 16:9 PDF version of the 15-slide GROUP 08 presentation.

- Clean white Title / Introduction slide with full 5-member roster
- No top-right "Speaker:" badge (full-width clean slide titles)
- Highlighted per-slide presenter Name & Full Student ID pill in the footer
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import fitz  # PyMuPDF

REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = REPO_ROOT / "09_presentation"
OUT_HTML = OUT_DIR / "_slides_print.html"
OUT_PDF = OUT_DIR / "GROUP08_CV_Presentation.pdf"
FIG = REPO_ROOT / "06_evaluation/figures"

TEAM = [
    ("Member 1", "Md Assaduzzaman", "0242310005101233", "Problem framing, DS0001 audit, license & leak-free splits", "20%"),
    ("Member 2", "Khadijatul Kobra Keya", "0242310005101223", "Visual EDA, preprocessing & training-only augmentation", "20%"),
    ("Member 3", "Mymuna Ibnat Priota", "0242310005101804", "4 vision models across 3 families & baseline runs", "20%"),
    ("Member 4", "Odito Al Nafiu", "0242310005101253", "OPT-1..3, ablations, per-gen eval, Grad-CAM & FFT", "20%"),
    ("Member 5", "Ishrat Jahan", "0242310005101164", "Streamlit/Gradio app, face-crop, UAT & HF Spaces", "20%"),
]
M1 = ("Md Assaduzzaman", "0242310005101233")
M2 = ("Khadijatul Kobra Keya", "0242310005101223")
M3 = ("Mymuna Ibnat Priota", "0242310005101804")
M4 = ("Odito Al Nafiu", "0242310005101253")
M5 = ("Ishrat Jahan", "0242310005101164")
ALL5 = ("GROUP 08 — All 5 Members", "Md Assaduzzaman · Keya · Priota · Nafiu · Ishrat")

LIVE_URL = "https://huggingface.co/spaces/isthisdeception/ekyc-ai-face-verification"
REPO_URL = "https://github.com/isthisdeception/computer-vission-course-work"
TOTAL = 16


def img_uri(rel_path: str) -> str:
    p = (FIG / rel_path).resolve()
    assert p.is_file(), f"Missing figure: {p}"
    return p.as_uri()


def footer_html(presenter: tuple[str, str], num: int) -> str:
    name, sid = presenter
    if num < TOTAL:
        badge = f'<span class="p-name">{name}</span><span class="p-sep">|</span><span class="p-id">ID: {sid}</span>'
    else:
        badge = f'<span class="p-name">{name}</span><span class="p-sep">|</span><span class="p-id-sm">{sid}</span>'
    return f"""
    <div class="footer">
      <div class="presenter-pill">{badge}</div>
      <div class="pnum">GROUP 08 &nbsp;·&nbsp; {num} / {TOTAL}</div>
    </div>"""


def header_html(kicker: str, title: str) -> str:
    return f"""
    <div class="top-bar"><div class="top-bar-accent"></div></div>
    <div class="slide-header">
      <div class="kicker">{kicker}</div>
      <h1>{title}</h1>
    </div>"""


def build_html() -> str:
    team_slide_rows = "".join(
        f"<tr><td><b>{m[0]}</b></td><td><b>{m[1]}</b></td><td class='mono'>{m[2]}</td><td>{m[3]}</td><td class='num'><b>{sl}</b></td></tr>"
        for m, sl in zip(TEAM, ["1–4", "5–6", "7–8", "9–13", "14–15"])
    )

    slides = [
        # SLIDE 1 — Clean White Introduction / Cover Slide (Title, Course & Instructor ONLY)
        f"""
        <section class="slide hero-white">
          <div class="top-bar tall"><div class="top-bar-accent" style="width:3.8in;"></div></div>
          <div class="hero-inner">
            <div class="uni-eyebrow">DAFFODIL INTERNATIONAL UNIVERSITY &nbsp;·&nbsp; DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING</div>
            <div class="hero-badge">FALL 2026 &nbsp;|&nbsp; COMPUTER VISION PROJECT &nbsp;|&nbsp; GROUP 08</div>
            <div class="hero-title">AI-Generated Face Detection for Digital Identity<br>Verification (e-KYC) and Fraud Prevention</div>
            <div class="hero-sub">Industry Domain: <b>Cybersecurity (Finance &amp; Banking e-KYC Fraud Defense)</b> &nbsp;·&nbsp; Dataset: <b>DS0001</b> (ArtiFact 50,000 Faces, 13 Generators, MIT License)</div>
            <div class="hero-rule"></div>
            <div class="grid-2" style="margin-top:0.08in;flex:1;">
              <div class="card top-accent" style="background:#F8FAFC;">
                <div class="card-tag navy">COURSE INFORMATION</div>
                <ul class="blist" style="margin-top:0.10in;gap:0.09in;">
                  <li><b>Course:</b> Computer Vision (Project-Based Assignment &amp; Presentation)</li>
                  <li><b>Semester:</b> Fall 2026</li>
                  <li><b>Group:</b> GROUP 08 (5 Students)</li>
                  <li><b>Department:</b> Department of Computer Science and Engineering</li>
                  <li><b>Faculty:</b> Faculty of Science and Information Technology</li>
                  <li><b>University:</b> Daffodil International University</li>
                </ul>
              </div>
              <div class="card top-accent border-teal" style="background:#F8FAFC;">
                <div class="card-tag teal">COURSE INSTRUCTOR</div>
                <div style="margin-top:0.10in;">
                  <div style="font-size:17pt;font-weight:700;color:#0F2942;">Mr. Md. Shahriar Shakil</div>
                  <div style="font-size:11pt;font-weight:700;color:#0D7A5F;margin-top:2px;margin-bottom:0.12in;">Lecturer (Senior Scale)</div>
                </div>
                <ul class="blist" style="gap:0.08in;">
                  <li><b>Department:</b> Department of Computer Science and Engineering</li>
                  <li><b>Faculty:</b> Faculty of Science and Information Technology</li>
                  <li><b>Institution:</b> Daffodil International University</li>
                  <li><b>E-mail:</b> <span class="mono">shakil.cse@diu.edu.bd</span></li>
                </ul>
              </div>
            </div>
          </div>
          {footer_html(M1, 1)}
        </section>""",

        # SLIDE 2 — Team Members & Presentation Contents (Topic 1)
        f"""
        <section class="slide">
          {header_html("Topic 1 · Team Roster & Contents", "GROUP 08 Team Members & Presentation Contents")}
          <div class="content col-stack" style="gap:0.14in;">
            <div>
              <div class="subhead" style="margin-bottom:0.06in;">Project Team Roster (GROUP 08 — Exactly 5 Members)</div>
              <table class="tbl compact">
                <thead><tr><th style="width:10%">Role</th><th style="width:23%">Student Full Name</th><th style="width:19%">Full Student ID</th><th>Primary Technical Ownership</th><th class="num" style="width:8%">Slides</th></tr></thead>
                <tbody>{team_slide_rows}</tbody>
              </table>
            </div>
            <div>
              <div class="subhead" style="margin-bottom:0.06in;">Presentation Contents &amp; Structure</div>
              <div class="flow-row" style="margin-top:0;gap:0.12in;">
                <div class="flow-card" style="height:1.38in;"><div class="flow-hdr navy">01 · Problem &amp; Data</div><div class="flow-body"><div><b>Slides 3–4</b></div><div>e-KYC fraud threat,<br>KPIs &amp; DS0001 50k</div></div></div>
                <div class="flow-card" style="height:1.38in;"><div class="flow-hdr navymid">02 · EDA &amp; Splits</div><div class="flow-body"><div><b>Slides 5–6</b></div><div>Blur/FFT forensics,<br>70/15/15 splits &amp; aug</div></div></div>
                <div class="flow-card" style="height:1.38in;"><div class="flow-hdr teal">03 · 4 Vision Models</div><div class="flow-body"><div><b>Slides 7–8</b></div><div>Traditional CV, CNNs<br>&amp; ViT-B/16 baseline</div></div></div>
                <div class="flow-card" style="height:1.38in;"><div class="flow-hdr blue">04 · Opt, Abl &amp; XAI</div><div class="flow-body"><div><b>Slides 9–13</b></div><div>OPT-1..3, unseen-gen,<br>Grad-CAM &amp; errors</div></div></div>
                <div class="flow-card" style="height:1.38in;"><div class="flow-hdr teal">05 · Live App &amp; Gov</div><div class="flow-body"><div><b>Slides 14–16</b></div><div>HF Spaces live demo,<br>impact &amp; AI policy</div></div></div>
              </div>
            </div>
            <div class="hero-links" style="margin-top:auto;">
              <div><b>Live App (Hugging Face Spaces):</b> &nbsp;<span class="link-val">{LIVE_URL}</span></div>
              <div><b>Source Code &amp; Full Reproducible Evidence:</b> &nbsp;<span class="link-val">{REPO_URL}</span></div>
            </div>
          </div>
          {footer_html(M1, 2)}
        </section>""",

        # SLIDE 3 — Industry Problem & Architecture
        f"""
        <section class="slide">
          {header_html("Topic 2 · Industry Motivation & Architecture", "Industry Problem, Stakeholders & Proposed e-KYC Solution")}
          <div class="content">
            <div class="grid-2" style="height:3.40in;">
              <div class="card">
                <h3>Real-World Cybersecurity Problem (e-KYC Fraud)</h3>
                <ul class="blist">
                  <li><b>Threat:</b> Banks, fintechs, and telecoms rely on selfie/portrait e-KYC onboarding; modern GAN &amp; Diffusion models manufacture photorealistic fake identities at zero cost.</li>
                  <li><b>Why Metadata Fails:</b> EXIF metadata is stripped during upload and human reviewers perform near chance on modern synthetic faces.</li>
                  <li><b>Stakeholders:</b> e-KYC fraud analysts, digital banking onboarding teams, trust &amp; safety engineers, and compliance auditors.</li>
                  <li><b>Core Objective:</b> Deliver a fast, calibrated, explainable CV screener catching synthetic faces while minimizing false rejection of real customers.</li>
                </ul>
              </div>
              <div class="card">
                <h3>Target KPIs vs. Achieved Outcomes</h3>
                <table class="tbl compact">
                  <thead><tr><th>Industry KPI</th><th>Target</th><th>Achieved (Verified)</th></tr></thead>
                  <tbody>
                    <tr class="hl"><td>Test F1 / ROC-AUC</td><td>&ge; 0.92 / &ge; 0.96</td><td><b>0.9331 / 0.9796</b> (OPT-1: 0.9810)</td></tr>
                    <tr class="hl"><td>Strict Banking Precision</td><td>High Precision</td><td><b>97.14%</b> @ 2.59% FPR (t = 0.75)</td></tr>
                    <tr><td>CPU Inference Latency</td><td>&lt; 500 ms / img</td><td><b>70.4 ms</b> model (203–347 ms E2E)</td></tr>
                    <tr><td>Analyst Explainability</td><td>Visual evidence</td><td>Grad-CAM + 2D FFT per portrait</td></tr>
                    <tr><td>Live Deployment</td><td>Working App</td><td>Live HF Spaces + 8/8 UAT PASS</td></tr>
                  </tbody>
                </table>
              </div>
            </div>
            <div class="subhead" style="margin-top:0.13in;">Proposed End-to-End Computer Vision Pipeline</div>
            <div class="flow-row">
              <div class="flow-card"><div class="flow-hdr navy">1. Input Validator</div><div class="flow-body">Rejects invalid ext,<br>corrupt, 0-byte, &gt;15 MB</div></div>
              <div class="arrow">&rarr;</div>
              <div class="flow-card"><div class="flow-hdr navymid">2. Face Detector</div><div class="flow-body">OpenCV crop (+25%)<br>Rejects non-faces</div></div>
              <div class="arrow">&rarr;</div>
              <div class="flow-card"><div class="flow-hdr teal">3. ResNet-50 (OPT-2)</div><div class="flow-body">224&times;224 RGB tensor<br>Trained on 13 gens</div></div>
              <div class="arrow">&rarr;</div>
              <div class="flow-card"><div class="flow-hdr blue">4. e-KYC Calibration</div><div class="flow-body">Low (&lt;0.35) / Review<br>High Risk (&ge;0.75)</div></div>
              <div class="arrow">&rarr;</div>
              <div class="flow-card"><div class="flow-hdr teal">5. Visual Forensics</div><div class="flow-body">Grad-CAM layer4 +<br>2D FFT Spectrum</div></div>
            </div>
          </div>
          {footer_html(M1, 3)}
        </section>""",

        # SLIDE 4 — Dataset Overview
        f"""
        <section class="slide">
          {header_html("Topic 3 · Dataset & Annotations", "Dataset Overview: DS0001 (ArtiFact Face Subset — 50,000 Images)")}
          <div class="content grid-split-46">
            <div class="col-stack">
              <table class="tbl compact">
                <thead><tr><th style="width:32%">Dataset Property</th><th>Verified Specification</th></tr></thead>
                <tbody>
                  <tr><td>Source &amp; Citation</td><td>ArtiFact Face Subset (Rahman et al., IEEE ICIP 2023)</td></tr>
                  <tr><td>Storage Tier</td><td>Kaggle: <span class="mono">isthisdeception/ds0001-artifact-face-subset</span></td></tr>
                  <tr><td>License &amp; Rights</td><td><b>MIT License</b> (permissive academic &amp; app use)</td></tr>
                  <tr><td>Total Images</td><td><b>50,000</b> RGB JPEG faces (200 &times; 200 px, ratio 1.0)</td></tr>
                  <tr class="hl"><td>Class Balance</td><td>Exact <b>50/50</b> — 25,000 Real (0) / 25,000 Fake (1)</td></tr>
                  <tr class="hl"><td>Synthetic Diversity</td><td><b>13 generators</b> (~1,923 each): GANs, Diffusion, Transformers, Inpainting &amp; 3D Synthetics</td></tr>
                  <tr><td>Integrity Audit</td><td>0 corrupt files, 0 nulls, 0 duplicate MD5 hashes</td></tr>
                  <tr><td>Annotation Schema</td><td><span class="mono">image_id, rel_path, label, generator, width/height, md5</span></td></tr>
                </tbody>
              </table>
              <div class="callout amber">
                <div class="callout-title">Domain-Alignment Design Insight</div>
                <div>Because DS0001 consists of tightly cropped 200&times;200 faces, deploying a raw classifier on uncropped selfies fails. We solve this in production via automatic OpenCV face detection + 25% margin cropping.</div>
              </div>
            </div>
            <div class="img-panel">
              <img src="{img_uri('eda/fig02_sample_grid_real_vs_fake.png')}" />
              <div class="cap">Fig 02: 4 Real human faces (top row) vs. 12 distinct AI generators in DS0001.</div>
            </div>
          </div>
          {footer_html(M1, 4)}
        </section>""",

        # SLIDE 5 — Visual EDA
        f"""
        <section class="slide">
          {header_html("Topic 3 · Visual Exploratory Data Analysis", "Class Balance, 13-Generator Spread & Environmental Variations")}
          <div class="content grid-split-60">
            <div class="col-stack" style="gap:0.12in;">
              <div class="img-panel" style="height:2.72in;"><img src="{img_uri('eda/fig01_class_generator_distribution.png')}" /></div>
              <div class="img-panel" style="height:2.72in;"><img src="{img_uri('eda/fig03_environmental_variations.png')}" /></div>
            </div>
            <div class="col-stack" style="gap:0.14in;">
              <div class="kpi-row">
                <div class="kpi teal"><div class="kpi-val">50 / 50%</div><div class="kpi-lbl">Balanced Real &amp; Fake<br>Across Train/Val/Test</div></div>
                <div class="kpi blue"><div class="kpi-val">1.84&times; Gap</div><div class="kpi-lbl">Laplacian Sharpness<br>Real 0.0085 vs 0.0046</div></div>
              </div>
              <div class="card" style="flex:1;">
                <h3>Key EDA Findings (Stratified n = 4,000)</h3>
                <ul class="blist">
                  <li><b>Identical Illumination:</b> Mean brightness is nearly identical (Real 0.458 &plusmn; 0.109 vs. Fake 0.449 &plusmn; 0.110) — naive color/brightness thresholds cannot separate classes.</li>
                  <li><b>Micro-Texture Smoothing:</b> Real portraits show nearly 2&times; higher median Laplacian sharpness (0.00847 vs. 0.00459), revealing synthetic skin over-smoothing.</li>
                  <li><b>Real-World Variations:</b> Data-driven extremes (Fig 03) confirm strong diversity in dark/bright lighting, soft-focus blur, contrast, and warm/cool color casts.</li>
                  <li><b>Modeling Implication:</b> Requires both spectral/texture cues and deep spatial representations trained across all 13 generator families.</li>
                </ul>
              </div>
            </div>
          </div>
          {footer_html(M2, 5)}
        </section>""",

        # SLIDE 6 — Spectral Forensics, Splits & Augmentation
        f"""
        <section class="slide">
          {header_html("Topic 4 · Preprocessing, Augmentation & Splits", "Spectral Forensics, Leak-Free Splits & Training-Only Augmentation")}
          <div class="content col-stack" style="gap:0.10in;">
            <div class="img-panel" style="height:2.38in;"><img src="{img_uri('eda/fig05_average_fft_spectrum.png')}" /></div>
            <div class="banner-note">Fig 05 (2D FFT High-Freq Tail r=70–99 px): Real = 1.488 &nbsp;|&nbsp; All Fakes = 1.266 &nbsp;|&nbsp; StyleGAN2 = 1.391 &nbsp;|&nbsp; Stable Diffusion = 1.778 (divergent spectral signatures!)</div>
            <div class="grid-split-46" style="flex:1;">
              <div class="card">
                <h3>Leak-Free Splits &amp; Preprocessing Rules</h3>
                <ul class="blist sm">
                  <li><b>Canonical Split (70 / 15 / 15):</b> 35,000 Train / 7,500 Val / 7,500 Test — jointly stratified by (label, generator), verified 0 overlap on image_id, rel_path &amp; MD5.</li>
                  <li><b>Unseen-Gen Ablation Split:</b> Holds out <span class="mono">stable_diffusion</span> + <span class="mono">stylegan3</span> exclusively in test (0 in train/val).</li>
                  <li><b>Deterministic Eval Pipeline:</b> RGB &rarr; 224&times;224 bicubic resize &rarr; ImageNet normalization (7/7 pytest PASS).</li>
                  <li><b>Training-Only Augmentation:</b> Basic (RandomFlip) for baselines; Robust (JPEG q=40–95 + Gaussian Blur + Color Jitter) strictly on Train.</li>
                </ul>
              </div>
              <div class="img-panel">
                <img src="{img_uri('eda/fig06_augmentation_preview.png')}" />
                <div class="cap">Fig 06: Deterministic eval resize vs. training-only robust augmentations.</div>
              </div>
            </div>
          </div>
          {footer_html(M2, 6)}
        </section>""",

        # SLIDE 7 — Vision Architectures
        f"""
        <section class="slide">
          {header_html("Topic 5 · Vision Architectures & Baselines", "4 Meaningful Vision Models Across 3 Distinct Architectural Families")}
          <div class="content col-stack" style="gap:0.14in;">
            <div class="grid-3" style="height:2.90in;">
              <div class="card top-accent">
                <div class="card-tag navy">FAMILY 1 · TRADITIONAL CV</div>
                <h3>M1: Handcrafted Forensics</h3>
                <ul class="blist sm">
                  <li><b>46 Forensic Features:</b> 16-bin 2D FFT radial spectrum + 10-bin uniform LBP + 12 RGB/YCbCr stats + 8 Laplacian/Sobel/corr.</li>
                  <li><b>Classifiers:</b> Random Forest (300 trees) vs. RBF-SVM (StandardScaler fitted strictly on Train).</li>
                  <li><b>Role:</b> Interpretable non-DL baseline (18.9 ms CPU); zero pre-trained weights.</li>
                </ul>
              </div>
              <div class="card top-accent">
                <div class="card-tag teal">FAMILY 2 · CONVOLUTIONAL (CNNs)</div>
                <h3>M2: ResNet-50 &amp; M3: EfficientNet-B0</h3>
                <ul class="blist sm">
                  <li><b>M2a Frozen Probe (4.1k params):</b> ImageNet-1K ResNet-50 frozen backbone — isolates pre-trained baseline.</li>
                  <li><b>M2b Fine-Tuned (23.5M, 89.7 MB):</b> Full fine-tuning (Adam 1e-4, AMP, 5 epochs) — team training.</li>
                  <li><b>M3 EfficientNet-B0 (4.0M, 15.3 MB):</b> 6&times; smaller CNN testing edge/server efficiency trade-off.</li>
                </ul>
              </div>
              <div class="card top-accent">
                <div class="card-tag blue">FAMILY 3 · VISION TRANSFORMER</div>
                <h3>M4: ViT-B/16 (Self-Attention)</h3>
                <ul class="blist sm">
                  <li><b>Architecture (85.8M, 327.3 MB):</b> 16&times;16 patch embeddings + global multi-head self-attention (<span class="mono">timm</span>).</li>
                  <li><b>Training Setup:</b> ImageNet-1K pretrained, fine-tuned with Adam (lr=3e-5, batch 32, AMP, 5 epochs).</li>
                  <li><b>Role:</b> Tests whether global spatial attention outperforms local CNN texture filters.</li>
                </ul>
              </div>
            </div>
            <div class="grid-split-55" style="flex:1;">
              <div class="img-panel"><img src="{img_uri('models/fig07_m1_feature_importance.png')}" /></div>
              <div class="card">
                <h3>Controlled Experimental Protocol</h3>
                <ul class="blist">
                  <li><b>Identical Test Benchmark:</b> All 4 models evaluated on the exact same 7,500 canonical test images.</li>
                  <li><b>Strict Validation Selection:</b> Early stopping &amp; best checkpoint selected strictly by Validation F1 (zero test peeking).</li>
                  <li><b>Full Reproducibility:</b> Global <span class="mono">SEED=42</span>, mixed precision on Kaggle T4 GPU, all runs tracked in <span class="mono">experiment_registry.csv</span>.</li>
                </ul>
              </div>
            </div>
          </div>
          {footer_html(M3, 7)}
        </section>""",

        # SLIDE 8 — Baseline Comparison
        f"""
        <section class="slide">
          {header_html("Topic 6 · Baseline Model Comparison", "Baseline Benchmark: Traditional CV vs. CNNs vs. ViT-B/16")}
          <div class="content col-stack" style="gap:0.14in;">
            <table class="tbl compact">
              <thead><tr><th>ID</th><th>Model Architecture</th><th>Family</th><th class="num">Params</th><th class="num">Size (MB)</th><th class="num">Test Acc</th><th class="num">Precision</th><th class="num">Recall</th><th class="num">Test F1</th><th class="num">ROC-AUC</th><th class="num">Latency</th></tr></thead>
              <tbody>
                <tr><td><b>M1</b></td><td>RBF-SVM (FFT+LBP+Color)</td><td>Traditional CV</td><td class="num">46 feats</td><td class="num">—</td><td class="num">74.39%</td><td class="num">76.76%</td><td class="num">69.95%</td><td class="num">0.7320</td><td class="num">0.8177</td><td class="num">18.9 ms (CPU)</td></tr>
                <tr><td><b>M2a</b></td><td>ResNet-50 (Frozen Probe)</td><td>Classic CNN</td><td class="num">23.51M</td><td class="num">89.69</td><td class="num">76.97%</td><td class="num">76.87%</td><td class="num">77.17%</td><td class="num">0.7702</td><td class="num">0.8499</td><td class="num">—</td></tr>
                <tr class="hl"><td><b>M2b</b></td><td><b>ResNet-50 (Full Fine-Tuned)</b></td><td>Classic CNN</td><td class="num">23.51M</td><td class="num">89.69</td><td class="num"><b>91.31%</b></td><td class="num">90.96%</td><td class="num"><b>91.73%</b></td><td class="num"><b>0.9134</b></td><td class="num"><b>0.9726</b></td><td class="num"><b>6.30 ms</b></td></tr>
                <tr><td><b>M3</b></td><td>EfficientNet-B0</td><td>Lightweight CNN</td><td class="num">4.01M</td><td class="num">15.30</td><td class="num">89.27%</td><td class="num">91.61%</td><td class="num">86.45%</td><td class="num">0.8896</td><td class="num">0.9595</td><td class="num">7.95 ms</td></tr>
                <tr><td><b>M4</b></td><td>ViT-B/16</td><td>Vision Transformer</td><td class="num">85.80M</td><td class="num">327.30</td><td class="num">90.76%</td><td class="num"><b>92.42%</b></td><td class="num">88.80%</td><td class="num">0.9058</td><td class="num">0.9695</td><td class="num">18.25 ms</td></tr>
              </tbody>
            </table>
            <div class="grid-split-68" style="flex:1;">
              <div class="img-panel"><img src="{img_uri('models/fig08_baseline_model_comparison.png')}" /></div>
              <div class="card border-teal">
                <h3 style="color:#0D7A5F;">Why ResNet-50 Advances to Part 4</h3>
                <ul class="blist sm">
                  <li><b>Pre-Trained vs. Fine-Tuned:</b> Full fine-tuning boosts ResNet-50 F1 by <b>+14.32%</b> over frozen probe (0.7702 &rarr; 0.9134).</li>
                  <li><b>Beats ViT &amp; EffNet:</b> Highest Test F1 (0.9134), Recall (91.73%), &amp; AUC (0.9726).</li>
                  <li><b>Speed &amp; Footprint:</b> 2.9&times; faster and 3.6&times; smaller than ViT-B/16 (6.30 vs. 18.25 ms).</li>
                  <li><b>Local Inductive Bias:</b> Convolutional filters capture fine pixel-level synthesis artifacts better than 16&times;16 ViT patches.</li>
                </ul>
              </div>
            </div>
          </div>
          {footer_html(M3, 8)}
        </section>""",

        # SLIDE 9 — Optimizations
        f"""
        <section class="slide">
          {header_html("Topic 5 & 6 · Optimization Before / After", "Three Controlled Optimizations on Winning ResNet-50 Backbone")}
          <div class="content col-stack" style="gap:0.12in;">
            <table class="tbl compact xs">
              <thead><tr><th>Optimization</th><th>Configuration (Before &rarr; After)</th><th>Eval Condition</th><th class="num">Acc</th><th class="num">Prec</th><th class="num">Recall</th><th class="num">F1</th><th class="num">AUC</th></tr></thead>
              <tbody>
                <tr><td><b>OPT-1: Optimizer &amp; LR</b></td><td>Before: M2b Adam 1e-4 (5 ep)</td><td>Clean Test</td><td class="num">91.31%</td><td class="num">90.96%</td><td class="num">91.73%</td><td class="num">0.9134</td><td class="num">0.9726</td></tr>
                <tr class="hl"><td><b>OPT-1: Optimizer &amp; LR</b></td><td><b>After: AdamW 2e-4 + CosineLR + LS 0.05 (7 ep)</b></td><td>Clean Test</td><td class="num"><b>93.75%</b></td><td class="num">93.97%</td><td class="num"><b>93.49%</b></td><td class="num"><b>0.9373</b></td><td class="num"><b>0.9810</b></td></tr>
                <tr><td><b>OPT-2: Robustness Aug</b></td><td>Before: OPT-1 Basic Flip Only</td><td>Degraded (JPEG60+Blur)</td><td class="num">56.33%</td><td class="num">53.42%</td><td class="num">98.99%</td><td class="num">0.6939</td><td class="num">0.7105</td></tr>
                <tr><td><b>OPT-2: Robustness Aug</b></td><td>After: JPEG(40-95) + Blur + Jitter (Train-Only)</td><td>Clean / Degraded</td><td class="num">93.40% / 55.76%</td><td class="num">94.36% / 53.09%</td><td class="num">92.32% / 98.83%</td><td class="num">0.9333 / 0.6908</td><td class="num">0.9796 / 0.7089</td></tr>
                <tr><td><b>OPT-3: e-KYC Threshold</b></td><td>After: Calibrated Best-F1 (t = 0.490 on Val)</td><td>Clean Test (OPT-2)</td><td class="num">93.37%</td><td class="num">94.16%</td><td class="num">92.48%</td><td class="num">0.9331</td><td class="num">0.9796</td></tr>
                <tr class="hl"><td><b>OPT-3: e-KYC Threshold</b></td><td><b>After: Strict Banking Low-FPR &le;3% (t = 0.750)</b></td><td>Clean Test (OPT-2)</td><td class="num">92.68%</td><td class="num"><b>97.14%</b></td><td class="num">87.95%</td><td class="num">0.9232</td><td class="num">0.9796</td></tr>
              </tbody>
            </table>
            <div class="grid-2" style="flex:1;">
              <div class="img-panel"><img src="{img_uri('models/fig09_robustness_before_after.png')}" /></div>
              <div class="img-panel"><img src="{img_uri('models/fig10_threshold_pr_roc_curve.png')}" /></div>
            </div>
          </div>
          {footer_html(M4, 9)}
        </section>""",

        # SLIDE 10 — Ablations & Confusion Matrices
        f"""
        <section class="slide">
          {header_html("Topic 6 · Controlled Ablation & Quantitative Evaluation", "Ablation Studies, Confusion Matrices & Hardware Speed")}
          <div class="content grid-split-52">
            <div class="col-stack" style="gap:0.13in;">
              <div>
                <div class="subhead" style="margin-bottom:0.06in;">Controlled Ablation Studies (ABL-1A &amp; ABL-1B)</div>
                <table class="tbl compact xs">
                  <thead><tr><th>Ablation Study</th><th>Eval Split</th><th class="num">Acc</th><th class="num">F1</th><th class="num">AUC</th></tr></thead>
                  <tbody>
                    <tr><td>ABL-1A: Without Robust Aug</td><td>Clean / Degraded</td><td class="num">93.75% / 56.33%</td><td class="num">0.937 / 0.694</td><td class="num">0.981 / 0.711</td></tr>
                    <tr><td>ABL-1A: With Robust Aug</td><td>Clean / Degraded</td><td class="num">93.40% / 55.76%</td><td class="num">0.933 / 0.691</td><td class="num">0.980 / 0.709</td></tr>
                    <tr class="hl"><td><b>ABL-1B: 11 Seen Generators</b></td><td>Seen-11 Val (6.3k)</td><td class="num"><b>94.33%</b></td><td class="num"><b>0.9430</b></td><td class="num"><b>0.9857</b></td></tr>
                    <tr><td><b>ABL-1B: Unseen SD + StyleGAN3</b></td><td>Unseen-2 Test (7.7k)</td><td class="num">56.76%</td><td class="num">0.2989</td><td class="num">0.6168</td></tr>
                  </tbody>
                </table>
              </div>
              <div class="kpi-row-3">
                <div class="kpi teal"><div class="kpi-val">6.17 ms</div><div class="kpi-lbl">GPU Latency (T4)<br>~162 img/sec</div></div>
                <div class="kpi blue"><div class="kpi-val">70.38 ms</div><div class="kpi-lbl">Model CPU Latency<br>~14.2 img/sec</div></div>
                <div class="kpi navy"><div class="kpi-val">2.59% FPR</div><div class="kpi-lbl">97/3,750 Real FPs<br>at Strict t = 0.75</div></div>
              </div>
              <div class="callout crimson" style="flex:1;">
                <div class="callout-title">Honest Scientific Takeaway from Both Ablations</div>
                <ul class="blist sm" style="margin-top:0.04in;">
                  <li><b>Heavy Blur Destroys Real Texture:</b> Simultaneous blur r=0.8 + JPEG q=60 flattens real skin pores, causing real faces to look AI-smooth (98.8% recall, high FPR).</li>
                  <li><b>Unseen-Generator Gap:</b> Zero-shot recall drops sharply on unseen <span class="mono">stable_diffusion</span> (8.7%) and <span class="mono">stylegan3</span> (28.2%), proving continual updates are essential.</li>
                </ul>
              </div>
            </div>
            <div class="img-panel">
              <img src="{img_uri('eval/fig11_confusion_matrices.png')}" />
              <div class="cap">Fig 11: Final ResNet-50 reduces errors by 74% vs. M1 Traditional CV (1,921 &rarr; 497 errors out of 7,500 test images).</div>
            </div>
          </div>
          {footer_html(M4, 10)}
        </section>""",

        # SLIDE 11 — Per-Generator Breakdown
        f"""
        <section class="slide">
          {header_html("Topic 6 & 7 · Granular Generalization", "Per-Generator Detection Rate Across All 13 Synthetic Generators")}
          <div class="content grid-split-62">
            <div class="img-panel"><img src="{img_uri('eval/fig12_per_generator_performance.png')}" /></div>
            <div class="card">
              <h3>Generator-Level Forensic Analysis</h3>
              <ul class="blist">
                <li><b>Near-Perfect (98%–100%):</b> <span class="mono">cips</span> (100%), <span class="mono">face_synthetics</span> (100%), <span class="mono">stargan</span> (100%), <span class="mono">stable_diffusion</span> (99.3%), <span class="mono">taming_transformer</span> (99.3%), <span class="mono">sfhq</span> (99.0%), <span class="mono">gansformer</span> (97.9%), <span class="mono">stylegan1</span> (97.9%).</li>
                <li><b>Authentic Real Specificity:</b> <b>94.27%</b> (3,535 / 3,750 real portraits approved cleanly at t=0.49; rises to <b>97.41%</b> at strict t=0.75).</li>
                <li><b>Hardest Photorealistic GANs:</b> <span class="mono">stylegan3</span> (74.3%) and <span class="mono">stylegan2</span> (79.5%) eliminate classic checkerboard upsampling artifacts and closely match real FFHQ skin pores.</li>
                <li><b>Partial Inpainting Challenge:</b> <span class="mono">mat</span> (81.3%) and <span class="mono">lama</span> (88.6%) modify only masked facial sub-regions while leaving authentic camera pixels intact elsewhere.</li>
              </ul>
            </div>
          </div>
          {footer_html(M4, 11)}
        </section>""",

        # SLIDE 12 — Explainability
        f"""
        <section class="slide">
          {header_html("Topic 7 · Model Explainability (XAI)", "Visual Explanations: Grad-CAM Spatial Attention & 2D FFT Spectra")}
          <div class="content grid-split-46">
            <div class="img-panel">
              <img src="{img_uri('xai/fig13_gradcam_correct_predictions.png')}" />
              <div class="cap">Fig 13: Native PyTorch Grad-CAM (layer4[-1]) on correctly classified Real &amp; AI faces.</div>
            </div>
            <div class="col-stack" style="gap:0.12in;">
              <div class="img-panel" style="height:3.40in;">
                <img src="{img_uri('xai/fig15_fft_real_vs_fake_cases.png')}" />
                <div class="cap">Fig 15: Spatial faces paired with 2D FFT log-magnitude spectra (Real vs. 3 AI paradigms).</div>
              </div>
              <div class="card border-teal" style="flex:1;">
                <h3 style="color:#0D7A5F;">What the Forensic Model Attends To (Analyst Value)</h3>
                <ul class="blist sm">
                  <li><b>Facial Boundaries &amp; Eyes:</b> Grad-CAM consistently focuses on eye reflections, nose/lip geometry, hairline transitions, and cheek micro-texture rather than background shortcuts.</li>
                  <li><b>Spectral Confirmation:</b> 2D FFT exposes periodic peaks in GANs and elevated high-frequency residuals in Diffusion, giving e-KYC analysts dual spatial + spectral evidence.</li>
                </ul>
              </div>
            </div>
          </div>
          {footer_html(M4, 12)}
        </section>""",

        # SLIDE 13 — Failure Cases
        f"""
        <section class="slide">
          {header_html("Topic 7 · Error Analysis", "Failure-Case Analysis: False Positives & False Negatives")}
          <div class="content grid-split-46">
            <div class="img-panel">
              <img src="{img_uri('xai/fig14_failure_cases_fp_fn.png')}" />
              <div class="cap">Fig 14: Top 4 hardest False Positives (top) &amp; top 4 False Negatives across generators (bottom).</div>
            </div>
            <div class="col-stack" style="gap:0.12in;">
              <div class="kpi-row">
                <div class="kpi amber"><div class="kpi-val">215 FP (5.73%)</div><div class="kpi-lbl">Real flagged as Fake @ t=0.49<br>(Drops to 97 FP @ t=0.75)</div></div>
                <div class="kpi crimson"><div class="kpi-val">282 FN (7.52%)</div><div class="kpi-lbl">Fake missed as Real<br>93.3% from top 5 generators</div></div>
              </div>
              <table class="tbl compact xs">
                <thead><tr><th>Generator (FN Source)</th><th class="num">Missed</th><th class="num">FN Share</th><th>Primary Root Cause</th></tr></thead>
                <tbody>
                  <tr><td><span class="mono">stylegan3</span></td><td class="num">74 / 288</td><td class="num">26.2%</td><td>Alias-free synthesis removes grid artifacts</td></tr>
                  <tr><td><span class="mono">stylegan2</span></td><td class="num">59 / 288</td><td class="num">20.9%</td><td>Photorealistic skin pores &amp; lighting</td></tr>
                  <tr><td><span class="mono">mat</span> (Inpainting)</td><td class="num">54 / 289</td><td class="num">19.1%</td><td>Real camera pixels preserved outside mask</td></tr>
                  <tr><td><span class="mono">projected_gan</span></td><td class="num">43 / 288</td><td class="num">15.2%</td><td>Multi-scale feature matching</td></tr>
                  <tr><td><span class="mono">lama</span> (Inpainting)</td><td class="num">33 / 289</td><td class="num">11.7%</td><td>Localized mask edits look natural</td></tr>
                  <tr class="hl"><td><b>Other 8 Gens Combined</b></td><td class="num"><b>19 / 2,308</b></td><td class="num"><b>6.7%</b></td><td><b>99.18% combined detection rate</b></td></tr>
                </tbody>
              </table>
              <div class="card" style="flex:1;">
                <h3>Why Hard False Positives Occur &amp; Practical Mitigation</h3>
                <ul class="blist sm">
                  <li><b>FP Pattern:</b> Hardest real FPs (P_fake 0.977–0.986) show soft-focus blur, beauty smoothing, or studio lighting mimicking synthetic skin smoothness.</li>
                  <li><b>e-KYC Mitigation:</b> 3-tier decision routing sends uncertain scores (0.35–0.75) to Human Review and uses Strict t=0.75 (97.14% precision) for auto-rejection.</li>
                </ul>
              </div>
            </div>
          </div>
          {footer_html(M4, 13)}
        </section>""",

        # SLIDE 14 — Live App Demo
        f"""
        <section class="slide">
          {header_html("Topic 8 · Live Working Vision Application", "Deployed e-KYC App (Hugging Face Spaces + Streamlit)")}
          <div class="content col-stack" style="gap:0.10in;">
            <div class="dark-banner">
              <div><b>LIVE DEMO NOW:</b> &nbsp;{LIVE_URL} &nbsp;|&nbsp; <b>Local Backup:</b> <span class="mono">streamlit run 07_app/app.py</span></div>
              <div style="font-size:9.3pt;opacity:0.92;margin-top:2px;">Automated End-to-End UAT: <b>8 / 8 pytest PASS</b> &nbsp;·&nbsp; CPU Latency (incl. Grad-CAM + FFT): <b>203–347 ms</b> &nbsp;·&nbsp; Upload, Webcam &amp; Demo Gallery</div>
            </div>
            <div class="grid-2" style="height:2.52in;">
              <div class="img-panel">
                <img src="{img_uri('app/fig16_app_real_prediction.png')}" />
                <div class="cap" style="color:#0D7A5F;font-weight:700;">T01 Authentic Real Face: P(Fake)=0.14%, LOW RISK, 237.4 ms</div>
              </div>
              <div class="img-panel">
                <img src="{img_uri('app/fig17_app_fake_prediction_gradcam.png')}" />
                <div class="cap" style="color:#B42318;font-weight:700;">T03 Stable Diffusion Face: P(Fake)=99.80%, HIGH RISK, 281.2 ms</div>
              </div>
            </div>
            <div class="grid-split-62" style="flex:1;">
              <div class="img-panel"><img src="{img_uri('app/fig18_app_invalid_input_handling.png')}" /></div>
              <div class="callout teal">
                <div class="callout-title">In-Class Live Demo Walkthrough</div>
                <ul class="blist sm" style="margin-top:0.05in;">
                  <li><b>Step 1 (Real Face):</b> Authentic portrait &rarr; LOW RISK Approve + Grad-CAM.</li>
                  <li><b>Step 2 (AI Face):</b> Stable Diffusion / StyleGAN2 &rarr; HIGH RISK Flag.</li>
                  <li><b>Step 3 (Edge Cases):</b> Non-face landscape / .txt file &rarr; clean warning banner, zero crash.</li>
                  <li><b>Step 4 (Mode Switch):</b> Toggle Balanced (0.49) vs. Strict Banking (0.75) threshold.</li>
                </ul>
              </div>
            </div>
          </div>
          {footer_html(M5, 14)}
        </section>""",

        # SLIDE 15 — Benefits, Limitations & Improvements
        f"""
        <section class="slide">
          {header_html("Topic 9 · Industry Impact & Roadmap", "Industry Benefits, Validated Limitations & Future Improvements")}
          <div class="content grid-3">
            <div class="card top-accent">
              <div class="card-tag teal">INDUSTRY BENEFITS</div>
              <ul class="blist" style="margin-top:0.08in;">
                <li><b>Low-Friction Fraud Defense:</b> 97.14% precision at strict e-KYC threshold (t=0.75) flags 88% of synthetic portraits while keeping customer FPR at 2.59%.</li>
                <li><b>Cost-Effective CPU Deployment:</b> 70.4 ms model inference (203–347 ms E2E with Grad-CAM) runs on standard CPU servers without GPUs.</li>
                <li><b>Human-in-the-Loop Auditability:</b> 3-tier Risk Routing (Approve / Review / Reject) + Grad-CAM &amp; 2D FFT justify analyst decisions.</li>
                <li><b>Privacy by Design:</b> In-memory screening only; zero biometric face recognition and zero image retention.</li>
              </ul>
            </div>
            <div class="card top-accent">
              <div class="card-tag crimson">VALIDATED LIMITATIONS</div>
              <ul class="blist" style="margin-top:0.08in;">
                <li><b>Heavy Blur + JPEG Drop:</b> Simultaneous strong blur (r=0.8) &amp; JPEG q=60 reduces accuracy to 55.8% by erasing natural skin high-frequency detail.</li>
                <li><b>Unseen-Generator Generalization:</b> Holding out <span class="mono">stable_diffusion</span> + <span class="mono">stylegan3</span> drops test accuracy to 56.8% (AUC 0.617).</li>
                <li><b>Photorealistic &amp; Partial Edits:</b> StyleGAN3 (74.3%) and localized inpainting (MAT 81.3%) form the hardest false-negative cluster.</li>
                <li><b>Dataset Scope &amp; Bias:</b> Trained on 200&times;200 cropped faces (DS0001); real faces reflect FFHQ/CelebA-HQ demographics without formal subgroup audit.</li>
              </ul>
            </div>
            <div class="card top-accent">
              <div class="card-tag blue">FUTURE IMPROVEMENTS</div>
              <ul class="blist" style="margin-top:0.08in;">
                <li><b>Dual-Stream Fusion:</b> Fuse spatial ResNet/ConvNeXt features with explicit frequency/SRM noise residual branches for compression resilience.</li>
                <li><b>Cross-Dataset &amp; Continual Learning:</b> Evaluate on DiFF &amp; Synthbuster and schedule periodic fine-tuning as new diffusion models emerge.</li>
                <li><b>Demographic Fairness Audit:</b> Benchmark false-positive parity across age, gender, and race using FairFace prior to regulated rollout.</li>
                <li><b>Active Capture Quality Gate:</b> Enforce minimum Laplacian sharpness &amp; liveness checks at selfie capture to block blurred uploads.</li>
              </ul>
            </div>
          </div>
          {footer_html(M5, 15)}
        </section>""",

        # SLIDE 16 — Contributions & AI Usage Declaration
        f"""
        <section class="slide">
          {header_html("Topic 10 · Governance & Compliance", "Individual Team Member Contributions & AI Usage Declaration")}
          <div class="content col-stack" style="gap:0.14in;">
            <div class="grid-split-62" style="flex:1;">
              <div>
                <div class="subhead" style="margin-bottom:0.06in;">Verified Team Member Contributions (GROUP 08 — Total = 100%)</div>
                <table class="tbl compact xs">
                  <thead><tr><th style="width:8%">Role</th><th style="width:27%">Full Name &amp; Student ID</th><th>Verified Contributions</th><th class="num" style="width:9%">Share</th></tr></thead>
                  <tbody>
                    <tr><td><b>M1</b></td><td><b>Md Assaduzzaman</b><br><span class="mono">0242310005101233</span></td><td>Problem framing, DS0001 50k audit &amp; MIT license, leak-free 70/15/15 &amp; unseen-gen splits</td><td class="num">20%</td></tr>
                    <tr><td><b>M2</b></td><td><b>Khadijatul Kobra Keya</b><br><span class="mono">0242310005101223</span></td><td>Visual EDA (fig01–05, FFT &amp; blur stats), transforms/dataset pipeline, fig06 &amp; 7/7 pytest</td><td class="num">20%</td></tr>
                    <tr><td><b>M3</b></td><td><b>Mymuna Ibnat Priota</b><br><span class="mono">0242310005101804</span></td><td>4 vision models across 3 families (M1 RBF-SVM, M2 ResNet-50, M3 EffNet-B0, M4 ViT), table01 &amp; fig08</td><td class="num">20%</td></tr>
                    <tr><td><b>M4</b></td><td><b>Odito Al Nafiu</b><br><span class="mono">0242310005101253</span></td><td>OPT-1..3, ABL-1A/B, table02–05, 13-gen eval, latency, Grad-CAM &amp; FFT (fig09–15), error analysis</td><td class="num">20%</td></tr>
                    <tr><td><b>M5</b></td><td><b>Ishrat Jahan</b><br><span class="mono">0242310005101164</span></td><td>Streamlit &amp; Gradio e-KYC app, OpenCV face-crop, validator, 8/8 UAT (fig16–18) &amp; HF Spaces deploy</td><td class="num">20%</td></tr>
                    <tr class="hl"><td><b>Total</b></td><td><b>5 Students (Verified)</b></td><td><b>End-to-End Computer Vision Pipeline, Report &amp; Live Application</b></td><td class="num"><b>100%</b></td></tr>
                  </tbody>
                </table>
              </div>
              <div class="card top-accent">
                <div class="card-tag teal">AI USAGE DECLARATION (&lt; 25% POLICY)</div>
                <ul class="blist sm" style="margin-top:0.06in;">
                  <li><b>Estimated AI Assistance:</b> Strictly below 25% (<b>~15%</b> total substantive project work — logged in <span class="mono">01_management/ai_usage_log.md</span>).</li>
                  <li><b>AI Tools Used:</b> Gemini / Antigravity &amp; ChatGPT for syntax debugging, boilerplate scaffolding, and formatting review.</li>
                  <li><b>Affected Sections:</b> Blueprint templates, plotting boilerplate, layout formatting, and debugging OpenCV 5.x &amp; HF ZeroGPU compatibility.</li>
                  <li><b>100% Team-Owned Work:</b> All Kaggle GPU runs, dataset audits, model decisions, failure analysis, live HF Spaces deploy, and UAT validation were independently executed and verified by GROUP 08.</li>
                  <li><b>Integrity Statement:</b> Zero fabricated metrics or references — every value traces to committed JSON/CSV logs.</li>
                </ul>
              </div>
            </div>
            <div class="dark-banner" style="text-align:center;">
              <div style="font-size:12pt;font-weight:700;">Thank You — Questions &amp; Live Demo Q&amp;A</div>
              <div style="font-size:9.3pt;margin-top:3px;">GitHub: {REPO_URL} &nbsp;|&nbsp; Live App: {LIVE_URL}</div>
            </div>
          </div>
          {footer_html(ALL5, 16)}
        </section>""",
    ]

    css = """
    @page { size: 13.333in 7.5in; margin: 0; }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body { font-family: 'Segoe UI', Arial, sans-serif; color: #1E293B; background: #fff; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
    .slide { width: 13.333in; height: 7.5in; position: relative; background: #F8FAFC; page-break-after: always; overflow: hidden; display: flex; flex-direction: column; }
    .slide:last-child { page-break-after: auto; }

    /* Clean White Introduction / Title Slide */
    .hero-white { background: #FFFFFF; color: #1E293B; }
    .top-bar { height: 0.07in; background: #0F2942; width: 100%; position: relative; flex-shrink: 0; }
    .top-bar.tall { height: 0.10in; }
    .top-bar-accent { height: 100%; width: 3.2in; background: #0D7A5F; }
    .hero-inner { padding: 0.34in 0.58in 0.62in 0.58in; flex: 1; display: flex; flex-direction: column; gap: 0.14in; }
    .uni-eyebrow { font-size: 9.8pt; font-weight: 700; color: #0D7A5F; letter-spacing: 0.5px; }
    .hero-badge { display: inline-block; align-self: flex-start; background: #E6F4EF; border: 1px solid #0D7A5F; color: #0D7A5F; font-size: 9pt; font-weight: 700; padding: 0.06in 0.18in; border-radius: 5px; letter-spacing: 0.4px; }
    .hero-title { font-size: 33pt; font-weight: 700; line-height: 1.14; color: #0F2942; }
    .hero-sub { font-size: 11.2pt; color: #475569; }
    .hero-rule { height: 1.5px; background: #CBD5E1; width: 100%; }
    .hero-tbl { border-radius: 6px; overflow: hidden; }
    .hero-links { background: #F8FAFC; border: 1px solid #CBD5E1; border-left: 5px solid #0D7A5F; border-radius: 6px; padding: 0.11in 0.18in; font-size: 10pt; line-height: 1.55; color: #0F2942; margin-top: auto; }
    .link-val { color: #0D7A5F; font-weight: 600; }

    /* Full-width Clean Content Header (no Speaker pill!) */
    .slide-header { padding: 0.12in 0.50in 0.09in 0.50in; border-bottom: 1.2px solid #CBD5E1; flex-shrink: 0; }
    .kicker { font-size: 8.5pt; font-weight: 700; color: #0D7A5F; text-transform: uppercase; letter-spacing: 0.5px; }
    .slide-header h1 { font-size: 19.5pt; font-weight: 700; color: #0F2942; margin-top: 2px; }

    .content { flex: 1; padding: 0.14in 0.50in 0.56in 0.50in; display: flex; flex-direction: column; overflow: hidden; }
    .col-stack { display: flex; flex-direction: column; gap: 0.12in; height: 100%; min-height: 0; }
    .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 0.18in; min-height: 0; }
    .grid-3 { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 0.18in; min-height: 0; }
    .grid-split-46 { display: grid; grid-template-columns: 46% 54%; gap: 0.18in; min-height: 0; height: 100%; }
    .grid-split-52 { display: grid; grid-template-columns: 52% 48%; gap: 0.18in; min-height: 0; height: 100%; }
    .grid-split-55 { display: grid; grid-template-columns: 54% 46%; gap: 0.18in; min-height: 0; }
    .grid-split-60 { display: grid; grid-template-columns: 59% 41%; gap: 0.18in; min-height: 0; height: 100%; }
    .grid-split-62 { display: grid; grid-template-columns: 62% 38%; gap: 0.18in; min-height: 0; height: 100%; }
    .grid-split-68 { display: grid; grid-template-columns: 68% 32%; gap: 0.18in; min-height: 0; }

    .card { background: #fff; border: 1px solid #CBD5E1; border-radius: 7px; padding: 0.14in 0.18in; display: flex; flex-direction: column; min-height: 0; }
    .card h3 { font-size: 11.8pt; font-weight: 700; color: #0F2942; margin-bottom: 0.08in; }
    .border-teal { border-color: #0D7A5F; }
    .top-accent { padding-top: 0; overflow: hidden; }
    .card-tag { margin: 0 -0.18in 0.08in -0.18in; padding: 0.06in 0.16in; color: #fff; font-size: 8.6pt; font-weight: 700; letter-spacing: 0.4px; }
    .card-tag.navy { background: #0F2942; }
    .card-tag.teal { background: #0D7A5F; }
    .card-tag.blue { background: #1D4ED8; }
    .card-tag.crimson { background: #B42318; }

    .blist { list-style: none; display: flex; flex-direction: column; gap: 0.07in; font-size: 10.2pt; line-height: 1.32; }
    .blist.sm { font-size: 9.3pt; gap: 0.05in; line-height: 1.28; }
    .blist li { padding-left: 0.15in; position: relative; }
    .blist li::before { content: "▪"; position: absolute; left: 0; color: #0D7A5F; font-weight: 700; }

    .tbl { width: 100%; border-collapse: collapse; font-size: 9.4pt; background: #fff; border: 1px solid #CBD5E1; }
    .tbl.compact td, .tbl.compact th { padding: 0.065in 0.10in; }
    .tbl.xs { font-size: 8.5pt; }
    .tbl.xs td, .tbl.xs th { padding: 0.045in 0.07in; }
    .tbl thead th { background: #0F2942; color: #fff; font-weight: 700; text-align: left; }
    .tbl tbody tr:nth-child(even) { background: #F1F5F9; }
    .tbl tbody tr.hl { background: #E6F4EF; }
    .tbl td, .tbl th { border-bottom: 1px solid #E2E8F0; vertical-align: middle; }
    .num { text-align: right !important; }
    .mono { font-family: Consolas, monospace; font-size: 0.92em; }

    .subhead { font-size: 11.5pt; font-weight: 700; color: #0F2942; }
    .flow-row { display: flex; align-items: center; gap: 0.06in; margin-top: 0.08in; flex: 1; }
    .flow-card { flex: 1; background: #fff; border: 1px solid #CBD5E1; border-radius: 7px; overflow: hidden; height: 1.50in; display: flex; flex-direction: column; }
    .flow-hdr { color: #fff; font-size: 9.8pt; font-weight: 700; text-align: center; padding: 0.09in 0.06in; }
    .flow-hdr.navy { background: #0F2942; }
    .flow-hdr.navymid { background: #1E3A5F; }
    .flow-hdr.teal { background: #0D7A5F; }
    .flow-hdr.blue { background: #1D4ED8; }
    .flow-body { flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; font-size: 9.5pt; padding: 0.08in; line-height: 1.38; gap: 3px; }
    .arrow { font-size: 16pt; font-weight: 700; color: #0D7A5F; }

    .img-panel { background: #fff; border: 1px solid #CBD5E1; border-radius: 7px; padding: 0.08in; display: flex; flex-direction: column; align-items: center; justify-content: center; min-height: 0; overflow: hidden; }
    .img-panel img { max-width: 100%; max-height: 100%; object-fit: contain; flex: 1; min-height: 0; }
    .cap { font-size: 8.3pt; font-style: italic; color: #475569; text-align: center; margin-top: 0.05in; flex-shrink: 0; }

    .kpi-row { display: grid; grid-template-columns: 1fr 1fr; gap: 0.12in; }
    .kpi-row-3 { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 0.10in; }
    .kpi { background: #fff; border: 1px solid #CBD5E1; border-left: 5px solid #0D7A5F; border-radius: 6px; padding: 0.08in 0.12in; }
    .kpi.blue { border-left-color: #1D4ED8; }
    .kpi.navy { border-left-color: #0F2942; }
    .kpi.amber { border-left-color: #B45309; }
    .kpi.crimson { border-left-color: #B42318; }
    .kpi-val { font-size: 15.5pt; font-weight: 700; color: #0D7A5F; }
    .kpi.blue .kpi-val { color: #1D4ED8; }
    .kpi.navy .kpi-val { color: #0F2942; }
    .kpi.amber .kpi-val { color: #B45309; }
    .kpi.crimson .kpi-val { color: #B42318; }
    .kpi-lbl { font-size: 8.3pt; color: #475569; line-height: 1.25; margin-top: 2px; }

    .callout { border-radius: 7px; padding: 0.10in 0.14in; font-size: 9.3pt; line-height: 1.32; }
    .callout.amber { background: #FEF3C7; border: 1px solid #B45309; }
    .callout.amber .callout-title { color: #B45309; font-weight: 700; margin-bottom: 3px; }
    .callout.crimson { background: #FEECEC; border: 1px solid #B42318; }
    .callout.crimson .callout-title { color: #B42318; font-weight: 700; margin-bottom: 3px; }
    .callout.teal { background: #E6F4EF; border: 1px solid #0D7A5F; }
    .callout.teal .callout-title { color: #0D7A5F; font-weight: 700; margin-bottom: 3px; }

    .banner-note { font-size: 9pt; font-weight: 700; color: #1E3A5F; text-align: center; background: #EBF2FF; border: 1px solid #BFDBFE; border-radius: 5px; padding: 0.04in 0.10in; }
    .dark-banner { background: #0F2942; color: #fff; border-radius: 7px; padding: 0.10in 0.18in; font-size: 9.8pt; }

    /* Highlighted Per-Slide Presenter Footer */
    .footer { position: absolute; left: 0.50in; right: 0.50in; bottom: 0.10in; height: 0.42in; border-top: 1px solid #CBD5E1; display: flex; justify-content: space-between; align-items: center; padding-top: 0.05in; }
    .presenter-pill { display: inline-flex; align-items: center; gap: 0.10in; background: #E6F4EF; border: 1px solid #0D7A5F; border-left: 5px solid #0D7A5F; border-radius: 5px; padding: 0.045in 0.16in; }
    .p-name { font-size: 9.8pt; font-weight: 700; color: #0F2942; }
    .p-sep { font-size: 9.5pt; font-weight: 700; color: #0D7A5F; }
    .p-id { font-family: Consolas, monospace; font-size: 9.8pt; font-weight: 700; color: #0D7A5F; letter-spacing: 0.2px; }
    .p-id-sm { font-size: 8.8pt; font-weight: 600; color: #0D7A5F; }
    .pnum { font-size: 9.3pt; font-weight: 700; color: #475569; }
    """

    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><style>{css}</style></head>
<body>{''.join(slides)}</body></html>"""


def find_browser() -> str:
    for cand in (
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    ):
        if Path(cand).is_file():
            return cand
    raise FileNotFoundError("Chrome or Edge executable not found for headless PDF printing.")


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    OUT_HTML.write_text(build_html(), encoding="utf-8")

    browser = find_browser()
    cmd = [
        browser,
        "--headless=new",
        "--disable-gpu",
        "--allow-file-access-from-files",
        "--no-pdf-header-footer",
        f"--print-to-pdf={OUT_PDF.resolve()}",
        OUT_HTML.resolve().as_uri(),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if res.returncode != 0 or not OUT_PDF.is_file():
        print("STDERR:", res.stderr)
        raise RuntimeError(f"PDF print failed (rc={res.returncode})")

    OUT_HTML.unlink(missing_ok=True)

    doc = fitz.open(str(OUT_PDF))
    assert len(doc) == TOTAL, f"Expected {TOTAL} pages, got {len(doc)}!"
    # Verify NO "Speaker:" box remains anywhere & Slide 1 contains all 5 IDs
    for i, page in enumerate(doc, start=1):
        txt = page.get_text("text")
        assert "Speaker:" not in txt, f"PDF page {i} still contains 'Speaker:'!"
    p1_txt = doc[0].get_text("text")
    assert "Shahriar Shakil" in p1_txt, "Slide 1 missing Course Instructor!"
    p2_txt = doc[1].get_text("text")
    for m in TEAM:
        assert m[2] in p2_txt, f"Slide 2 missing ID {m[2]}!"
    doc.close()

    size_mb = OUT_PDF.stat().st_size / (1024 * 1024)
    print(f"[PASS] Generated {OUT_PDF} ({TOTAL} pages, {size_mb:.2f} MB) — White Title (Course & Instructor) + Team/Contents Slide verified!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
