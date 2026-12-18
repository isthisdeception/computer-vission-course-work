"""Visual-First 20-Slide 16:9 PowerPoint Deck for Classroom Presentation (GROUP 08).

Design principles:
- Minimal scannable text, large projector-friendly fonts (13-16pt body, 26-34pt hero KPIs)
- Maximum visual prominence for 300-DPI plots (fig01-fig18)
- Clean Pure White Slide 1 (Title + DIU Course Info + Instructor Mr. Md. Shahriar Shakil)
- Separate Slide 2 (Team Roster & Visual Roadmap)
- No top-right "Speaker:" box; highlighted per-slide Presenter Name & Full ID in footer
"""

from __future__ import annotations

from pathlib import Path
from typing import Sequence

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_PPTX = REPO_ROOT / "09_presentation/GROUP08_CV_Presentation_Visual.pptx"
FIG = REPO_ROOT / "06_evaluation/figures"

NAVY = RGBColor(0x0F, 0x29, 0x42)
NAVY_MID = RGBColor(0x1E, 0x3A, 0x5F)
TEAL = RGBColor(0x0D, 0x7A, 0x5F)
TEAL_LIGHT = RGBColor(0xE6, 0xF4, 0xEF)
BLUE = RGBColor(0x1D, 0x4E, 0xD8)
BLUE_LIGHT = RGBColor(0xEB, 0xF2, 0xFF)
CRIMSON = RGBColor(0xB4, 0x23, 0x18)
CRIMSON_LIGHT = RGBColor(0xFE, 0xEC, 0xEC)
AMBER = RGBColor(0xB4, 0x53, 0x09)
AMBER_LIGHT = RGBColor(0xFE, 0xF3, 0xC7)
BG_LIGHT = RGBColor(0xF8, 0xFA, 0xFC)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BORDER = RGBColor(0xCB, 0xD5, 0xE1)
ROW_ALT = RGBColor(0xF1, 0xF5, 0xF9)
TEXT_DARK = RGBColor(0x1E, 0x29, 0x3B)
TEXT_MUTED = RGBColor(0x47, 0x55, 0x69)

FONT = "Segoe UI"
TOTAL = 20

M1 = ("Md Assaduzzaman", "0242310005101233")
M2 = ("Khadijatul Kobra Keya", "0242310005101223")
M3 = ("Mymuna Ibnat Priota", "0242310005101804")
M4 = ("Odito Al Nafiu", "0242310005101253")
M5 = ("Ishrat Jahan", "0242310005101164")
ALL5 = ("GROUP 08 — All 5 Members", "Md Assaduzzaman · Keya · Priota · Nafiu · Ishrat")

LIVE_URL = "https://huggingface.co/spaces/isthisdeception/ekyc-ai-face-verification"
REPO_URL = "https://github.com/isthisdeception/computer-vission-course-work"


def set_bg(slide, color: RGBColor) -> None:
    f = slide.background.fill
    f.solid()
    f.fore_color.rgb = color


def rect(slide, x, y, w, h, fill: RGBColor, border: RGBColor | None = None, rounded: bool = False):
    st = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(st, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill
    if border is not None:
        shp.line.color.rgb = border
        shp.line.width = Pt(1.0)
    else:
        shp.line.fill.background()
    if rounded:
        try:
            shp.adjustments[0] = 0.08
        except Exception:
            pass
    return shp


def txt(slide, x, y, w, h, s: str, *, size: float = 14, bold: bool = False, color: RGBColor = TEXT_DARK, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP, italic: bool = False):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(0.05)
    tf.margin_right = Inches(0.05)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = s
    r.font.name = FONT
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.italic = italic
    r.font.color.rgb = color
    return tb


def bullets(slide, x, y, w, h, items: Sequence[tuple[str, str] | str], *, size: float = 14.0, space_after: float = 10.0, lead_color: RGBColor = NAVY):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.06)
    tf.margin_right = Inches(0.06)
    for i, it in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.line_spacing = 1.18
        if isinstance(it, tuple):
            lead, body = it
            r0 = p.add_run()
            r0.text = "▪  " + lead + " "
            r0.font.name = FONT
            r0.font.size = Pt(size)
            r0.font.bold = True
            r0.font.color.rgb = lead_color
            r1 = p.add_run()
            r1.text = body
            r1.font.name = FONT
            r1.font.size = Pt(size)
            r1.font.color.rgb = TEXT_DARK
        else:
            r = p.add_run()
            r.text = "▪  " + it
            r.font.name = FONT
            r.font.size = Pt(size)
            r.font.color.rgb = TEXT_DARK
    return tb


def img_fit(slide, path: Path, x: float, y: float, max_w: float, max_h: float, frame: bool = True):
    assert path.is_file(), f"Missing {path}"
    with Image.open(path) as im:
        iw, ih = im.size
    ratio = iw / ih
    if ratio >= max_w / max_h:
        w, h = max_w, max_w / ratio
    else:
        h, w = max_h, max_h * ratio
    lx = x + (max_w - w) / 2.0
    ty = y + (max_h - h) / 2.0
    if frame:
        rect(slide, lx - 0.04, ty - 0.04, w + 0.08, h + 0.08, WHITE, border=BORDER)
    return slide.shapes.add_picture(str(path), Inches(lx), Inches(ty), width=Inches(w), height=Inches(h))


