"""Build Balanced Visual-First (Big-Font, Low-Text) 22-Slide PowerPoint Deck.

Preserves the detailed 16-slide deck (`GROUP08_CV_Presentation.pptx`) untouched
and writes `09_presentation/GROUP08_CV_Presentation_Visual.pptx` with balanced
speaker ownership across all 5 members:
  - M1 Md Assaduzzaman       : Slides 1–4   (4 slides)
  - M2 Khadijatul Kobra Keya : Slides 5–8   (4 slides)
  - M3 Mymuna Ibnat Priota   : Slides 9–12  (4 slides)
  - M4 Odito Al Nafiu        : Slides 13–17 (5 slides)
  - M5 Ishrat Jahan          : Slides 18–21 (4 slides)
  - All 5 Members            : Slide 22     (1 closing slide)
"""
from __future__ import annotations

from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

REPO = Path(__file__).resolve().parents[1]
FIG = REPO / "06_evaluation" / "figures"
OUT_PPTX = REPO / "09_presentation" / "GROUP08_CV_Presentation_Visual.pptx"

NAVY = RGBColor(15, 41, 66)
NAVY_MID = RGBColor(30, 58, 95)
TEAL = RGBColor(13, 122, 95)
TEAL_LIGHT = RGBColor(230, 244, 239)
BLUE = RGBColor(29, 78, 216)
BLUE_LIGHT = RGBColor(235, 242, 255)
AMBER = RGBColor(180, 83, 9)
AMBER_LIGHT = RGBColor(254, 243, 199)
CRIMSON = RGBColor(180, 35, 24)
BG_LIGHT = RGBColor(246, 249, 252)
WHITE = RGBColor(255, 255, 255)
TEXT_DARK = RGBColor(23, 33, 43)
TEXT_MUTED = RGBColor(75, 92, 107)
BORDER = RGBColor(203, 213, 225)
ROW_ALT = RGBColor(241, 245, 249)

FONT = "Segoe UI"
TOTAL = 22

LIVE_URL = "https://huggingface.co/spaces/isthisdeception/ekyc-ai-face-verification"
REPO_URL = "https://github.com/isthisdeception/computer-vission-course-work"

M1 = ("Md Assaduzzaman", "0242310005101233")
M2 = ("Khadijatul Kobra Keya", "0242310005101223")
M3 = ("Mymuna Ibnat Priota", "0242310005101804")
M4 = ("Odito Al Nafiu", "0242310005101253")
M5 = ("Ishrat Jahan", "0242310005101164")
ALL5 = ("GROUP 08 — All 5 Members", "Md Assaduzzaman · Keya · Priota · Nafiu · Ishrat")


def set_bg(slide, color: RGBColor) -> None:
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def rect(slide, x, y, w, h, fill: RGBColor, border: RGBColor | None = None, rounded: bool = False, lw: float = 1.0):
    st = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(st, Inches(x), Inches(y), Inches(w), Inches(h))
    if rounded and len(shp.adjustments) > 0:
        shp.adjustments[0] = 0.05
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill
    if border is not None:
        shp.line.color.rgb = border
        shp.line.width = Pt(lw)
    else:
        shp.line.fill.background()
    return shp


def txt(slide, x, y, w, h, text: str, *, size: float = 14, bold: bool = False, color: RGBColor = TEXT_DARK,
        align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP, font: str = FONT):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(0.05)
    tf.margin_right = Inches(0.05)
    tf.margin_top = Inches(0.03)
    tf.margin_bottom = Inches(0.03)
    for i, line in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run()
        r.text = line
        r.font.name = font
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.color.rgb = color
    return tb


def bullets(slide, x, y, w, h, items: list, *, size: float = 14.0, space_after: float = 10.0, lead_color: RGBColor = NAVY):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.05)
    tf.margin_right = Inches(0.05)
    tf.margin_top = Inches(0.03)
    tf.margin_bottom = Inches(0.03)
    for i, it in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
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
            r.font.size = Pt(size - 0.3)
            r.font.bold = is_hl or (c == 0)
            r.font.color.rgb = NAVY if is_hl else TEXT_DARK
    return shp


def stat_card(slide, x, y, w, h, value: str, label: str, accent: RGBColor = TEAL, val_size: float = 24.0):
    rect(slide, x, y, w, h, WHITE, border=BORDER, rounded=True)
    rect(slide, x, y, 0.11, h, accent)
    txt(slide, x + 0.24, y + 0.14, w - 0.36, 0.56, value, size=val_size, bold=True, color=accent)
    txt(slide, x + 0.24, y + 0.72, w - 0.36, h - 0.80, label, size=12.2, color=TEXT_DARK)


