"""Visual-First 20-Slide 16:9 PDF Presentation Deck for Classroom Projector (GROUP 08).

Matches GROUP08_CV_Presentation_Visual.pptx slide-for-slide:
- Minimal text, large projector-friendly typography (13-16pt body, 26-34pt hero KPIs)
- Maximum prominence for verified 300-DPI plots (fig01-fig18)
- Clean white Slide 1 (Title + DIU Course Info + Instructor Mr. Md. Shahriar Shakil)
- Separate Slide 2 (Team Roster & Visual Roadmap)
- Zero top-right "Speaker:" badge; highlighted per-slide Presenter Name & Full ID in footer
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import fitz

REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = REPO_ROOT / "09_presentation"
OUT_HTML = OUT_DIR / "_slides_visual_print.html"
OUT_PDF = OUT_DIR / "GROUP08_CV_Presentation_Visual.pdf"
FIG = REPO_ROOT / "06_evaluation/figures"

M1 = ("Md Assaduzzaman", "0242310005101233")
M2 = ("Khadijatul Kobra Keya", "0242310005101223")
M3 = ("Mymuna Ibnat Priota", "0242310005101804")
M4 = ("Odito Al Nafiu", "0242310005101253")
M5 = ("Ishrat Jahan", "0242310005101164")
ALL5 = ("GROUP 08 — All 5 Members", "Md Assaduzzaman · Keya · Priota · Nafiu · Ishrat")

LIVE_URL = "https://huggingface.co/spaces/isthisdeception/ekyc-ai-face-verification"
REPO_URL = "https://github.com/isthisdeception/computer-vission-course-work"
TOTAL = 20


def img_uri(rel: str) -> str:
    p = (FIG / rel).resolve()
    assert p.is_file(), f"Missing {p}"
    return p.as_uri()


def footer_html(presenter: tuple[str, str], num: int) -> str:
    name, sid = presenter
    if num < TOTAL:
        badge = f'<span class="p-name">{name}</span><span class="p-sep">|</span><span class="p-id">ID: {sid}</span>'
    else:
        badge = f'<span class="p-name">{name}</span><span class="p-sep">|</span><span class="p-id-sm">{sid}</span>'
    return f'<div class="footer"><div class="presenter-pill">{badge}</div><div class="pnum">GROUP 08 &nbsp;·&nbsp; {num} / {TOTAL}</div></div>'


def header_html(kicker: str, title: str) -> str:
    return f'<div class="top-bar"><div class="top-bar-accent"></div></div><div class="slide-header"><div class="kicker">{kicker}</div><h1>{title}</h1></div>'


def build_html() -> str:
    slides = [
        # 1: Pure White Cover
        f"""<section class="slide hero-white">
          <div class="top-bar tall"><div class="top-bar-accent" style="width:4.0in;"></div></div>
          <div class="hero-inner">
            <div class="uni-eyebrow">DAFFODIL INTERNATIONAL UNIVERSITY &nbsp;·&nbsp; DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING</div>
            <div class="hero-badge">FALL 2026 &nbsp;|&nbsp; COMPUTER VISION PROJECT &nbsp;|&nbsp; GROUP 08</div>
            <div class="hero-title">AI-Generated Face Detection for Digital Identity<br>Verification (e-KYC) and Fraud Prevention</div>
            <div class="hero-sub">Domain: <b>Cybersecurity (e-KYC Fraud Defense)</b> &nbsp;·&nbsp; Dataset: <b>DS0001 ArtiFact 50k</b> (13 Generators, MIT License)</div>
            <div class="hero-rule"></div>
            <div class="grid-2" style="flex:1;margin-top:0.06in;">
              <div class="card top-accent" style="background:#F8FAFC;">
                <div class="card-tag navy">COURSE INFORMATION</div>
                <ul class="blist lg" style="margin-top:0.12in;">
                  <li><b>Course:</b> Computer Vision (Fall 2026)</li>
                  <li><b>Group:</b> GROUP 08 (5 Students)</li>
                  <li><b>Department:</b> Computer Science and Engineering</li>
                  <li><b>Faculty:</b> Science and Information Technology</li>
                  <li><b>University:</b> Daffodil International University</li>
                </ul>
              </div>
              <div class="card top-accent border-teal" style="background:#F8FAFC;">
                <div class="card-tag teal">COURSE INSTRUCTOR</div>
                <div style="margin-top:0.12in;">
                  <div style="font-size:19pt;font-weight:700;color:#0F2942;">Mr. Md. Shahriar Shakil</div>
                  <div style="font-size:12.5pt;font-weight:700;color:#0D7A5F;margin-top:3px;margin-bottom:0.14in;">Lecturer (Senior Scale)</div>
                </div>
                <ul class="blist lg">
                  <li><b>Department:</b> Computer Science and Engineering</li>
                  <li><b>Faculty:</b> Science and Information Technology</li>
                  <li><b>Institution:</b> Daffodil International University</li>
                  <li><b>Email:</b> <span class="mono">shakil.cse@diu.edu.bd</span></li>
                </ul>
              </div>
            </div>
          </div>
          {footer_html(M1, 1)}
        </section>""",

        # 2: Team & Flow
        f"""<section class="slide">
          {header_html("Topic 1 · Team & Roadmap", "GROUP 08 Team Members & Presentation Flow")}
          <div class="content col-stack" style="gap:0.18in;">
            <table class="tbl lg">
              <thead><tr><th style="width:6%">Role</th><th style="width:22%">Student Full Name</th><th style="width:19%">Full Student ID</th><th>Key Ownership</th><th class="num" style="width:14%">Slides</th></tr></thead>
              <tbody>
                <tr><td><b>M1</b></td><td><b>Md Assaduzzaman</b></td><td class="mono">0242310005101233</td><td>Problem, DS0001 Audit &amp; Leak-Free Splits</td><td class="num"><b>1–5</b></td></tr>
                <tr><td><b>M2</b></td><td><b>Khadijatul Kobra Keya</b></td><td class="mono">0242310005101223</td><td>Visual EDA, FFT Analysis &amp; Augmentation</td><td class="num"><b>6–8</b></td></tr>
                <tr><td><b>M3</b></td><td><b>Mymuna Ibnat Priota</b></td><td class="mono">0242310005101804</td><td>4 Vision Models (3 Families) &amp; Baselines</td><td class="num"><b>9–10</b></td></tr>
                <tr><td><b>M4</b></td><td><b>Odito Al Nafiu</b></td><td class="mono">0242310005101253</td><td>OPT-1..3, Ablations, Grad-CAM &amp; Errors</td><td class="num"><b>11–17</b></td></tr>
                <tr><td><b>M5</b></td><td><b>Ishrat Jahan</b></td><td class="mono">0242310005101164</td><td>Live HF Spaces App, UAT &amp; Industry Impact</td><td class="num"><b>18–19 (20: All)</b></td></tr>
              </tbody>
            </table>
            <div class="flow-row" style="gap:0.14in;">
              <div class="flow-card sm-h"><div class="flow-hdr navy">01 · Problem &amp; Data</div><div class="flow-body big-sl">Slides 3–5</div></div>
              <div class="flow-card sm-h"><div class="flow-hdr navymid">02 · EDA &amp; Aug</div><div class="flow-body big-sl">Slides 6–8</div></div>
              <div class="flow-card sm-h"><div class="flow-hdr teal">03 · 4 CV Models</div><div class="flow-body big-sl">Slides 9–10</div></div>
              <div class="flow-card sm-h"><div class="flow-hdr blue">04 · Opt &amp; XAI</div><div class="flow-body big-sl">Slides 11–17</div></div>
              <div class="flow-card sm-h"><div class="flow-hdr teal">05 · Live Demo</div><div class="flow-body big-sl">Slides 18–20</div></div>
            </div>
            <div class="links-card">
              <div><b>Live App:</b> &nbsp;<span class="link-val">{LIVE_URL}</span></div>
              <div><b>GitHub:</b> &nbsp;&nbsp;&nbsp;<span class="link-val">{REPO_URL}</span></div>
            </div>
          </div>
          {footer_html(M1, 2)}
        </section>""",

        # 3: Industry Problem
        f"""<section class="slide">
          {header_html("Topic 2 · Cybersecurity Problem", "Why Synthetic Faces Break Modern e-KYC Onboarding")}
          <div class="content col-stack" style="gap:0.24in;">
            <div class="grid-3" style="height:1.72in;">
              <div class="hero-stat crimson"><div class="hs-val">13 Generators</div><div class="hs-sub">GANs, Diffusion, Transformers &amp; Neural Inpainting Threats</div></div>
              <div class="hero-stat amber"><div class="hs-val">~50% Chance</div><div class="hs-sub">Human Reviewers Fail on Photorealistic Synthetic Faces</div></div>
              <div class="hero-stat navy"><div class="hs-val">0 EXIF Left</div><div class="hs-sub">Uploads Strip Metadata &amp; Compress Away Naive Cues</div></div>
            </div>
            <div class="card" style="flex:1;justify-content:center;padding:0.28in 0.36in;">
              <ul class="blist xl">
                <li><b>High-Stakes Impact:</b> Synthetic identities enable fake bank accounts, loan defaults, and phishing.</li>
                <li><b>Intended Users:</b> e-KYC fraud analysts, fintech onboarding teams, and compliance auditors.</li>
                <li><b>Our Goal:</b> Build a fast, calibrated, explainable CV screener with low false positives.</li>
                <li><b>Beyond Black-Box:</b> Pair every verdict with Grad-CAM &amp; 2D FFT visual proof for analysts.</li>
              </ul>
            </div>
          </div>
          {footer_html(M1, 3)}
        </section>""",

        # 4: Architecture & KPIs
        f"""<section class="slide">
          {header_html("Topic 2 · Proposed Vision Solution", "End-to-End Architecture & Verified Industry KPIs")}
          <div class="content col-stack" style="gap:0.24in;">
            <div class="flow-row" style="height:2.20in;">
              <div class="flow-card"><div class="flow-hdr navy">1. Validator</div><div class="flow-body">Blocks bad files<br>&amp; corrupt bytes</div></div>
              <div class="arrow">&rarr;</div>
              <div class="flow-card"><div class="flow-hdr navymid">2. Face Crop</div><div class="flow-body">OpenCV +25%<br>Rejects non-face</div></div>
              <div class="arrow">&rarr;</div>
              <div class="flow-card"><div class="flow-hdr teal">3. ResNet-50</div><div class="flow-body">224&times;224 RGB<br>13-Gen Trained</div></div>
              <div class="arrow">&rarr;</div>
              <div class="flow-card"><div class="flow-hdr blue">4. Calibration</div><div class="flow-body">3 Risk Tiers<br>t=0.49 / t=0.75</div></div>
              <div class="arrow">&rarr;</div>
              <div class="flow-card"><div class="flow-hdr teal">5. XAI Proof</div><div class="flow-body">Grad-CAM +<br>2D FFT Map</div></div>
            </div>
            <div class="subhead-lg">Verified System KPIs (Canonical Test n = 7,500 &amp; Local CPU UAT)</div>
            <div class="grid-4" style="flex:1;">
              <div class="hero-stat teal"><div class="hs-val">93.75%</div><div class="hs-sub">Peak Clean Accuracy<br>0.9810 ROC-AUC (OPT-1)</div></div>
              <div class="hero-stat blue"><div class="hs-val">97.14%</div><div class="hs-sub">Strict Banking Precision<br>Only 2.59% FPR (t=0.75)</div></div>
              <div class="hero-stat navy"><div class="hs-val">70.4 ms</div><div class="hs-sub">CPU Model Latency<br>203–347 ms End-to-End</div></div>
              <div class="hero-stat teal"><div class="hs-val">8 / 8 PASS</div><div class="hs-sub">Automated App UAT<br>Live on HF Spaces</div></div>
            </div>
          </div>
          {footer_html(M1, 4)}
        </section>""",

        # 5: Dataset Gallery
        f"""<section class="slide">
          {header_html("Topic 3 · Dataset & Annotations", "DS0001: ArtiFact Face Subset (50,000 Images, MIT License)")}
          <div class="content grid-split-56">
            <div class="img-panel"><img src="{img_uri('eda/fig02_sample_grid_real_vs_fake.png')}" /></div>
            <div class="col-stack" style="gap:0.16in;">
              <div class="hero-stat teal"><div class="hs-val">50,000 Faces</div><div class="hs-sub">25,000 Real / 25,000 Fake &nbsp;·&nbsp; 200&times;200 RGB JPEG</div></div>
              <div class="hero-stat blue"><div class="hs-val">13 Generators</div><div class="hs-sub">GANs · Diffusion · Transformers · Inpainting · 3D</div></div>
              <div class="hero-stat navy"><div class="hs-val">0 Corrupt / 0 Dup</div><div class="hs-sub">MIT License (Rahman et al., ICIP 2023) · Verified</div></div>
              <div class="callout-lg amber" style="flex:1;">
                <div class="co-title">Key Deployment Insight</div>
                <div>DS0001 uses tightly cropped faces &rarr; our live app adds automatic OpenCV face detection + 25% cropping.</div>
              </div>
            </div>
          </div>
          {footer_html(M1, 5)}
        </section>""",

        # 6: Class Balance & Splits (Full-Width Plot)
        f"""<section class="slide">
          {header_html("Topic 3 & 4 · Class Balance & Leak-Free Splits", "Exact 50/50 Balance Across 13 Generators & 70/15/15 Splits")}
          <div class="content col-stack" style="gap:0.16in;">
            <div class="img-panel" style="flex:1;"><img src="{img_uri('eda/fig01_class_generator_distribution.png')}" /></div>
            <div class="grid-3" style="height:1.25in;">
              <div class="hero-stat sm teal"><div class="hs-val">35k / 7.5k / 7.5k</div><div class="hs-sub">Stratified Train / Val / Test Split</div></div>
              <div class="hero-stat sm blue"><div class="hs-val">0 Leakage</div><div class="hs-sub">Verified 0 MD5 &amp; Path Overlap</div></div>
              <div class="hero-stat sm navy"><div class="hs-val">1,923 / Gen</div><div class="hs-sub">Uniform Synthetic Representation</div></div>
            </div>
          </div>
          {footer_html(M2, 6)}
        </section>""",

        # 7: Environmental Diversity & Pixel/Blur Stats
        f"""<section class="slide">
          {header_html("Topic 3 · Visual Quality & Diversity", "Lighting, Blur Diversity & 1.84× Texture Sharpness Gap")}
          <div class="content col-stack" style="gap:0.14in;">
            <div class="grid-2" style="flex:1;">
              <div class="img-panel"><img src="{img_uri('eda/fig03_environmental_variations.png')}" /></div>
              <div class="img-panel"><img src="{img_uri('eda/fig04_pixel_brightness_blur_stats.png')}" /></div>
            </div>
            <div class="highlight-strip">Key Finding (n = 4,000): &nbsp;Brightness is identical (0.458 vs 0.449), but <b>Real faces are 1.84&times; sharper</b> (Laplacian var 0.0085 vs 0.0046)!</div>
          </div>
          {footer_html(M2, 7)}
        </section>""",

        # 8: Spectral Forensics & Augmentation
        f"""<section class="slide">
          {header_html("Topic 4 · Frequency Forensics & Augmentation", "Divergent 2D FFT Signatures & Training-Only Augmentation")}
          <div class="content col-stack" style="gap:0.10in;">
            <div class="img-panel" style="height:2.56in;"><img src="{img_uri('eda/fig05_average_fft_spectrum.png')}" /></div>
            <div class="highlight-strip sm">High-Freq FFT Tail (r=70–99): &nbsp;<b>Real 1.49</b> &nbsp;|&nbsp; <b>StyleGAN2 1.39</b> &nbsp;|&nbsp; <b>Stable Diffusion 1.78</b> &nbsp;(opposite spectral roll-offs!)</div>
            <div class="img-panel" style="flex:1;"><img src="{img_uri('eda/fig06_augmentation_preview.png')}" /></div>
          </div>
          {footer_html(M2, 8)}
        </section>""",

        # 9: 4 Models Across 3 Families
        f"""<section class="slide">
          {header_html("Topic 5 · Vision Architectures", "Four Models Spanning Three Distinct Vision Families")}
          <div class="content col-stack" style="gap:0.16in;">
            <div class="grid-3" style="height:2.55in;">
              <div class="card top-accent">
                <div class="card-tag navy">FAMILY 1 · TRADITIONAL CV</div>
                <h3>M1: Handcrafted RBF-SVM</h3>
                <ul class="blist lg">
                  <li>46 FFT + LBP + Color features</li>
                  <li>Zero pre-trained weights</li>
                  <li>18.9 ms CPU baseline</li>
                </ul>
              </div>
              <div class="card top-accent">
                <div class="card-tag teal">FAMILY 2 · CNNs</div>
                <h3>M2 ResNet-50 &amp; M3 EffNet-B0</h3>
                <ul class="blist lg">
                  <li>M2a Frozen vs M2b Fine-Tuned</li>
                  <li>ResNet-50: 23.5M (89.7 MB)</li>
                  <li>EffNet-B0: 4.0M (15.3 MB)</li>
                </ul>
              </div>
              <div class="card top-accent">
                <div class="card-tag blue">FAMILY 3 · TRANSFORMER</div>
                <h3>M4: ViT-B/16</h3>
                <ul class="blist lg">
                  <li>Global 16&times;16 self-attention</li>
                  <li>85.8M params (327.3 MB)</li>
                  <li>Tests global vs local cues</li>
                </ul>
              </div>
            </div>
            <div class="grid-split-62" style="flex:1;">
              <div class="img-panel"><img src="{img_uri('models/fig07_m1_feature_importance.png')}" /></div>
              <div class="card border-teal" style="justify-content:center;">
                <h3 style="color:#0D7A5F;font-size:15pt;">Fair Training Protocol</h3>
                <ul class="blist lg">
                  <li>Same 7,500 canonical test set</li>
                  <li>Checkpoints picked by Val F1</li>
                  <li>SEED=42 · AMP on Kaggle T4</li>
                </ul>
              </div>
            </div>
          </div>
          {footer_html(M3, 9)}
        </section>""",

        # 10: Baseline Benchmark
        f"""<section class="slide">
          {header_html("Topic 6 · Baseline Results", "ResNet-50 Fine-Tuned Wins Accuracy, F1, AUC & Speed")}
          <div class="content col-stack" style="gap:0.14in;">
            <table class="tbl lg">
              <thead><tr><th>ID</th><th>Model</th><th>Family</th><th class="num">Size</th><th class="num">Test Acc</th><th class="num">Test F1</th><th class="num">ROC-AUC</th><th class="num">Latency</th></tr></thead>
              <tbody>
                <tr><td><b>M1</b></td><td>RBF-SVM (FFT+LBP)</td><td>Traditional CV</td><td class="num">—</td><td class="num">74.39%</td><td class="num">0.7320</td><td class="num">0.8177</td><td class="num">18.9 ms (CPU)</td></tr>
                <tr><td><b>M2a</b></td><td>ResNet-50 (Frozen)</td><td>Classic CNN</td><td class="num">89.7 MB</td><td class="num">76.97%</td><td class="num">0.7702</td><td class="num">0.8499</td><td class="num">—</td></tr>
                <tr class="hl"><td><b>M2b</b></td><td><b>ResNet-50 (Fine-Tuned)</b></td><td>Classic CNN</td><td class="num">89.7 MB</td><td class="num"><b>91.31%</b></td><td class="num"><b>0.9134</b></td><td class="num"><b>0.9726</b></td><td class="num"><b>6.30 ms</b></td></tr>
                <tr><td><b>M3</b></td><td>EfficientNet-B0</td><td>Light CNN</td><td class="num">15.3 MB</td><td class="num">89.27%</td><td class="num">0.8896</td><td class="num">0.9595</td><td class="num">7.95 ms</td></tr>
                <tr><td><b>M4</b></td><td>ViT-B/16</td><td>Transformer</td><td class="num">327.3 MB</td><td class="num">90.76%</td><td class="num">0.9058</td><td class="num">0.9695</td><td class="num">18.25 ms</td></tr>
              </tbody>
            </table>
            <div class="grid-split-70" style="flex:1;">
              <div class="img-panel"><img src="{img_uri('models/fig08_baseline_model_comparison.png')}" /></div>
              <div class="col-stack" style="gap:0.14in;">
                <div class="hero-stat teal" style="flex:1;"><div class="hs-val">+14.3% F1</div><div class="hs-sub">Fine-Tuning Jump Over<br>Frozen ImageNet Probe</div></div>
                <div class="hero-stat blue" style="flex:1;"><div class="hs-val">2.9&times; Faster</div><div class="hs-sub">Than ViT-B/16 &amp; 3.6&times;<br>Smaller Model Size</div></div>
              </div>
            </div>
          </div>
          {footer_html(M3, 10)}
        </section>""",

        # 11: OPT-1 & OPT-2
        f"""<section class="slide">
          {header_html("Topic 5 & 6 · Optimizations 1 & 2", "OPT-1 (AdamW + Cosine LR) & OPT-2 (Degradation Robustness)")}
          <div class="content grid-split-58">
            <div class="img-panel"><img src="{img_uri('models/fig09_robustness_before_after.png')}" /></div>
            <div class="col-stack" style="gap:0.16in;">
              <div class="hero-stat teal"><div class="hs-val">91.3% &rarr; 93.8%</div><div class="hs-sub">OPT-1: AdamW + CosineLR + LS &nbsp;·&nbsp; <b>AUC 0.9810</b></div></div>
              <div class="hero-stat crimson"><div class="hs-val">55.8% Degraded</div><div class="hs-sub">OPT-2: Heavy Blur + JPEG q=60 Drops Both Models</div></div>
              <div class="card" style="flex:1;justify-content:center;">
                <h3>Why Heavy Blur Hurts Real Faces</h3>
                <ul class="blist lg">
                  <li>Strong blur erases real skin pores.</li>
                  <li>Blurred reals mimic smooth AI faces.</li>
                  <li>Motivates capture sharpness gates.</li>
                </ul>
              </div>
            </div>
          </div>
          {footer_html(M4, 11)}
        </section>""",

        # 12: OPT-3 Threshold Calibration
        f"""<section class="slide">
          {header_html("Topic 5 & 6 · Optimization 3", "Validation-Calibrated e-KYC Thresholds (Zero Test Leakage)")}
          <div class="content col-stack" style="gap:0.16in;">
            <div class="img-panel" style="flex:1;"><img src="{img_uri('models/fig10_threshold_pr_roc_curve.png')}" /></div>
            <div class="grid-2" style="height:1.38in;">
              <div class="hero-stat sm teal"><div class="hs-val">Balanced Mode (t = 0.49)</div><div class="hs-sub">Test Acc <b>93.37%</b> &nbsp;·&nbsp; F1 <b>0.9331</b> &nbsp;·&nbsp; Recall <b>92.48%</b></div></div>
              <div class="hero-stat sm blue"><div class="hs-val">Strict Banking (t = 0.75)</div><div class="hs-sub">Precision <b>97.14%</b> &nbsp;·&nbsp; Only <b>2.59% FPR</b> (97 / 3,750)</div></div>
            </div>
          </div>
          {footer_html(M4, 12)}
        </section>""",

        # 13: Ablations & Confusion Matrices
        f"""<section class="slide">
          {header_html("Topic 6 · Ablation & Confusion Matrices", "Unseen-Generator Gap, Error Reduction & Hardware Speed")}
          <div class="content grid-split-60">
            <div class="img-panel">
              <img src="{img_uri('eval/fig11_confusion_matrices.png')}" />
              <div class="cap-lg">74% Fewer Errors vs. Traditional CV Baseline (1,921 &rarr; 497 / 7,500)</div>
            </div>
            <div class="col-stack" style="gap:0.16in;">
              <div class="hero-stat crimson"><div class="hs-val">94.3% &rarr; 56.8%</div><div class="hs-sub">ABL-1B Unseen-Gen Hold-Out<br>Unseen SD 8.7% · StyleGAN3 28.2%</div></div>
              <div class="hero-stat teal"><div class="hs-val">6.17 ms / img</div><div class="hs-sub">Kaggle T4 GPU (~162 FPS)</div></div>
              <div class="hero-stat blue"><div class="hs-val">70.38 ms / img</div><div class="hs-sub">Standard CPU (~14.2 FPS)</div></div>
              <div class="callout-lg navy" style="flex:1;display:flex;align-items:center;">
                <div><b>Takeaway:</b> Continual retraining is vital as new generators emerge.</div>
              </div>
            </div>
          </div>
          {footer_html(M4, 13)}
        </section>""",

        # 14: Per-Generator Breakdown
        f"""<section class="slide">
          {header_html("Topic 6 & 7 · Per-Generator Generalization", "Detection Rate Across All 13 Synthetic Generators")}
          <div class="content grid-split-66">
            <div class="img-panel"><img src="{img_uri('eval/fig12_per_generator_performance.png')}" /></div>
            <div class="col-stack" style="gap:0.18in;">
              <div class="hero-stat teal" style="flex:1;"><div class="hs-val">98% – 100%</div><div class="hs-sub">Top 8 Generators Caught<br>CIPS, StarGAN, SD, SFHQ...</div></div>
              <div class="hero-stat blue" style="flex:1;"><div class="hs-val">94.27% Real</div><div class="hs-sub">Authentic Specificity @ t=0.49<br>(97.41% @ Strict t=0.75)</div></div>
              <div class="hero-stat crimson" style="flex:1;"><div class="hs-val">74% – 81%</div><div class="hs-sub">Hardest: StyleGAN3, StyleGAN2<br>&amp; MAT Partial Inpainting</div></div>
            </div>
          </div>
          {footer_html(M4, 14)}
        </section>""",

        # 15: Grad-CAM Explainability
        f"""<section class="slide">
          {header_html("Topic 7 · Spatial Explainability (Grad-CAM)", "Grad-CAM Highlights Facial Artifacts, Not Background")}
          <div class="content grid-split-62">
            <div class="img-panel"><img src="{img_uri('xai/fig13_gradcam_correct_predictions.png')}" /></div>
            <div class="card border-teal" style="justify-content:center;padding:0.24in 0.28in;">
              <h3 style="color:#0D7A5F;font-size:17pt;margin-bottom:0.16in;">What ResNet-50 Sees</h3>
              <ul class="blist xl" style="gap:0.16in;">
                <li><b>Eye Reflections:</b> Asymmetric specular highlights.</li>
                <li><b>Skin Micro-Texture:</b> Cheeks, forehead &amp; smoothness.</li>
                <li><b>Hairline Boundaries:</b> Synthetic blending edges.</li>
                <li><b>Analyst Trust:</b> Instant visual proof from <span class="mono">layer4[-1]</span>.</li>
              </ul>
            </div>
          </div>
          {footer_html(M4, 15)}
        </section>""",

        # 16: 2D FFT Explainability
        f"""<section class="slide">
          {header_html("Topic 7 · Frequency Explainability (2D FFT)", "Spatial Faces Paired with 2D FFT Log-Magnitude Spectra")}
          <div class="content col-stack" style="gap:0.16in;">
            <div class="img-panel" style="flex:1;"><img src="{img_uri('xai/fig15_fft_real_vs_fake_cases.png')}" /></div>
            <div class="grid-2" style="height:1.30in;">
              <div class="hero-stat sm blue"><div class="hs-val">GANs (StyleGAN2)</div><div class="hs-sub">Distinct periodic &amp; spectral roll-off cues</div></div>
              <div class="hero-stat sm teal"><div class="hs-val">Diffusion &amp; Transformers</div><div class="hs-sub">Elevated high-frequency spectral energy</div></div>
            </div>
          </div>
          {footer_html(M4, 16)}
        </section>""",

        # 17: Failure Cases
        f"""<section class="slide">
          {header_html("Topic 7 · Failure-Case Analysis", "Error Taxonomy: 215 False Positives & 282 False Negatives")}
          <div class="content grid-split-56">
            <div class="img-panel"><img src="{img_uri('xai/fig14_failure_cases_fp_fn.png')}" /></div>
            <div class="col-stack" style="gap:0.14in;">
              <div class="hero-stat sm amber"><div class="hs-val">215 FP (5.7%)</div><div class="hs-sub">Real portraits with heavy blur / beauty filters</div></div>
              <div class="hero-stat sm crimson"><div class="hs-val">282 FN (7.5%)</div><div class="hs-sub">93.3% come from top 5 photorealistic generators</div></div>
              <table class="tbl lg" style="flex:1;">
                <thead><tr><th>Hardest FN Generator</th><th class="num">Missed</th><th class="num">Share</th></tr></thead>
                <tbody>
                  <tr><td><span class="mono">stylegan3</span></td><td class="num">74 / 288</td><td class="num">26.2%</td></tr>
                  <tr><td><span class="mono">stylegan2</span></td><td class="num">59 / 288</td><td class="num">20.9%</td></tr>
                  <tr><td><span class="mono">mat</span> (Inpainting)</td><td class="num">54 / 289</td><td class="num">19.1%</td></tr>
                  <tr><td><span class="mono">projected_gan</span> + <span class="mono">lama</span></td><td class="num">76 / 577</td><td class="num">26.9%</td></tr>
                  <tr class="hl"><td><b>Other 8 Gens Combined</b></td><td class="num"><b>19 / 2,308</b></td><td class="num"><b>6.7%</b></td></tr>
                </tbody>
              </table>
            </div>
          </div>
          {footer_html(M4, 17)}
        </section>""",

        # 18: Live App Demo (Stacked Wide Strips + Verdict Cards)
        f"""<section class="slide">
          {header_html("Topic 8 · Live Working Vision Application", "Live e-KYC Demo: Real Approval vs. AI Fraud Detection")}
          <div class="content col-stack" style="gap:0.14in;">
            <div class="dark-banner-lg">LIVE DEMO: &nbsp;{LIVE_URL} &nbsp;|&nbsp; Local Backup: <span class="mono">streamlit run 07_app/app.py</span></div>
            <div class="grid-split-70" style="flex:1;">
              <div class="img-panel"><img src="{img_uri('app/fig16_app_real_prediction.png')}" /></div>
              <div class="hero-stat teal"><div class="hs-val">0.14% Fake</div><div class="hs-sub"><b>Authentic Real Face (T01)</b><br>LOW RISK · Auto-Approve<br>237 ms End-to-End CPU</div></div>
            </div>
            <div class="grid-split-70" style="flex:1;">
              <div class="img-panel"><img src="{img_uri('app/fig17_app_fake_prediction_gradcam.png')}" /></div>
              <div class="hero-stat crimson"><div class="hs-val">99.80% Fake</div><div class="hs-sub"><b>Stable Diffusion (T03)</b><br>HIGH RISK · Flag &amp; Reject<br>281 ms + Grad-CAM &amp; FFT</div></div>
            </div>
          </div>
          {footer_html(M5, 18)}
        </section>""",

        # 19: Edge Cases & Industry Roadmap
        f"""<section class="slide">
          {header_html("Topic 8 & 9 · App Safety & Industry Roadmap", "Invalid Input Handling, Industry Value & Next Steps")}
          <div class="content col-stack" style="gap:0.16in;">
            <div class="img-panel" style="height:2.72in;"><img src="{img_uri('app/fig18_app_invalid_input_handling.png')}" /></div>
            <div class="grid-3" style="flex:1;">
              <div class="card top-accent">
                <div class="card-tag teal">INDUSTRY BENEFITS</div>
                <ul class="blist lg" style="margin-top:0.10in;">
                  <li>97.14% strict e-KYC precision</li>
                  <li>70 ms CPU (no GPU needed)</li>
                  <li>Grad-CAM + FFT audit trail</li>
                </ul>
              </div>
              <div class="card top-accent">
                <div class="card-tag crimson">HONEST LIMITATIONS</div>
                <ul class="blist lg" style="margin-top:0.10in;">
                  <li>Heavy blur+JPEG drop (55.8%)</li>
                  <li>Unseen-gen gap (56.8%)</li>
                  <li>StyleGAN3 / MAT hardest</li>
                </ul>
              </div>
              <div class="card top-accent">
                <div class="card-tag blue">FUTURE WORK</div>
                <ul class="blist lg" style="margin-top:0.10in;">
                  <li>Spatial + Frequency fusion</li>
                  <li>FairFace demographic audit</li>
                  <li>Capture sharpness gate</li>
                </ul>
              </div>
            </div>
          </div>
          {footer_html(M5, 19)}
        </section>""",

        # 20: Contributions & AI Declaration
        f"""<section class="slide">
          {header_html("Topic 10 · Governance & Compliance", "Individual Contributions & AI Usage Declaration (< 25%)")}
          <div class="content col-stack" style="gap:0.16in;">
            <div class="grid-split-62" style="flex:1;">
              <table class="tbl md">
                <thead><tr><th style="width:9%">Role</th><th style="width:30%">Name &amp; Full ID</th><th>Key Verified Deliverables</th><th class="num" style="width:10%">Share</th></tr></thead>
                <tbody>
                  <tr><td><b>M1</b></td><td><b>Md Assaduzzaman</b><br><span class="mono">0242310005101233</span></td><td>Problem, DS0001 audit, MIT license &amp; splits</td><td class="num">20%</td></tr>
                  <tr><td><b>M2</b></td><td><b>Khadijatul Kobra Keya</b><br><span class="mono">0242310005101223</span></td><td>Visual EDA (fig01–06), FFT &amp; augmentation</td><td class="num">20%</td></tr>
                  <tr><td><b>M3</b></td><td><b>Mymuna Ibnat Priota</b><br><span class="mono">0242310005101804</span></td><td>4 models (3 families), table01 &amp; fig08</td><td class="num">20%</td></tr>
                  <tr><td><b>M4</b></td><td><b>Odito Al Nafiu</b><br><span class="mono">0242310005101253</span></td><td>OPT-1..3, ablations, Grad-CAM &amp; errors</td><td class="num">20%</td></tr>
                  <tr><td><b>M5</b></td><td><b>Ishrat Jahan</b><br><span class="mono">0242310005101164</span></td><td>Streamlit/Gradio app, 8/8 UAT &amp; HF deploy</td><td class="num">20%</td></tr>
                  <tr class="hl"><td><b>Total</b></td><td><b>GROUP 08 (5 Students)</b></td><td><b>End-to-End CV Pipeline &amp; Live App</b></td><td class="num"><b>100%</b></td></tr>
                </tbody>
              </table>
              <div class="card top-accent border-teal">
                <div class="card-tag teal">AI USAGE DECLARATION (&lt; 25%)</div>
                <ul class="blist lg" style="margin-top:0.10in;">
                  <li><b>Share:</b> ~15% (strictly &lt; 25% cap).</li>
                  <li><b>Tools:</b> Gemini / Antigravity &amp; ChatGPT.</li>
                  <li><b>Scope:</b> Scaffolding, syntax debugging &amp; formatting.</li>
                  <li><b>Team-Owned:</b> All Kaggle runs, analysis, deploy &amp; UAT verified by GROUP 08.</li>
                </ul>
              </div>
            </div>
            <div class="dark-banner-lg">
              <div style="font-size:14pt;">Thank You — Questions &amp; Live Demo</div>
              <div style="font-size:10.5pt;font-weight:400;margin-top:3px;">{LIVE_URL} &nbsp;|&nbsp; {REPO_URL}</div>
            </div>
          </div>
          {footer_html(ALL5, 20)}
        </section>""",
    ]

    css = """
    @page { size: 13.333in 7.5in; margin: 0; }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body { font-family: 'Segoe UI', Arial, sans-serif; color: #1E293B; background: #fff; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
    .slide { width: 13.333in; height: 7.5in; position: relative; background: #F8FAFC; page-break-after: always; overflow: hidden; display: flex; flex-direction: column; }
    .slide:last-child { page-break-after: auto; }
    .hero-white { background: #FFFFFF; }

    .top-bar { height: 0.08in; background: #0F2942; width: 100%; flex-shrink: 0; }
    .top-bar.tall { height: 0.11in; }
    .top-bar-accent { height: 100%; width: 3.6in; background: #0D7A5F; }
    .hero-inner { padding: 0.34in 0.58in 0.64in 0.58in; flex: 1; display: flex; flex-direction: column; gap: 0.14in; }
    .uni-eyebrow { font-size: 10.5pt; font-weight: 700; color: #0D7A5F; letter-spacing: 0.5px; }
    .hero-badge { display: inline-block; align-self: flex-start; background: #E6F4EF; border: 1.2px solid #0D7A5F; color: #0D7A5F; font-size: 9.8pt; font-weight: 700; padding: 0.06in 0.20in; border-radius: 6px; }
    .hero-title { font-size: 35pt; font-weight: 700; line-height: 1.13; color: #0F2942; }
    .hero-sub { font-size: 12.5pt; color: #475569; }
    .hero-rule { height: 1.5px; background: #CBD5E1; }

    .slide-header { padding: 0.11in 0.50in 0.09in 0.50in; border-bottom: 1.4px solid #CBD5E1; flex-shrink: 0; }
    .kicker { font-size: 9.5pt; font-weight: 700; color: #0D7A5F; text-transform: uppercase; letter-spacing: 0.5px; }
    .slide-header h1 { font-size: 22pt; font-weight: 700; color: #0F2942; margin-top: 2px; }

    .content { flex: 1; padding: 0.16in 0.50in 0.60in 0.50in; display: flex; flex-direction: column; overflow: hidden; }
    .col-stack { display: flex; flex-direction: column; gap: 0.14in; height: 100%; min-height: 0; }
    .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 0.20in; min-height: 0; }
    .grid-3 { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 0.20in; min-height: 0; }
    .grid-4 { display: grid; grid-template-columns: 1fr 1fr 1fr 1fr; gap: 0.18in; min-height: 0; }
    .grid-split-56 { display: grid; grid-template-columns: 56% 44%; gap: 0.22in; min-height: 0; height: 100%; }
    .grid-split-58 { display: grid; grid-template-columns: 58% 42%; gap: 0.22in; min-height: 0; height: 100%; }
    .grid-split-60 { display: grid; grid-template-columns: 60% 40%; gap: 0.22in; min-height: 0; height: 100%; }
    .grid-split-62 { display: grid; grid-template-columns: 62% 38%; gap: 0.22in; min-height: 0; height: 100%; }
    .grid-split-66 { display: grid; grid-template-columns: 66% 34%; gap: 0.22in; min-height: 0; height: 100%; }
    .grid-split-70 { display: grid; grid-template-columns: 70% 30%; gap: 0.20in; min-height: 0; }

    .card { background: #fff; border: 1px solid #CBD5E1; border-radius: 8px; padding: 0.16in 0.22in; display: flex; flex-direction: column; min-height: 0; }
    .card h3 { font-size: 14pt; font-weight: 700; color: #0F2942; margin-bottom: 0.08in; }
    .border-teal { border: 1.4px solid #0D7A5F; }
    .top-accent { padding-top: 0; overflow: hidden; }
    .card-tag { margin: 0 -0.22in 0.10in -0.22in; padding: 0.08in 0.20in; color: #fff; font-size: 10.5pt; font-weight: 700; letter-spacing: 0.4px; text-align: center; }
    .card-tag.navy { background: #0F2942; }
    .card-tag.teal { background: #0D7A5F; }
    .card-tag.blue { background: #1D4ED8; }
    .card-tag.crimson { background: #B42318; }

    .blist { list-style: none; display: flex; flex-direction: column; gap: 0.10in; font-size: 12.5pt; line-height: 1.35; }
    .blist.lg { font-size: 12.8pt; gap: 0.09in; }
    .blist.xl { font-size: 15.2pt; gap: 0.16in; line-height: 1.38; }
    .blist li { padding-left: 0.18in; position: relative; }
    .blist li::before { content: "▪"; position: absolute; left: 0; color: #0D7A5F; font-weight: 700; }

    .tbl { width: 100%; border-collapse: collapse; background: #fff; border: 1px solid #CBD5E1; }
    .tbl.lg { font-size: 11.4pt; }
    .tbl.lg td, .tbl.lg th { padding: 0.08in 0.12in; }
    .tbl.md { font-size: 10.4pt; }
    .tbl.md td, .tbl.md th { padding: 0.07in 0.10in; }
    .tbl thead th { background: #0F2942; color: #fff; font-weight: 700; text-align: left; }
    .tbl tbody tr:nth-child(even) { background: #F1F5F9; }
    .tbl tbody tr.hl { background: #E6F4EF; }
    .tbl td, .tbl th { border-bottom: 1px solid #E2E8F0; vertical-align: middle; }
    .num { text-align: right !important; }
    .mono { font-family: Consolas, monospace; font-size: 0.93em; }

    .hero-stat { background: #fff; border: 1px solid #CBD5E1; border-left: 7px solid #0D7A5F; border-radius: 8px; padding: 0.14in 0.20in; display: flex; flex-direction: column; justify-content: center; }
    .hero-stat.sm { padding: 0.10in 0.18in; }
    .hero-stat.blue { border-left-color: #1D4ED8; }
    .hero-stat.navy { border-left-color: #0F2942; }
    .hero-stat.amber { border-left-color: #B45309; }
    .hero-stat.crimson { border-left-color: #B42318; }
    .hs-val { font-size: 24pt; font-weight: 800; color: #0D7A5F; line-height: 1.15; }
    .hero-stat.sm .hs-val { font-size: 19pt; }
    .hero-stat.blue .hs-val { color: #1D4ED8; }
    .hero-stat.navy .hs-val { color: #0F2942; }
    .hero-stat.amber .hs-val { color: #B45309; }
    .hero-stat.crimson .hs-val { color: #B42318; }
    .hs-sub { font-size: 11.8pt; color: #334155; margin-top: 4px; line-height: 1.3; }

    .flow-row { display: flex; align-items: center; gap: 0.08in; }
    .flow-card { flex: 1; background: #fff; border: 1.2px solid #CBD5E1; border-radius: 8px; overflow: hidden; height: 2.05in; display: flex; flex-direction: column; }
    .flow-card.sm-h { height: 1.22in; }
    .flow-hdr { color: #fff; font-size: 11.5pt; font-weight: 700; text-align: center; padding: 0.10in 0.08in; }
    .flow-hdr.navy { background: #0F2942; }
    .flow-hdr.navymid { background: #1E3A5F; }
    .flow-hdr.teal { background: #0D7A5F; }
    .flow-hdr.blue { background: #1D4ED8; }
    .flow-body { flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; font-size: 12.2pt; padding: 0.10in; line-height: 1.38; }
    .flow-body.big-sl { font-size: 14.5pt; font-weight: 700; color: #0F2942; }
    .arrow { font-size: 20pt; font-weight: 700; color: #0D7A5F; }

    .img-panel { background: #fff; border: 1px solid #CBD5E1; border-radius: 8px; padding: 0.10in; display: flex; flex-direction: column; align-items: center; justify-content: center; min-height: 0; overflow: hidden; }
    .img-panel img { max-width: 100%; max-height: 100%; object-fit: contain; flex: 1; min-height: 0; }
    .cap-lg { font-size: 11.5pt; font-weight: 700; color: #0D7A5F; text-align: center; margin-top: 0.06in; flex-shrink: 0; }

    .highlight-strip { background: #E6F4EF; border: 1.2px solid #0D7A5F; border-radius: 7px; padding: 0.12in 0.20in; text-align: center; font-size: 13.5pt; color: #0F2942; }
    .highlight-strip.sm { padding: 0.07in 0.16in; font-size: 12.2pt; background: #EBF2FF; border-color: #1D4ED8; }
    .dark-banner-lg { background: #0F2942; color: #fff; border-radius: 8px; padding: 0.12in 0.22in; text-align: center; font-size: 12pt; font-weight: 700; }
    .subhead-lg { font-size: 14.5pt; font-weight: 700; color: #0F2942; }
    .links-card { background: #fff; border: 1px solid #CBD5E1; border-left: 6px solid #0D7A5F; border-radius: 7px; padding: 0.12in 0.20in; font-size: 11.8pt; line-height: 1.55; color: #0F2942; }
    .link-val { color: #0D7A5F; font-weight: 700; }

    .callout-lg { border-radius: 8px; padding: 0.14in 0.18in; font-size: 12.8pt; line-height: 1.38; }
    .callout-lg.amber { background: #FEF3C7; border: 1.2px solid #B45309; }
    .callout-lg.amber .co-title { color: #B45309; font-weight: 700; font-size: 13.5pt; margin-bottom: 4px; }
    .callout-lg.navy { background: #EBF2FF; border: 1.2px solid #1D4ED8; color: #0F2942; }

    .footer { position: absolute; left: 0.50in; right: 0.50in; bottom: 0.10in; height: 0.44in; border-top: 1px solid #CBD5E1; display: flex; justify-content: space-between; align-items: center; padding-top: 0.05in; }
    .presenter-pill { display: inline-flex; align-items: center; gap: 0.10in; background: #E6F4EF; border: 1.2px solid #0D7A5F; border-left: 6px solid #0D7A5F; border-radius: 6px; padding: 0.05in 0.18in; }
    .p-name { font-size: 10.6pt; font-weight: 700; color: #0F2942; }
    .p-sep { font-size: 10.5pt; font-weight: 700; color: #0D7A5F; }
    .p-id { font-family: Consolas, monospace; font-size: 10.6pt; font-weight: 700; color: #0D7A5F; }
    .p-id-sm { font-size: 9.4pt; font-weight: 600; color: #0D7A5F; }
    .pnum { font-size: 10.2pt; font-weight: 700; color: #475569; }
    """
    return f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><style>{css}</style></head><body>{"".join(slides)}</body></html>'


def find_browser() -> str:
    for c in (
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ):
        if Path(c).is_file():
            return c
    raise FileNotFoundError("Chrome/Edge not found.")


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    OUT_HTML.write_text(build_html(), encoding="utf-8")
    res = subprocess.run(
        [
            find_browser(),
            "--headless=new",
            "--disable-gpu",
            "--allow-file-access-from-files",
            "--no-pdf-header-footer",
            f"--print-to-pdf={OUT_PDF.resolve()}",
            OUT_HTML.resolve().as_uri(),
        ],
        capture_output=True, text=True, check=False,
    )
    if res.returncode != 0 or not OUT_PDF.is_file():
        raise RuntimeError(f"PDF print failed: {res.stderr}")
    OUT_HTML.unlink(missing_ok=True)

    doc = fitz.open(str(OUT_PDF))
    assert len(doc) == TOTAL, f"Expected {TOTAL} pages, got {len(doc)}"
    for i, page in enumerate(doc, 1):
        assert "Speaker:" not in page.get_text("text"), f"Page {i} has Speaker:"
    doc.close()
    mb = OUT_PDF.stat().st_size / (1024 * 1024)
    print(f"[PASS] Generated {OUT_PDF} ({TOTAL} pages, {mb:.2f} MB — Visual-First Big-Font Edition)!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