def table(slide, x, y, w, h, headers, rows, widths, *, size: float = 11.5, hl: set[int] | None = None, ralign: set[int] | None = None):
    hl = hl or set()
    ralign = ralign or set()
    shp = slide.shapes.add_table(len(rows) + 1, len(headers), Inches(x), Inches(y), Inches(w), Inches(h))
    tbl = shp.table
    for i, cw in enumerate(widths):
        tbl.columns[i].width = Inches(cw)
    for c, ht in enumerate(headers):
        cell = tbl.cell(0, c)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.RIGHT if c in ralign else PP_ALIGN.LEFT
        r = p.add_run()
        r.text = ht
        r.font.name = FONT
        r.font.size = Pt(size)
        r.font.bold = True
        r.font.color.rgb = WHITE
    for ri, row in enumerate(rows):
        is_hl = ri in hl
        bg = TEAL_LIGHT if is_hl else (WHITE if ri % 2 == 0 else ROW_ALT)
        for c, val in enumerate(row):
            cell = tbl.cell(ri + 1, c)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.RIGHT if c in ralign else PP_ALIGN.LEFT
            r = p.add_run()
            r.text = str(val)
            r.font.name = FONT
            r.font.size = Pt(size)
            r.font.bold = is_hl or (c == 0)
            r.font.color.rgb = TEAL if (is_hl and c == 0) else TEXT_DARK
    return shp


def stat_card(slide, x, y, w, h, big: str, sub: str, accent: RGBColor = TEAL, bg: RGBColor = WHITE):
    rect(slide, x, y, w, h, bg, border=BORDER, rounded=True)
    rect(slide, x, y, 0.11, h, accent)
    txt(slide, x + 0.22, y + 0.10, w - 0.30, h * 0.50, big, size=26, bold=True, color=accent)
    txt(slide, x + 0.22, y + h * 0.56, w - 0.30, h * 0.40, sub, size=12.0, bold=False, color=TEXT_DARK)


def footer(slide, presenter: tuple[str, str], num: int) -> None:
    name, sid = presenter
    rect(slide, 0.50, 6.96, 12.33, 0.015, BORDER)
    pw = 5.95 if num < TOTAL else 7.10
    rect(slide, 0.50, 7.03, pw, 0.36, TEAL_LIGHT, border=TEAL, rounded=True)
    rect(slide, 0.50, 7.03, 0.11, 0.36, TEAL)
    tb = slide.shapes.add_textbox(Inches(0.68), Inches(7.04), Inches(pw - 0.22), Inches(0.34))
    tf = tb.text_frame
    tf.word_wrap = False
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    r1 = p.add_run()
    r1.text = name
    r1.font.name = FONT
    r1.font.size = Pt(11.0)
    r1.font.bold = True
    r1.font.color.rgb = NAVY
    r2 = p.add_run()
    r2.text = "   |   ID: " if num < TOTAL else "   |   "
    r2.font.name = FONT
    r2.font.size = Pt(10.5)
    r2.font.bold = True
    r2.font.color.rgb = TEAL
    r3 = p.add_run()
    r3.text = sid
    r3.font.name = "Consolas" if num < TOTAL else FONT
    r3.font.size = Pt(11.0 if num < TOTAL else 9.8)
    r3.font.bold = True
    r3.font.color.rgb = TEAL
    txt(slide, 9.80, 7.06, 3.03, 0.30, f"GROUP 08   ·   {num} / {TOTAL}", size=10.5, bold=True, color=TEXT_MUTED, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)


def header(slide, kicker: str, title: str, presenter: tuple[str, str], num: int) -> None:
    set_bg(slide, BG_LIGHT)
    rect(slide, 0, 0, 13.333, 0.08, NAVY)
    rect(slide, 0, 0, 3.6, 0.08, TEAL)
    txt(slide, 0.50, 0.14, 12.33, 0.26, kicker.upper(), size=9.8, bold=True, color=TEAL)
    txt(slide, 0.50, 0.38, 12.33, 0.52, title, size=23.0, bold=True, color=NAVY)
    rect(slide, 0.50, 0.96, 12.33, 0.018, BORDER)
    footer(slide, presenter, num)