def footer(slide, presenter: tuple[str, str], num: int) -> None:
    name, sid = presenter
    rect(slide, 0.50, 6.96, 12.33, 0.015, BORDER)
    is_all = name.startswith("GROUP")
    pw = 6.95 if is_all else 5.25
    rect(slide, 0.50, 7.03, pw, 0.36, TEAL_LIGHT, border=TEAL, rounded=True, lw=1.2)
    rect(slide, 0.50, 7.03, 0.09, 0.36, TEAL)
    tb = slide.shapes.add_textbox(Inches(0.66), Inches(7.04), Inches(pw - 0.20), Inches(0.34))
    tf = tb.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.01)
    p = tf.paragraphs[0]
    r1 = p.add_run()
    r1.text = name
    r1.font.name = FONT
    r1.font.size = Pt(10.8)
    r1.font.bold = True
    r1.font.color.rgb = NAVY
    r2 = p.add_run()
    r2.text = "   |   "
    r2.font.name = FONT
    r2.font.size = Pt(10.8)
    r2.font.bold = True
    r2.font.color.rgb = TEAL
    r3 = p.add_run()
    r3.text = sid if is_all else f"ID: {sid}"
    r3.font.name = FONT if is_all else "Consolas"
    r3.font.size = Pt(9.8 if is_all else 10.8)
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

    # =========================================================================
    # MEMBER 1 — Md Assaduzzaman (Slides 1–4 · 4 slides)
    # =========================================================================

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

    # SLIDE 2 — Team Roster & Balanced Roadmap (4 / 4 / 4 / 5 / 4 + 1 All)
    s = prs.slides.add_slide(blank)
    header(s, "Topic 1 · Team & Roadmap", "GROUP 08 Team Members & Balanced Presentation Flow", M1, 2)
    table(
        s, 0.50, 1.12, 12.33, 2.85,
        ["Role", "Student Full Name", "Full Student ID", "Key Technical Ownership", "Slides"],
        [
            ["M1", "Md Assaduzzaman", "0242310005101233", "Problem Framing, DS0001 Audit & License", "1–4 (4)"],
            ["M2", "Khadijatul Kobra Keya", "0242310005101223", "Splits, Visual EDA, FFT & Augmentation", "5–8 (4)"],
            ["M3", "Mymuna Ibnat Priota", "0242310005101804", "4 Vision Models (3 Families) & Baselines", "9–12 (4)"],
            ["M4", "Odito Al Nafiu", "0242310005101253", "OPT-1..3, Ablations, Grad-CAM & Errors", "13–17 (5)"],
            ["M5", "Ishrat Jahan", "0242310005101164", "Architecture, Live HF App, UAT & Impact", "18–21 (4)"],
        ],
        [0.75, 2.75, 2.35, 5.03, 1.45], size=11.8, ralign={4},
    )
    agenda = [
        ("M1 · Problem & Data", "Slides 1–4", NAVY),
        ("M2 · EDA & Aug", "Slides 5–8", NAVY_MID),
        ("M3 · 4 CV Models", "Slides 9–12", TEAL),
        ("M4 · Opt & XAI", "Slides 13–17", BLUE),
        ("M5 · App & Impact", "Slides 18–21", TEAL),
    ]
    ax = 0.50
    for hd, sls, col in agenda:
        rect(s, ax, 4.18, 2.33, 1.24, WHITE, border=BORDER, rounded=True)
        rect(s, ax, 4.18, 2.33, 0.42, col)
        txt(s, ax + 0.06, 4.24, 2.21, 0.30, hd, size=10.8, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        txt(s, ax + 0.06, 4.74, 2.21, 0.46, sls, size=14.0, bold=True, color=NAVY, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        ax += 2.50
    rect(s, 0.50, 5.62, 12.33, 1.12, WHITE, border=BORDER, rounded=True)
    rect(s, 0.50, 5.62, 0.09, 1.12, TEAL)
    txt(s, 0.75, 5.74, 11.9, 0.88, f"Live App:  {LIVE_URL}\nGitHub:    {REPO_URL}   ·   Slide 22: All 5 Members (Contributions & Q&A)", size=12.0, bold=True, color=NAVY)

    # SLIDE 3 — Industry Cybersecurity Problem
    s = prs.slides.add_slide(blank)
    header(s, "Topic 2 · Cybersecurity Problem", "Why Synthetic Faces Break Modern e-KYC Onboarding", M1, 3)
    stat_card(s, 0.50, 1.16, 3.94, 1.72, "13 Generators", "GANs, Diffusion, Transformers &\nNeural Inpainting Threats", CRIMSON, 23)
    stat_card(s, 4.70, 1.16, 3.94, 1.72, "~50% Chance", "Human Reviewers Fail on\nPhotorealistic Synthetic Faces", AMBER, 23)
    stat_card(s, 8.89, 1.16, 3.94, 1.72, "0 EXIF Left", "Uploads Strip Metadata &\nCompress Away Naive Cues", NAVY, 23)

    rect(s, 0.50, 3.16, 12.33, 3.58, WHITE, border=BORDER, rounded=True)
    bullets(s, 0.82, 3.44, 11.7, 3.10, [
        ("High-Stakes Impact:", "Synthetic identities enable fake bank accounts, loan defaults, and phishing."),
        ("Intended Users:", "e-KYC fraud analysts, fintech onboarding teams, and compliance auditors."),
        ("Our Goal:", "Build a fast, calibrated, explainable CV screener with low false positives."),
        ("Beyond Black-Box:", "Pair every verdict with Grad-CAM & 2D FFT visual proof for analysts."),
    ], size=15.5, space_after=15)

    # SLIDE 4 — DS0001 Dataset Overview & Sample Gallery
    s = prs.slides.add_slide(blank)
    header(s, "Topic 3 · Dataset & Annotations", "DS0001: ArtiFact Face Subset (50,000 Images, MIT License)", M1, 4)
    img_fit(s, FIG / "eda/fig02_sample_grid_real_vs_fake.png", 0.50, 1.10, 7.15, 5.70)
    stat_card(s, 7.90, 1.10, 4.93, 1.24, "50,000 Faces", "25,000 Real / 25,000 Fake  ·  200×200 RGB JPEG", TEAL, 22)
    stat_card(s, 7.90, 2.52, 4.93, 1.24, "13 Generators", "GANs · Diffusion · Transformers · Inpainting · 3D", BLUE, 22)
    stat_card(s, 7.90, 3.94, 4.93, 1.24, "0 Corrupt / 0 Dup", "MIT License (Rahman et al., ICIP 2023) · Audited", NAVY, 22)
    rect(s, 7.90, 5.36, 4.93, 1.44, AMBER_LIGHT, border=AMBER, rounded=True)
    txt(s, 8.10, 5.48, 4.55, 1.20, "Key Deployment Insight\nDS0001 uses tightly cropped faces → our live app adds automatic OpenCV face detection + 25% cropping.", size=12.5, bold=True, color=AMBER)

    # =========================================================================
    # MEMBER 2 — Khadijatul Kobra Keya (Slides 5–8 · 4 slides)
    # =========================================================================

    # SLIDE 5 — Exact 50/50 Class Balance & Leak-Free Splits (Full-Width Plot)
    s = prs.slides.add_slide(blank)
    header(s, "Topic 3 & 4 · Class Balance & Leak-Free Splits", "Exact 50/50 Balance Across 13 Generators & 70/15/15 Splits", M2, 5)
    img_fit(s, FIG / "eda/fig01_class_generator_distribution.png", 0.50, 1.08, 12.33, 4.25)
    stat_card(s, 0.50, 5.50, 3.94, 1.30, "35k / 7.5k / 7.5k", "Stratified Train / Val / Test Split", TEAL, 21)
    stat_card(s, 4.70, 5.50, 3.94, 1.30, "0 Leakage", "Verified 0 MD5 & Path Overlap", BLUE, 21)
    stat_card(s, 8.89, 5.50, 3.94, 1.30, "1,923 / Gen", "Uniform Synthetic Representation", NAVY, 21)

    # SLIDE 6 — Visual Variations & Sharpness Gap (2 Giant Figures)
    s = prs.slides.add_slide(blank)
    header(s, "Topic 3 · Visual Quality & Diversity", "Lighting, Blur Diversity & 1.84× Texture Sharpness Gap", M2, 6)
    img_fit(s, FIG / "eda/fig03_environmental_variations.png", 0.50, 1.12, 6.02, 4.82)
    img_fit(s, FIG / "eda/fig04_pixel_brightness_blur_stats.png", 6.80, 1.12, 6.02, 4.82)
    rect(s, 0.50, 6.10, 12.33, 0.68, TEAL_LIGHT, border=TEAL, rounded=True)
    txt(s, 0.70, 6.18, 11.95, 0.52, "Key Finding (n = 4,000):  Brightness is identical (0.458 vs 0.449), but Real faces are 1.84× sharper (Laplacian var 0.0085 vs 0.0046)!", size=13.5, bold=True, color=NAVY, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # SLIDE 7 — 2D FFT Frequency Forensics (Giant Spectral Visual!)
    s = prs.slides.add_slide(blank)
    header(s, "Topic 3 · Frequency-Domain Forensics", "Divergent 2D FFT Signatures: GANs vs. Diffusion vs. Real", M2, 7)
    img_fit(s, FIG / "eda/fig05_average_fft_spectrum.png", 0.50, 1.12, 12.33, 3.70)
    stat_card(s, 0.50, 5.08, 3.94, 1.66, "Real: 1.49", "Baseline High-Freq Tail (r=70–99)\nNatural Camera Sensor Noise", TEAL, 22)
    stat_card(s, 4.70, 5.08, 3.94, 1.66, "StyleGAN2: 1.39", "Steeper High-Freq Roll-Off\nSmoother Synthetic Skin Texture", BLUE, 22)
    stat_card(s, 8.89, 5.08, 3.94, 1.66, "Diffusion: 1.78", "Elevated High-Freq Tail (+19%)\nOpposite Spectral Footprint!", CRIMSON, 22)

    # SLIDE 8 — Preprocessing & Training-Only Augmentation (Giant Aug Preview!)
    s = prs.slides.add_slide(blank)
    header(s, "Topic 4 · Preprocessing & Augmentation", "Deterministic Evaluation vs. Training-Only Robustness Pipeline", M2, 8)
    img_fit(s, FIG / "eda/fig06_augmentation_preview.png", 0.50, 1.12, 12.33, 3.90)
    stat_card(s, 0.50, 5.22, 3.94, 1.54, "224×224 RGB", "Bicubic Resize + ImageNet Norm\nStrict Eval Determinism", NAVY, 21)
    stat_card(s, 4.70, 5.22, 3.94, 1.54, "Train-Only Aug", "H-Flip · JPEG q=40–95\nGaussian Blur · Color Jitter", TEAL, 21)
    stat_card(s, 8.89, 5.22, 3.94, 1.54, "7 / 7 PASS", "Automated pytest Verification\nZero Val/Test Augmentation", BLUE, 21)

    # =========================================================================
    # MEMBER 3 — Mymuna Ibnat Priota (Slides 9–12 · 4 slides)
    # =========================================================================

    # SLIDE 9 — Four Vision Models Across Three Families & Fair Protocol
    s = prs.slides.add_slide(blank)
    header(s, "Topic 5 · Vision Architectures", "Four Models Spanning Three Distinct Computer Vision Families", M3, 9)
    fams = [
        ("FAMILY 1 · TRADITIONAL CV", "M1: Handcrafted RBF-SVM", NAVY, [
            "46 FFT + LBP + Color features",
            "Zero pre-trained weights",
            "Interpretable classical baseline",
            "18.9 ms CPU inference",
        ]),
        ("FAMILY 2 · CNNs", "M2 ResNet-50 & M3 EffNet-B0", TEAL, [
            "M2a Frozen vs M2b Fine-Tuned",
            "ResNet-50: 23.5M (89.7 MB)",
            "EffNet-B0: 4.0M (15.3 MB)",
            "Strong local texture bias",
        ]),
        ("FAMILY 3 · TRANSFORMER", "M4: ViT-B/16", BLUE, [
            "Global 16×16 self-attention",
            "85.8M params (327.3 MB)",
            "Tests global vs local cues",
            "18.25 ms GPU latency",
        ]),
    ]
    cx = 0.50
    for tag, hd, col, blt in fams:
        rect(s, cx, 1.16, 3.94, 3.72, WHITE, border=BORDER, rounded=True)
        rect(s, cx, 1.16, 3.94, 0.46, col)
        txt(s, cx + 0.12, 1.23, 3.70, 0.30, tag, size=11.0, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        txt(s, cx + 0.18, 1.74, 3.58, 0.40, hd, size=14.8, bold=True, color=NAVY)
        bullets(s, cx + 0.18, 2.22, 3.58, 2.50, blt, size=13.5, space_after=10)
        cx += 4.19
    rect(s, 0.50, 5.14, 12.33, 1.62, TEAL_LIGHT, border=TEAL, rounded=True)
    txt(s, 0.78, 5.28, 11.8, 0.36, "Controlled & Reproducible Experimental Protocol", size=14.5, bold=True, color=TEAL)
    txt(s, 0.78, 5.70, 11.8, 0.92, "Same 35k Train / 7.5k Val / 7.5k Test splits   ·   Fixed SEED=42   ·   Mixed Precision (AMP) on Kaggle T4 GPU\nBest checkpoints selected strictly by Validation F1 — zero test-set tuning!", size=13.2, color=NAVY)

    # SLIDE 10 — Family 1 Traditional CV Baseline & Forensic Features (Giant fig07!)
    s = prs.slides.add_slide(blank)
    header(s, "Topic 5 & 6 · Family 1 Baseline", "Traditional CV (M1 RBF-SVM): Top-15 Forensic Features", M3, 10)
    img_fit(s, FIG / "models/fig07_m1_feature_importance.png", 0.50, 1.12, 7.75, 5.65)
    stat_card(s, 8.48, 1.12, 4.35, 1.38, "74.39% Acc", "Test F1 = 0.7320 · AUC = 0.8177\nOutperforms Random Forest (0.714)", NAVY, 23)
    stat_card(s, 8.48, 2.70, 4.35, 1.38, "Top 6 = FFT", "High-Frequency Radial Bins\nDominate Forensic Importance", BLUE, 23)
    rect(s, 8.48, 4.28, 4.35, 2.48, WHITE, border=TEAL, rounded=True)
    txt(s, 8.70, 4.44, 3.92, 0.36, "Why Deep Learning Is Needed", size=14.0, bold=True, color=TEAL)
    bullets(s, 8.70, 4.88, 3.92, 1.78, [
        "Handcrafted cues miss modern GANs.",
        "1,921 errors on 7,500 test faces.",
        "Confirms FFT + texture signal exists.",
    ], size=13.0, space_after=9)

    # SLIDE 11 — 4-Model Baseline Benchmark Table + Learning Curves (fig08!)
    s = prs.slides.add_slide(blank)
    header(s, "Topic 6 · Baseline Benchmark", "4-Model Comparison Across All 3 Families (Test n = 7,500)", M3, 11)
    table(
        s, 0.50, 1.08, 12.33, 2.38,
        ["ID", "Model", "Family", "Size", "Test Acc", "Test F1", "ROC-AUC", "Latency"],
        [
            ["M1", "RBF-SVM (FFT+LBP)", "Traditional CV", "—", "74.39%", "0.7320", "0.8177", "18.9 ms (CPU)"],
            ["M2a", "ResNet-50 (Frozen)", "Classic CNN", "89.7 MB", "76.97%", "0.7702", "0.8499", "—"],
            ["M2b", "ResNet-50 (Fine-Tuned)", "Classic CNN", "89.7 MB", "91.31%", "0.9134", "0.9726", "6.30 ms (GPU)"],
            ["M3", "EfficientNet-B0", "Light CNN", "15.3 MB", "89.27%", "0.8896", "0.9595", "7.95 ms (GPU)"],
            ["M4", "ViT-B/16", "Transformer", "327.3 MB", "90.76%", "0.9058", "0.9695", "18.25 ms (GPU)"],
        ],
        [0.72, 2.85, 1.80, 1.25, 1.32, 1.26, 1.35, 1.78], size=11.4, hl={2}, ralign={3, 4, 5, 6, 7},
    )
    img_fit(s, FIG / "models/fig08_baseline_model_comparison.png", 0.50, 3.60, 12.33, 3.22)

    # SLIDE 12 — Model Trade-Offs: Why ResNet-50 Beats ViT & EfficientNet
    s = prs.slides.add_slide(blank)
    header(s, "Topic 6 · Architecture Trade-Offs", "Why Fine-Tuned ResNet-50 Wins Accuracy, Size & Speed", M3, 12)
    stat_card(s, 0.50, 1.18, 3.94, 1.78, "+14.3% F1", "Full Fine-Tuning (0.9134) vs\nFrozen ImageNet Probe (0.7702)", TEAL, 25)
    stat_card(s, 4.70, 1.18, 3.94, 1.78, "2.9× Faster", "ResNet-50 (6.30 ms) vs\nViT-B/16 (18.25 ms) on T4 GPU", BLUE, 25)
    stat_card(s, 8.89, 1.18, 3.94, 1.78, "3.6× Smaller", "89.7 MB vs ViT-B/16 (327.3 MB)\nWith Higher F1 (+0.76%)", NAVY, 25)

    cols_m3 = [
        ("CNN LOCAL ARTIFACT BIAS", TEAL, [
            "Convolutions capture subtle skin-pore & upsampling noise.",
            "Beats ViT-B/16 on Test Acc, F1, and ROC-AUC.",
            "Produces crisp spatial Grad-CAM overlays.",
        ]),
        ("LIGHTWEIGHT VS ACCURACY", BLUE, [
            "EfficientNet-B0 is tiny (15.3 MB) — great for edge.",
            "ResNet-50 gains +2.38% F1 for real banking precision.",
            "Selected as backbone for OPT-1, OPT-2 & OPT-3!",
        ]),
    ]
    cx = 0.50
    for hd, col, blt in cols_m3:
        rect(s, cx, 3.26, 6.00, 3.48, WHITE, border=BORDER, rounded=True)
        rect(s, cx, 3.26, 6.00, 0.48, col)
        txt(s, cx + 0.16, 3.33, 5.68, 0.34, hd, size=12.5, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        bullets(s, cx + 0.24, 3.92, 5.52, 2.65, blt, size=14.2, space_after=14)
        cx += 6.33

    # =========================================================================
    # MEMBER 4 — Odito Al Nafiu (Slides 13–17 · 5 slides)
    # =========================================================================

    # SLIDE 13 — OPT-1 & OPT-2 (AdamW + Robustness)
    s = prs.slides.add_slide(blank)
    header(s, "Topic 5 & 6 · Optimizations 1 & 2", "OPT-1 (AdamW + Cosine LR) & OPT-2 (Degradation Robustness)", M4, 13)
    img_fit(s, FIG / "models/fig09_robustness_before_after.png", 0.50, 1.12, 7.15, 5.65)
    stat_card(s, 7.90, 1.12, 4.93, 1.42, "91.3% → 93.8%", "OPT-1: AdamW + CosineLR + LS\nPeak ROC-AUC = 0.9810", TEAL)
    stat_card(s, 7.90, 2.74, 4.93, 1.42, "55.8% Degraded", "OPT-2: Heavy Blur + JPEG q=60\nDrops Both Models (0.71 AUC)", CRIMSON)
    rect(s, 7.90, 4.38, 4.93, 2.38, WHITE, border=BORDER, rounded=True)
    txt(s, 8.12, 4.52, 4.50, 0.34, "Why Heavy Blur Hurts Real Faces", size=14.0, bold=True, color=NAVY)
    bullets(s, 8.12, 4.92, 4.50, 1.75, [
        "Strong blur erases real skin pores.",
        "Blurred reals mimic smooth AI faces.",
        "Motivates capture sharpness gates.",
    ], size=13.5, space_after=8)

    # SLIDE 14 — OPT-3 Threshold Calibration (Giant ROC/PR Visual!)
    s = prs.slides.add_slide(blank)
    header(s, "Topic 5 & 6 · Optimization 3", "Validation-Calibrated e-KYC Thresholds (Zero Test Leakage)", M4, 14)
    img_fit(s, FIG / "models/fig10_threshold_pr_roc_curve.png", 0.50, 1.10, 12.33, 4.18)
    stat_card(s, 0.50, 5.44, 6.00, 1.38, "Balanced Mode (t = 0.49)", "Test Acc 93.37%  ·  F1 0.9331  ·  Recall 92.48%", TEAL)
    stat_card(s, 6.83, 5.44, 6.00, 1.38, "Strict Banking (t = 0.75)", "Precision 97.14%  ·  Only 2.59% FPR (97 / 3,750)", BLUE)

    # SLIDE 15 — Ablations, Confusion Matrices & Hardware Speed
    s = prs.slides.add_slide(blank)
    header(s, "Topic 6 · Ablation & Confusion Matrices", "Unseen-Generator Gap, Error Reduction & Hardware Speed", M4, 15)
    img_fit(s, FIG / "eval/fig11_confusion_matrices.png", 0.50, 1.12, 7.60, 4.95)
    txt(s, 0.50, 6.22, 7.60, 0.48, "74% Fewer Errors vs. Traditional CV Baseline (1,921 → 497 / 7,500)", size=13.0, bold=True, color=TEAL, align=PP_ALIGN.CENTER)
    stat_card(s, 8.35, 1.12, 4.48, 1.34, "94.3% → 56.8%", "ABL-1B Unseen-Gen Hold-Out\nUnseen SD 8.7% · StyleGAN3 28.2%", CRIMSON, 21)
    stat_card(s, 8.35, 2.66, 4.48, 1.18, "6.17 ms / img", "Kaggle T4 GPU (~162 FPS)", TEAL, 21)
    stat_card(s, 8.35, 4.04, 4.48, 1.18, "70.38 ms / img", "Standard CPU (~14.2 FPS)", BLUE, 21)
    rect(s, 8.35, 5.42, 4.48, 1.34, BLUE_LIGHT, border=BLUE, rounded=True)
    txt(s, 8.55, 5.56, 4.08, 1.06, "Takeaway: Continual retraining is vital as new generators emerge.", size=12.8, bold=True, color=NAVY)

    # SLIDE 16 — Per-Generator Detection Breakdown (Giant Horizontal Bar Chart!)
    s = prs.slides.add_slide(blank)
    header(s, "Topic 6 & 7 · Per-Generator Generalization", "Detection Rate Across All 13 Synthetic Generators", M4, 16)
    img_fit(s, FIG / "eval/fig12_per_generator_performance.png", 0.50, 1.10, 8.20, 5.68)
    stat_card(s, 8.95, 1.10, 3.88, 1.68, "98% – 100%", "Top 8 Generators Caught\nCIPS, StarGAN, SD, SFHQ...", TEAL, 22)
    stat_card(s, 8.95, 3.04, 3.88, 1.68, "94.27% Real", "Authentic Specificity @ t=0.49\n(97.41% @ Strict t=0.75)", BLUE, 22)
    stat_card(s, 8.95, 4.98, 3.88, 1.80, "74% – 81%", "Hardest: StyleGAN3, StyleGAN2\n& MAT Partial Inpainting", CRIMSON, 22)

    # SLIDE 17 — Grad-CAM Explainability & Failure-Case Taxonomy (2 Giant Square Visuals!)
    s = prs.slides.add_slide(blank)
    header(s, "Topic 7 · Explainability & Error Taxonomy", "Grad-CAM Visual Proof (Left) & 497 Failure Cases (Right)", M4, 17)
    img_fit(s, FIG / "xai/fig13_gradcam_correct_predictions.png", 0.50, 1.10, 6.02, 4.86)
    img_fit(s, FIG / "xai/fig14_failure_cases_fp_fn.png", 6.80, 1.10, 6.02, 4.86)
    rect(s, 0.50, 6.10, 6.02, 0.68, TEAL_LIGHT, border=TEAL, rounded=True)
    txt(s, 0.65, 6.17, 5.72, 0.54, "Grad-CAM (layer4): Focuses on eyes, skin micro-texture & hairline", size=11.8, bold=True, color=NAVY, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    rect(s, 6.80, 6.10, 6.02, 0.68, AMBER_LIGHT, border=AMBER, rounded=True)
    txt(s, 6.95, 6.17, 5.72, 0.54, "215 FP (soft-focus reals)  ·  282 FN (93.3% from top 5 photorealistic gens)", size=11.4, bold=True, color=AMBER, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # =========================================================================
    # MEMBER 5 — Ishrat Jahan (Slides 18–21 · 4 slides)
    # =========================================================================

    # SLIDE 18 — End-to-End Deployed Architecture & Verified System KPIs
    s = prs.slides.add_slide(blank)
    header(s, "Topic 8 · Deployed Vision System", "End-to-End e-KYC Pipeline Architecture & Verified KPIs", M5, 18)
    stages = [
        ("1. Validator", "Blocks bad files\n& corrupt bytes", NAVY),
        ("2. Face Crop", "OpenCV +25%\nRejects non-face", NAVY_MID),
        ("3. ResNet-50", "224×224 RGB\n13-Gen Trained", TEAL),
        ("4. Calibration", "3 Risk Tiers\nt=0.49 / t=0.75", BLUE),
        ("5. XAI Proof", "Grad-CAM +\n2D FFT Map", TEAL),
    ]
    sx = 0.50
    for idx, (st_hd, st_bd, col) in enumerate(stages):
        rect(s, sx, 1.18, 2.22, 2.08, WHITE, border=col, rounded=True, lw=1.4)
        rect(s, sx, 1.18, 2.22, 0.50, col)
        txt(s, sx + 0.06, 1.26, 2.10, 0.34, st_hd, size=12.0, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        txt(s, sx + 0.10, 1.84, 2.02, 1.24, st_bd, size=12.5, color=TEXT_DARK, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        if idx < 4:
            txt(s, sx + 2.24, 1.98, 0.28, 0.45, "→", size=20, bold=True, color=TEAL, align=PP_ALIGN.CENTER)
        sx += 2.53

    txt(s, 0.50, 3.62, 12.3, 0.40, "Verified System KPIs (Canonical Test n = 7,500 & Local CPU UAT)", size=15.0, bold=True, color=NAVY)
    stat_card(s, 0.50, 4.18, 2.92, 2.48, "93.75%", "Peak Clean Accuracy\n0.9810 ROC-AUC (OPT-1)", TEAL, 25)
    stat_card(s, 3.64, 4.18, 2.92, 2.48, "97.14%", "Strict Banking Precision\nOnly 2.59% FPR (t=0.75)", BLUE, 25)
    stat_card(s, 6.78, 4.18, 2.92, 2.48, "70.4 ms", "CPU Model Latency\n203–347 ms End-to-End", NAVY, 25)
    stat_card(s, 9.91, 4.18, 2.92, 2.48, "8 / 8 PASS", "Automated App UAT\nLive on HF Spaces", TEAL, 25)

    # SLIDE 19 — Live Working App Demo (Stacked Wide Strips + Verdict Cards!)
    s = prs.slides.add_slide(blank)
    header(s, "Topic 8 · Live Working Vision Application", "Live e-KYC Demo: Real Approval vs. AI Fraud Detection", M5, 19)
    rect(s, 0.50, 1.08, 12.33, 0.54, NAVY, rounded=True)
    txt(s, 0.65, 1.13, 12.0, 0.44, f"LIVE DEMO:  {LIVE_URL}   |   Local Backup: streamlit run 07_app/app.py", size=12.0, bold=True, color=WHITE, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    img_fit(s, FIG / "app/fig16_app_real_prediction.png", 0.50, 1.78, 8.75, 2.42)
    stat_card(s, 9.45, 1.78, 3.38, 2.42, "0.14% Fake", "Authentic Real Face (T01)\nLOW RISK · Auto-Approve\n237 ms End-to-End CPU", TEAL, 22)
    img_fit(s, FIG / "app/fig17_app_fake_prediction_gradcam.png", 0.50, 4.38, 8.75, 2.42)
    stat_card(s, 9.45, 4.38, 3.38, 2.42, "99.80% Fake", "Stable Diffusion (T03)\nHIGH RISK · Flag & Reject\n281 ms + Grad-CAM & FFT", CRIMSON, 22)

    # SLIDE 20 — Edge-Case Safety & 8/8 Automated UAT Verification
    s = prs.slides.add_slide(blank)
    header(s, "Topic 8 · Reliability & Testing", "Graceful Invalid-Input Rejection & 8/8 Automated UAT", M5, 20)
    img_fit(s, FIG / "app/fig18_app_invalid_input_handling.png", 0.50, 1.10, 12.33, 3.05)
    table(
        s, 0.50, 4.34, 8.40, 2.44,
        ["Tests", "UAT Verification Scenario", "Observed Result", "Status"],
        [
            ["T01–T02", "Authentic Human Faces (Real)", "P(Fake) 0.14%–0.22% · LOW RISK · 237–347 ms", "PASS"],
            ["T03–T04", "AI Faces (Stable Diffusion & StyleGAN2)", "P(Fake) 99.76%–99.80% · HIGH RISK · 203–281 ms", "PASS"],
            ["T05–T07", "Non-Face, .txt/.pdf & Corrupt 0-Byte Files", "Clean warning / error banner (zero crashes)", "PASS"],
            ["T08", "Tiny 24×24 Image & Strict Mode (t=0.75)", "Tiny rejected; strict banking threshold verified", "PASS"],
        ],
        [1.10, 2.85, 3.60, 0.85], size=10.8, hl={0, 1, 2, 3}, ralign={3},
    )
    stat_card(s, 9.15, 4.34, 3.68, 2.44, "8 / 8 PASS", "pytest test_app_pipeline.py\nZero Crashes · Zero Data Saved\nDeployed Live on HF Spaces", TEAL, 24)

    # SLIDE 21 — Industry Value, Honest Limitations & Future Work
    s = prs.slides.add_slide(blank)
    header(s, "Topic 9 · Industry Impact & Roadmap", "Industry Benefits, Honest Limitations & Future Work", M5, 21)
    cols = [
        ("INDUSTRY BENEFITS", TEAL, [
            "97.14% strict e-KYC precision (2.59% FPR).",
            "70.4 ms CPU latency — no GPU server needed.",
            "Grad-CAM + 2D FFT visual audit trail.",
            "Privacy-first: zero user portraits stored.",
        ]),
        ("HONEST LIMITATIONS", CRIMSON, [
            "Heavy blur + JPEG q=60 drops acc to 55.8%.",
            "Unseen generators drop acc to 56.8%.",
            "StyleGAN3 & MAT inpainting remain hardest.",
            "Real web-corpus demographic skew exists.",
        ]),
        ("FUTURE ROADMAP", BLUE, [
            "Dual-stream Spatial + FFT frequency fusion.",
            "Pre-inference Laplacian sharpness gate.",
            "Continual updates for new generators.",
            "FairFace subgroup fairness & liveness checks.",
        ]),
    ]
    cx = 0.50
    for hd, col, blt in cols:
        rect(s, cx, 1.24, 3.94, 5.44, WHITE, border=BORDER, rounded=True)
        rect(s, cx, 1.24, 3.94, 0.54, col)
        txt(s, cx + 0.10, 1.32, 3.74, 0.36, hd, size=13.0, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        bullets(s, cx + 0.18, 1.98, 3.58, 4.50, blt, size=13.8, space_after=14)
        cx += 4.19

    # =========================================================================
    # ALL 5 MEMBERS — Closing Slide (Slide 22 · 1 slide)
    # =========================================================================

    # SLIDE 22 — Team Contributions & AI Usage Declaration
    s = prs.slides.add_slide(blank)
    header(s, "Topic 10 · Governance & Compliance", "Individual Contributions & AI Usage Declaration (< 25%)", ALL5, 22)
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
    print(f"[PASS] Saved {OUT_PPTX} ({TOTAL} slides, Balanced Visual-First Big-Font Edition)!")


if __name__ == "__main__":
    build_deck()