def build_deck() -> None:
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # SLIDE 1 — Pure White Cover (Title, Course Info & Course Instructor ONLY)
    s = prs.slides.add_slide(blank)
    set_bg(s, WHITE)
    rect(s, 0, 0, 13.333, 0.11, NAVY)
    rect(s, 0, 0, 4.0, 0.11, TEAL)
    txt(s, 0.60, 0.40, 12.1, 0.32, "DAFFODIL INTERNATIONAL UNIVERSITY  ·  DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING", size=11.0, bold=True, color=TEAL)
    rect(s, 0.60, 0.78, 4.70, 0.38, TEAL_LIGHT, border=TEAL, rounded=True)
    txt(s, 0.68, 0.82, 4.54, 0.30, "FALL 2026  |  COMPUTER VISION PROJECT  |  GROUP 08", size=10.0, bold=True, color=TEAL, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    txt(s, 0.60, 1.35, 12.1, 1.55, "AI-Generated Face Detection for Digital Identity\nVerification (e-KYC) and Fraud Prevention", size=35, bold=True, color=NAVY)
    txt(s, 0.60, 2.95, 12.1, 0.42, "Domain: Cybersecurity (e-KYC Fraud Defense)   ·   Dataset: DS0001 ArtiFact 50k (13 Generators, MIT)", size=13.0, color=TEXT_MUTED)
    rect(s, 0.60, 3.48, 12.13, 0.02, BORDER)

    rect(s, 0.60, 3.74, 5.90, 2.90, BG_LIGHT, border=BORDER, rounded=True)
    rect(s, 0.60, 3.74, 5.90, 0.46, NAVY)
    txt(s, 0.82, 3.82, 5.50, 0.30, "COURSE INFORMATION", size=11.5, bold=True, color=WHITE)
    bullets(s, 0.78, 4.34, 5.54, 2.20, [
        ("Course:", "Computer Vision (Fall 2026)"),
        ("Group:", "GROUP 08 (5 Students)"),
        ("Department:", "Computer Science and Engineering"),
        ("Faculty:", "Science and Information Technology"),
        ("University:", "Daffodil International University"),
    ], size=12.5, space_after=6.5)

    rect(s, 6.83, 3.74, 5.90, 2.90, BG_LIGHT, border=TEAL, rounded=True)
    rect(s, 6.83, 3.74, 5.90, 0.46, TEAL)
    txt(s, 7.05, 3.82, 5.50, 0.30, "COURSE INSTRUCTOR", size=11.5, bold=True, color=WHITE)
    txt(s, 7.05, 4.34, 5.50, 0.40, "Mr. Md. Shahriar Shakil", size=19.0, bold=True, color=NAVY)
    txt(s, 7.05, 4.74, 5.50, 0.32, "Lecturer (Senior Scale)", size=13.0, bold=True, color=TEAL)
    bullets(s, 7.03, 5.14, 5.54, 1.40, [
        ("Dept:", "Computer Science and Engineering, DIU"),
        ("Faculty:", "Science and Information Technology"),
        ("Email:", "shakil.cse@diu.edu.bd"),
    ], size=12.0, space_after=6.0, lead_color=TEAL)
    footer(s, M1, 1)

    # SLIDE 2 — Team Roster & Visual Roadmap
    s = prs.slides.add_slide(blank)
    header(s, "Topic 1 · Team & Roadmap", "GROUP 08 Team Members & Presentation Flow", M1, 2)
    table(
        s, 0.50, 1.12, 12.33, 2.85,
        ["Role", "Student Full Name", "Full Student ID", "Key Ownership", "Slides"],
        [
            ["M1", "Md Assaduzzaman", "0242310005101233", "Problem, DS0001 Audit & Leak-Free Splits", "1–5"],
            ["M2", "Khadijatul Kobra Keya", "0242310005101223", "Visual EDA, FFT Analysis & Augmentation", "6–8"],
            ["M3", "Mymuna Ibnat Priota", "0242310005101804", "4 Vision Models (3 Families) & Baselines", "9–10"],
            ["M4", "Odito Al Nafiu", "0242310005101253", "OPT-1..3, Ablations, Grad-CAM & Errors", "11–17"],
            ["M5", "Ishrat Jahan", "0242310005101164", "Live HF Spaces App, UAT & Industry Impact", "18–19 (20: All)"],
        ],
        [0.75, 2.75, 2.35, 4.93, 1.55], size=11.8, ralign={4},
    )
    agenda = [
        ("01 · Problem & Data", "Slides 3–5", NAVY),
        ("02 · EDA & Aug", "Slides 6–8", NAVY_MID),
        ("03 · 4 CV Models", "Slides 9–10", TEAL),
        ("04 · Opt & XAI", "Slides 11–17", BLUE),
        ("05 · Live Demo", "Slides 18–20", TEAL),
    ]
    ax = 0.50
    for t_lbl, sl_lbl, col in agenda:
        rect(s, ax, 4.22, 2.34, 1.25, WHITE, border=col, rounded=True)
        rect(s, ax, 4.22, 2.34, 0.44, col)
        txt(s, ax + 0.06, 4.28, 2.22, 0.32, t_lbl, size=11.5, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        txt(s, ax + 0.06, 4.80, 2.22, 0.45, sl_lbl, size=14.0, bold=True, color=NAVY, align=PP_ALIGN.CENTER)
        ax += 2.50
    rect(s, 0.50, 5.74, 12.33, 0.96, WHITE, border=TEAL, rounded=True)
    rect(s, 0.50, 5.74, 0.12, 0.96, TEAL)
    txt(s, 0.78, 5.84, 11.9, 0.78, f"Live App:  {LIVE_URL}\nGitHub:     {REPO_URL}", size=12.0, bold=True, color=NAVY)

    # SLIDE 3 — Industry Problem (Big Hero Numbers + Minimal Bullets)
    s = prs.slides.add_slide(blank)
    header(s, "Topic 2 · Cybersecurity Problem", "Why Synthetic Faces Break Modern e-KYC Onboarding", M1, 3)
    stat_card(s, 0.50, 1.20, 3.92, 1.65, "13 Generators", "GANs, Diffusion, Transformers\n& Neural Inpainting Threats", CRIMSON)
    stat_card(s, 4.70, 1.20, 3.92, 1.65, "~50% Chance", "Human Reviewers Fail to Spot\nPhotorealistic Synthetic Faces", AMBER)
    stat_card(s, 8.90, 1.20, 3.92, 1.65, "0 EXIF Left", "Uploads Strip Metadata &\nCompress Away Naive Cues", NAVY)

    rect(s, 0.50, 3.18, 12.33, 3.45, WHITE, border=BORDER, rounded=True)
    bullets(s, 0.85, 3.48, 11.6, 2.95, [
        ("High-Stakes Impact:", "Synthetic identities enable fake bank accounts, loan defaults, and phishing."),
        ("Intended Users:", "e-KYC fraud analysts, fintech onboarding teams, and compliance auditors."),
        ("Our Goal:", "Build a fast, calibrated, explainable CV screener with low false positives."),
        ("Beyond Black-Box:", "Pair predictions with Grad-CAM & 2D FFT visual proof for human review."),
    ], size=16.0, space_after=14.0)

    # SLIDE 4 — Proposed Architecture & Achieved KPIs (Visual Flow + 4 Hero Tiles)
    s = prs.slides.add_slide(blank)
    header(s, "Topic 2 · Proposed Vision Solution", "End-to-End Architecture & Verified Industry KPIs", M1, 4)
    stages = [
        ("1. Validator", "Blocks bad files\n& corrupt bytes", NAVY),
        ("2. Face Crop", "OpenCV +25%\nRejects non-face", NAVY_MID),
        ("3. ResNet-50", "224×224 RGB\n13-Gen Trained", TEAL),
        ("4. Calibration", "3 Risk Tiers\nt=0.49 / t=0.75", BLUE),
        ("5. XAI Proof", "Grad-CAM +\n2D FFT Map", TEAL),
    ]
    sx = 0.50
    for idx, (st, sb, sc) in enumerate(stages):
        rect(s, sx, 1.32, 2.26, 2.15, WHITE, border=sc, rounded=True)
        rect(s, sx, 1.32, 2.26, 0.52, sc)
        txt(s, sx + 0.06, 1.40, 2.14, 0.36, st, size=12.5, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        txt(s, sx + 0.08, 1.98, 2.10, 1.30, sb, size=13.0, color=TEXT_DARK, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        if idx < 4:
            txt(s, sx + 2.26, 2.15, 0.26, 0.50, "→", size=22, bold=True, color=TEAL, align=PP_ALIGN.CENTER)
        sx += 2.52

    txt(s, 0.50, 3.82, 12.33, 0.38, "Verified System KPIs (Canonical Test n = 7,500 & Local CPU UAT)", size=15.0, bold=True, color=NAVY)
    stat_card(s, 0.50, 4.35, 2.92, 2.10, "93.75%", "Peak Clean Accuracy\n0.9810 ROC-AUC (OPT-1)", TEAL)
    stat_card(s, 3.63, 4.35, 2.92, 2.10, "97.14%", "Strict Banking Precision\nOnly 2.59% FPR (t=0.75)", BLUE)
    stat_card(s, 6.76, 4.35, 2.92, 2.10, "70.4 ms", "CPU Model Latency\n203–347 ms End-to-End", NAVY)
    stat_card(s, 9.89, 4.35, 2.92, 2.10, "8 / 8 PASS", "Automated App UAT\nLive on HF Spaces", TEAL)

    # SLIDE 5 — Dataset DS0001 Visual Gallery
    s = prs.slides.add_slide(blank)
    header(s, "Topic 3 · Dataset & Annotations", "DS0001: ArtiFact Face Subset (50,000 Images, MIT License)", M1, 5)
    img_fit(s, FIG / "eda/fig02_sample_grid_real_vs_fake.png", 0.50, 1.12, 6.80, 5.65)
    stat_card(s, 7.55, 1.12, 5.28, 1.15, "50,000 Faces", "25,000 Real / 25,000 Fake  ·  200×200 RGB JPEG", TEAL)
    stat_card(s, 7.55, 2.42, 5.28, 1.15, "13 Generators", "GANs · Diffusion · Transformers · Inpainting · 3D", BLUE)
    stat_card(s, 7.55, 3.72, 5.28, 1.15, "0 Corrupt / 0 Dup", "MIT License (Rahman et al., ICIP 2023) · Audited", NAVY)
    rect(s, 7.55, 5.04, 5.28, 1.72, AMBER_LIGHT, border=AMBER, rounded=True)
    txt(s, 7.78, 5.18, 4.85, 0.34, "Key Deployment Insight", size=14.0, bold=True, color=AMBER)
    txt(s, 7.78, 5.56, 4.85, 1.10, "DS0001 uses cropped faces → our live app adds automatic OpenCV face detection + 25% crop.", size=13.5, color=TEXT_DARK)

    # SLIDE 6 — Visual EDA: Split Balance & 13 Generators (Full-Width Plot!)
    s = prs.slides.add_slide(blank)
    header(s, "Topic 3 & 4 · Class Balance & Leak-Free Splits", "Exact 50/50 Balance Across 13 Generators & 70/15/15 Splits", M2, 6)
    img_fit(s, FIG / "eda/fig01_class_generator_distribution.png", 0.50, 1.12, 12.33, 4.35)
    stat_card(s, 0.50, 5.62, 3.92, 1.18, "35k / 7.5k / 7.5k", "Stratified Train / Val / Test Split", TEAL)
    stat_card(s, 4.70, 5.62, 3.92, 1.18, "0 Leakage", "Verified 0 MD5 & Path Overlap", BLUE)
    stat_card(s, 8.90, 5.62, 3.92, 1.18, "1,923 / Gen", "Uniform Synthetic Representation", NAVY)

    # SLIDE 7 — Visual EDA: Environmental Diversity & Pixel/Blur Stats (Pure Visual!)
    s = prs.slides.add_slide(blank)
    header(s, "Topic 3 · Visual Quality & Diversity", "Lighting, Blur Diversity & 1.84× Texture Sharpness Gap", M2, 7)
    img_fit(s, FIG / "eda/fig03_environmental_variations.png", 0.50, 1.12, 6.05, 4.65)
    img_fit(s, FIG / "eda/fig04_pixel_brightness_blur_stats.png", 6.78, 1.12, 6.05, 4.65)
    rect(s, 0.50, 5.92, 12.33, 0.88, TEAL_LIGHT, border=TEAL, rounded=True)
    txt(
        s, 0.72, 6.02, 11.9, 0.68,
        "Key Finding (n = 4,000):  Brightness is identical (0.458 vs 0.449), but Real faces are 1.84× sharper (Laplacian var 0.0085 vs 0.0046)!",
        size=13.8, bold=True, color=NAVY, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    # SLIDE 8 — Spectral Forensics & Training-Only Augmentation (Dual Full-Width Visuals!)
    s = prs.slides.add_slide(blank)
    header(s, "Topic 4 · Frequency Forensics & Augmentation", "Divergent 2D FFT Signatures & Training-Only Augmentation", M2, 8)
    img_fit(s, FIG / "eda/fig05_average_fft_spectrum.png", 0.50, 1.08, 12.33, 2.65)
    txt(s, 0.50, 3.76, 12.33, 0.34, "High-Freq FFT Tail (r=70–99):  Real 1.49  |  StyleGAN2 1.39  |  Stable Diffusion 1.78 (opposite roll-offs!)", size=12.5, bold=True, color=NAVY, align=PP_ALIGN.CENTER)
    img_fit(s, FIG / "eda/fig06_augmentation_preview.png", 0.50, 4.16, 12.33, 2.65)

    # SLIDE 9 — 4 Models Across 3 Families
    s = prs.slides.add_slide(blank)
    header(s, "Topic 5 · Vision Architectures", "Four Models Spanning Three Distinct Vision Families", M3, 9)
    fams = [
        ("FAMILY 1 · TRADITIONAL CV", "M1: Handcrafted RBF-SVM", NAVY, [
            "46 FFT + LBP + Color features",
            "Zero pre-trained weights",
            "18.9 ms CPU baseline",
        ]),
        ("FAMILY 2 · CNNs", "M2 ResNet-50 & M3 EffNet-B0", TEAL, [
            "M2a Frozen vs M2b Fine-Tuned",
            "ResNet-50: 23.5M (89.7 MB)",
            "EffNet-B0: 4.0M (15.3 MB)",
        ]),
        ("FAMILY 3 · TRANSFORMER", "M4: ViT-B/16", BLUE, [
            "Global 16×16 self-attention",
            "85.8M params (327.3 MB)",
            "Tests global vs local cues",
        ]),
    ]
    cx = 0.50
    for tag, hd, col, blt in fams:
        rect(s, cx, 1.12, 3.94, 2.65, WHITE, border=BORDER, rounded=True)
        rect(s, cx, 1.12, 3.94, 0.40, col)
        txt(s, cx + 0.12, 1.18, 3.70, 0.28, tag, size=10.5, bold=True, color=WHITE)
        txt(s, cx + 0.14, 1.60, 3.66, 0.36, hd, size=14.0, bold=True, color=NAVY)
        bullets(s, cx + 0.14, 2.02, 3.66, 1.65, blt, size=12.8, space_after=7)
        cx += 4.19
    img_fit(s, FIG / "models/fig07_m1_feature_importance.png", 0.50, 3.95, 7.60, 2.88)
    rect(s, 8.35, 3.95, 4.48, 2.88, WHITE, border=TEAL, rounded=True)
    txt(s, 8.58, 4.12, 4.05, 0.38, "Fair Training Protocol", size=15.0, bold=True, color=TEAL)
    bullets(s, 8.58, 4.58, 4.05, 2.15, [
        "Same 7,500 canonical test set",
        "Checkpoints picked by Val F1",
        "SEED=42 · AMP on Kaggle T4",
    ], size=13.5, space_after=10)

    # SLIDE 10 — Baseline Benchmark Comparison
    s = prs.slides.add_slide(blank)
    header(s, "Topic 6 · Baseline Results", "ResNet-50 Fine-Tuned Wins Accuracy, F1, AUC & Speed", M3, 10)
    table(
        s, 0.50, 1.08, 12.33, 2.38,
        ["ID", "Model", "Family", "Size", "Test Acc", "Test F1", "ROC-AUC", "GPU ms"],
        [
            ["M1", "RBF-SVM (FFT+LBP)", "Traditional CV", "—", "74.39%", "0.7320", "0.8177", "18.9 (CPU)"],
            ["M2a", "ResNet-50 (Frozen)", "Classic CNN", "89.7 MB", "76.97%", "0.7702", "0.8499", "—"],
            ["M2b", "ResNet-50 (Fine-Tuned)", "Classic CNN", "89.7 MB", "91.31%", "0.9134", "0.9726", "6.30 ms"],
            ["M3", "EfficientNet-B0", "Light CNN", "15.3 MB", "89.27%", "0.8896", "0.9595", "7.95 ms"],
            ["M4", "ViT-B/16", "Transformer", "327.3 MB", "90.76%", "0.9058", "0.9695", "18.25 ms"],
        ],
        [0.75, 2.95, 1.85, 1.25, 1.35, 1.30, 1.40, 1.48], size=11.5, hl={2}, ralign={3, 4, 5, 6, 7},
    )
    img_fit(s, FIG / "models/fig08_baseline_model_comparison.png", 0.50, 3.60, 8.60, 3.22)
    stat_card(s, 9.30, 3.60, 3.53, 1.50, "+14.3% F1", "Fine-Tuning Jump Over\nFrozen ImageNet Probe", TEAL)
    stat_card(s, 9.30, 5.30, 3.53, 1.50, "2.9× Faster", "Than ViT-B/16 & 3.6×\nSmaller Model Size", BLUE)

    # SLIDE 11 — OPT-1 & OPT-2 (AdamW + Robustness)
    s = prs.slides.add_slide(blank)
    header(s, "Topic 5 & 6 · Optimizations 1 & 2", "OPT-1 (AdamW + Cosine LR) & OPT-2 (Degradation Robustness)", M4, 11)
    img_fit(s, FIG / "models/fig09_robustness_before_after.png", 0.50, 1.12, 7.15, 5.65)
    stat_card(s, 7.90, 1.12, 4.93, 1.42, "91.3% → 93.8%", "OPT-1: AdamW + CosineLR + LS\nPeak ROC-AUC = 0.9810", TEAL)
    stat_card(s, 7.90, 2.74, 4.93, 1.42, "55.8% Degraded", "OPT-2: Heavy Blur + JPEG q=60\nDrops Both Models (0.71 AUC)", CRIMSON)
    rect(s, 7.90, 4.38, 4.93, 2.38, WHITE, border=BORDER, rounded=True)
    txt(s, 8.12, 4.52, 4.50, 0.34, "Why Blur Hurts Real Faces", size=14.0, bold=True, color=NAVY)
    bullets(s, 8.12, 4.92, 4.50, 1.75, [
        "Strong blur erases real skin pores.",
        "Blurred reals mimic smooth AI faces.",
        "Motivates capture sharpness gates.",
    ], size=13.5, space_after=8)

    # SLIDE 12 — OPT-3 Threshold Calibration (Giant ROC/PR Visual!)
    s = prs.slides.add_slide(blank)
    header(s, "Topic 5 & 6 · Optimization 3", "Validation-Calibrated e-KYC Thresholds (Zero Test Leakage)", M4, 12)
    img_fit(s, FIG / "models/fig10_threshold_pr_roc_curve.png", 0.50, 1.10, 12.33, 4.18)
    stat_card(s, 0.50, 5.44, 6.00, 1.38, "Balanced Mode (t = 0.49)", "Test Acc 93.37%  ·  F1 0.9331  ·  Recall 92.48%", TEAL)
    stat_card(s, 6.83, 5.44, 6.00, 1.38, "Strict Banking (t = 0.75)", "Precision 97.14%  ·  Only 2.59% FPR (97 / 3,750)", BLUE)

    # SLIDE 13 — Ablations, Confusion Matrices & Hardware Speed
    s = prs.slides.add_slide(blank)
    header(s, "Topic 6 · Ablation & Confusion Matrices", "Unseen-Generator Gap, Error Reduction & Hardware Speed", M4, 13)
    img_fit(s, FIG / "eval/fig11_confusion_matrices.png", 0.50, 1.12, 7.35, 5.20)
    txt(s, 0.50, 6.40, 7.35, 0.38, "74% Fewer Errors vs. Traditional CV Baseline (1,921 → 497 / 7,500)", size=12.5, bold=True, color=TEAL, align=PP_ALIGN.CENTER)

    stat_card(s, 8.10, 1.12, 4.73, 1.65, "94.3% → 56.8%", "ABL-1B Unseen-Gen Hold-Out\nUnseen SD 8.7% · StyleGAN3 28.2%", CRIMSON)
    stat_card(s, 8.10, 2.98, 4.73, 1.35, "6.17 ms / img", "Kaggle T4 GPU (~162 FPS)", TEAL)
    stat_card(s, 8.10, 4.54, 4.73, 1.35, "70.38 ms / img", "Standard CPU (~14.2 FPS)", BLUE)
    txt(s, 8.10, 6.08, 4.73, 0.65, "Takeaway: Continual retraining is vital as new generators launch.", size=12.5, bold=True, color=NAVY)

    # SLIDE 14 — Per-Generator Breakdown (Giant Horizontal Bar Chart!)
    s = prs.slides.add_slide(blank)
    header(s, "Topic 6 & 7 · Per-Generator Generalization", "Detection Rate Across All 13 Synthetic Generators", M4, 14)
    img_fit(s, FIG / "eval/fig12_per_generator_performance.png", 0.50, 1.12, 8.15, 5.68)
    stat_card(s, 8.90, 1.12, 3.93, 1.72, "98% – 100%", "Top 8 Generators Caught\nCIPS, StarGAN, SD, SFHQ...", TEAL)
    stat_card(s, 8.90, 3.08, 3.93, 1.72, "94.27% Real", "Authentic Specificity @ t=0.49\n(97.41% @ Strict t=0.75)", BLUE)
    stat_card(s, 8.90, 5.04, 3.93, 1.72, "74% – 81%", "Hardest: StyleGAN3, StyleGAN2\n& MAT Partial Inpainting", CRIMSON)

    # SLIDE 15 — Grad-CAM Explainability (Giant Visual!)
    s = prs.slides.add_slide(blank)
    header(s, "Topic 7 · Spatial Explainability (Grad-CAM)", "Grad-CAM Highlights Facial Artifacts, Not Background", M4, 15)
    img_fit(s, FIG / "xai/fig13_gradcam_correct_predictions.png", 0.50, 1.12, 7.65, 5.68)
    rect(s, 8.40, 1.12, 4.43, 5.68, WHITE, border=TEAL, rounded=True)
    txt(s, 8.65, 1.32, 3.95, 0.42, "What ResNet-50 Sees", size=17.5, bold=True, color=TEAL)
    bullets(s, 8.65, 1.92, 3.95, 4.65, [
        ("Eye Reflections:", "Detects asymmetric specular highlights."),
        ("Skin Micro-Texture:", "Focuses on cheeks, forehead & pore smoothness."),
        ("Hairline Boundaries:", "Flags synthetic blending edges around hair."),
        ("Analyst Trust:", "Native layer4[-1] overlays give human e-KYC reviewers instant visual proof."),
    ], size=14.2, space_after=14)

    # SLIDE 16 — 2D FFT Frequency Explainability (Full-Width Visual!)
    s = prs.slides.add_slide(blank)
    header(s, "Topic 7 · Frequency Explainability (2D FFT)", "Spatial Faces Paired with 2D FFT Log-Magnitude Spectra", M4, 16)
    img_fit(s, FIG / "xai/fig15_fft_real_vs_fake_cases.png", 0.50, 1.12, 12.33, 4.25)
    stat_card(s, 0.50, 5.54, 6.00, 1.28, "GANs (StyleGAN2)", "Distinct periodic & spectral roll-off cues", BLUE)
    stat_card(s, 6.83, 5.54, 6.00, 1.28, "Diffusion & Transformers", "Elevated high-frequency spectral energy", TEAL)

    # SLIDE 17 — Failure-Case Analysis
    s = prs.slides.add_slide(blank)
    header(s, "Topic 7 · Failure-Case Analysis", "Error Taxonomy: 215 False Positives & 282 False Negatives", M4, 17)
    img_fit(s, FIG / "xai/fig14_failure_cases_fp_fn.png", 0.50, 1.12, 6.75, 5.65)
    stat_card(s, 7.50, 1.12, 5.33, 1.30, "215 FP (5.7%)", "Real portraits with heavy blur / beauty filters", AMBER)
    stat_card(s, 7.50, 2.58, 5.33, 1.30, "282 FN (7.5%)", "93.3% come from top 5 photorealistic gens", CRIMSON)
    table(
        s, 7.50, 4.06, 5.33, 2.70,
        ["Hardest FN Generator", "Missed", "FN Share"],
        [
            ["stylegan3", "74 / 288", "26.2%"],
            ["stylegan2", "59 / 288", "20.9%"],
            ["mat (Inpainting)", "54 / 289", "19.1%"],
            ["projected_gan + lama", "76 / 577", "26.9%"],
            ["Other 8 Gens Combined", "19 / 2,308", "6.7%"],
        ],
        [2.73, 1.35, 1.25], size=11.0, hl={4}, ralign={1, 2},
    )

    # SLIDE 18 — Live Working App Demo (Stacked Wide Strips + Verdict Cards!)
    s = prs.slides.add_slide(blank)
    header(s, "Topic 8 · Live Working Vision Application", "Live e-KYC Demo: Real Approval vs. AI Fraud Detection", M5, 18)
    rect(s, 0.50, 1.08, 12.33, 0.54, NAVY, rounded=True)
    txt(s, 0.65, 1.13, 12.0, 0.44, f"LIVE DEMO:  {LIVE_URL}   |   Local Backup: streamlit run 07_app/app.py", size=12.0, bold=True, color=WHITE, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    img_fit(s, FIG / "app/fig16_app_real_prediction.png", 0.50, 1.78, 8.75, 2.42)
    stat_card(s, 9.45, 1.78, 3.38, 2.42, "0.14% Fake", "Authentic Real Face (T01)\nLOW RISK · Auto-Approve\n237 ms End-to-End CPU", TEAL)
    img_fit(s, FIG / "app/fig17_app_fake_prediction_gradcam.png", 0.50, 4.38, 8.75, 2.42)
    stat_card(s, 9.45, 4.38, 3.38, 2.42, "99.80% Fake", "Stable Diffusion (T03)\nHIGH RISK · Flag & Reject\n281 ms + Grad-CAM & FFT", CRIMSON)

    # SLIDE 19 — Edge-Case Safety + Industry Impact & Roadmap
    s = prs.slides.add_slide(blank)
    header(s, "Topic 8 & 9 · App Safety & Industry Roadmap", "Invalid Input Handling, Industry Value & Next Steps", M5, 19)
    img_fit(s, FIG / "app/fig18_app_invalid_input_handling.png", 0.50, 1.08, 12.33, 2.75)
    cols = [
        ("INDUSTRY BENEFITS", TEAL, [
            "97.14% strict e-KYC precision",
            "70 ms CPU (no GPU needed)",
            "Grad-CAM + FFT audit trail",
        ]),
        ("HONEST LIMITATIONS", CRIMSON, [
            "Heavy blur+JPEG drop (55.8%)",
            "Unseen-gen gap (56.8%)",
            "StyleGAN3 / MAT hardest",
        ]),
        ("FUTURE WORK", BLUE, [
            "Spatial + Frequency fusion",
            "FairFace demographic audit",
            "Capture sharpness gate",
        ]),
    ]
    cx = 0.50
    for hd, col, blt in cols:
        rect(s, cx, 4.02, 3.94, 2.78, WHITE, border=BORDER, rounded=True)
        rect(s, cx, 4.02, 3.94, 0.44, col)
        txt(s, cx + 0.10, 4.09, 3.74, 0.30, hd, size=12.0, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        bullets(s, cx + 0.16, 4.60, 3.62, 2.08, blt, size=13.2, space_after=10)
        cx += 4.19

    # SLIDE 20 — Team Contributions & AI Usage Declaration
    s = prs.slides.add_slide(blank)
    header(s, "Topic 10 · Governance & Compliance", "Individual Contributions & AI Usage Declaration (< 25%)", ALL5, 20)
    table(
        s, 0.50, 1.12, 7.65, 4.55,
        ["Role", "Name & Full ID", "Key Verified Deliverables", "Share"],
        [
            ["M1", "Md Assaduzzaman\n0242310005101233", "Problem, DS0001 audit, MIT license & splits", "20%"],
            ["M2", "Khadijatul Kobra Keya\n0242310005101223", "Visual EDA (fig01–06), FFT & augmentation", "20%"],
            ["M3", "Mymuna Ibnat Priota\n0242310005101804", "4 models (3 families), table01 & fig08", "20%"],
            ["M4", "Odito Al Nafiu\n0242310005101253", "OPT-1..3, ablations, Grad-CAM & errors", "20%"],
            ["M5", "Ishrat Jahan\n0242310005101164", "Streamlit/Gradio app, 8/8 UAT & HF deploy", "20%"],
            ["Total", "GROUP 08 (5 Students)", "End-to-End CV Pipeline & Live App", "100%"],
        ],
        [0.72, 2.25, 3.93, 0.75], size=10.5, hl={5}, ralign={3},
    )
    rect(s, 8.38, 1.12, 4.45, 4.55, WHITE, border=TEAL, rounded=True)
    rect(s, 8.38, 1.12, 4.45, 0.46, TEAL)
    txt(s, 8.50, 1.19, 4.20, 0.32, "AI USAGE DECLARATION (< 25%)", size=11.5, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    bullets(s, 8.56, 1.72, 4.10, 3.85, [
        ("Share:", "~15% (strictly < 25% cap)."),
        ("Tools:", "Gemini / Antigravity & ChatGPT."),
        ("Scope:", "Scaffolding, syntax debugging & formatting."),
        ("Team-Owned:", "All Kaggle runs, analysis, deploy & UAT verified by GROUP 08."),
    ], size=12.5, space_after=12)

    rect(s, 0.50, 5.88, 12.33, 0.90, NAVY, rounded=True)
    txt(s, 0.70, 5.96, 11.95, 0.74, f"Thank You — Questions & Live Demo\n{LIVE_URL}   |   {REPO_URL}", size=13.0, bold=True, color=WHITE, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    OUT_PPTX.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUT_PPTX))
    vp = Presentation(str(OUT_PPTX))
    assert len(vp.slides) == TOTAL
    for i, sl in enumerate(vp.slides, 1):
        full = "\n".join(shp.text_frame.text for shp in sl.shapes if shp.has_text_frame)
        assert "Speaker:" not in full, f"Slide {i} contains Speaker:"
    print(f"[PASS] Saved {OUT_PPTX} ({TOTAL} slides, Visual-First Big-Font Edition)!")


if __name__ == "__main__":
    build_deck()
