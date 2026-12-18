"""STEP-020: Generate executive-grade 15-slide 16:9 PowerPoint presentation for GROUP 08.

- Clean white Title / Introduction slide with full 5-member roster
- No top-right "Speaker:" box (full-width clean titles)
- Highlighted per-slide presenter Name & Full Student ID pill in the footer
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
OUT_PPTX = REPO_ROOT / "09_presentation/GROUP08_CV_Presentation.pptx"
FIG = REPO_ROOT / "06_evaluation/figures"

# Color Palette (Clean White / Executive Academic & Industry Theme)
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

FONT_FAMILY = "Segoe UI"
TOTAL_SLIDES = 16

TEAM = [
    ("Member 1", "Md Assaduzzaman", "0242310005101233", "Problem, DS0001 audit, license & leak-free splits", "20%"),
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


def set_slide_bg(slide, color: RGBColor) -> None:
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(slide, x, y, w, h, fill_color: RGBColor, border_color: RGBColor | None = None, rounded: bool = False):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill_color
    if border_color is not None:
        shp.line.color.rgb = border_color
        shp.line.width = Pt(0.85)
    else:
        shp.line.fill.background()
    if rounded:
        try:
            shp.adjustments[0] = 0.08
        except Exception:
            pass
    return shp


def add_textbox(
    slide,
    x,
    y,
    w,
    h,
    text: str,
    *,
    size: float = 12,
    bold: bool = False,
    color: RGBColor = TEXT_DARK,
    align=PP_ALIGN.LEFT,
    valign=MSO_ANCHOR.TOP,
    italic: bool = False,
):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.name = FONT_FAMILY
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    return tb


def add_bullets(
    slide,
    x,
    y,
    w,
    h,
    items: Sequence[tuple[str, str] | str],
    *,
    size: float = 11.5,
    color: RGBColor = TEXT_DARK,
    space_after: float = 5.5,
    lead_color: RGBColor = NAVY,
):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.06)
    tf.margin_right = Inches(0.06)
    tf.margin_top = Inches(0.03)
    tf.margin_bottom = Inches(0.03)
    for idx, item in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.line_spacing = 1.15
        if isinstance(item, tuple):
            lead, body = item
            r0 = p.add_run()
            r0.text = "▪  " + lead + " "
            r0.font.name = FONT_FAMILY
            r0.font.size = Pt(size)
            r0.font.bold = True
            r0.font.color.rgb = lead_color
            r1 = p.add_run()
            r1.text = body
            r1.font.name = FONT_FAMILY
            r1.font.size = Pt(size)
            r1.font.color.rgb = color
        else:
            r = p.add_run()
            r.text = "▪  " + item
            r.font.name = FONT_FAMILY
            r.font.size = Pt(size)
            r.font.color.rgb = color
    return tb


def add_image_fit(slide, img_path: Path, x: float, y: float, max_w: float, max_h: float, frame: bool = True):
    assert img_path.is_file(), f"Missing image: {img_path}"
    with Image.open(img_path) as im:
        iw, ih = im.size
    ratio = iw / ih
    box_ratio = max_w / max_h
    if ratio >= box_ratio:
        w = max_w
        h = max_w / ratio
    else:
        h = max_h
        w = max_h * ratio
    left = x + (max_w - w) / 2.0
    top = y + (max_h - h) / 2.0
    if frame:
        add_rect(slide, left - 0.03, top - 0.03, w + 0.06, h + 0.06, WHITE, border_color=BORDER)
    return slide.shapes.add_picture(str(img_path), Inches(left), Inches(top), width=Inches(w), height=Inches(h))


def add_table(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    headers: Sequence[str],
    rows: Sequence[Sequence[str]],
    col_widths: Sequence[float] | None = None,
    *,
    font_size: float = 9.5,
    header_bg: RGBColor = NAVY,
    highlight_rows: set[int] | None = None,
    right_align_cols: set[int] | None = None,
):
    n_rows = len(rows) + 1
    n_cols = len(headers)
    shape = slide.shapes.add_table(n_rows, n_cols, Inches(x), Inches(y), Inches(w), Inches(h))
    tbl = shape.table
    if col_widths:
        for i, cw in enumerate(col_widths):
            tbl.columns[i].width = Inches(cw)

    highlight_rows = highlight_rows or set()
    right_align_cols = right_align_cols or set()

    for c, h_text in enumerate(headers):
        cell = tbl.cell(0, c)
        cell.fill.solid()
        cell.fill.fore_color.rgb = header_bg
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.RIGHT if c in right_align_cols else PP_ALIGN.LEFT
        r = p.add_run()
        r.text = h_text
        r.font.name = FONT_FAMILY
        r.font.size = Pt(font_size)
        r.font.bold = True
        r.font.color.rgb = WHITE

    for r_idx, row in enumerate(rows):
        is_hl = r_idx in highlight_rows
        bg = TEAL_LIGHT if is_hl else (WHITE if r_idx % 2 == 0 else ROW_ALT)
        for c, val in enumerate(row):
            cell = tbl.cell(r_idx + 1, c)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.RIGHT if c in right_align_cols else PP_ALIGN.LEFT
            r = p.add_run()
            r.text = str(val)
            r.font.name = FONT_FAMILY
            r.font.size = Pt(font_size)
            r.font.bold = is_hl or (c == 0)
            r.font.color.rgb = TEAL if (is_hl and c == 0) else TEXT_DARK
    return shape


def add_presenter_footer(slide, presenter: tuple[str, str], slide_num: int) -> None:
    """Clean highlighted footer displaying ONLY the active slide's presenter Name & Full ID."""
    name, sid = presenter
    add_rect(slide, 0.50, 7.00, 12.33, 0.015, BORDER)

    # Highlighted presenter badge pill (Navy accent bar + crisp teal-tinted highlight box)
    pill_w = 5.60 if slide_num < TOTAL_SLIDES else 6.60
    add_rect(slide, 0.50, 7.07, pill_w, 0.34, TEAL_LIGHT, border_color=TEAL, rounded=True)
    add_rect(slide, 0.50, 7.07, 0.10, 0.34, TEAL)

    tb = slide.shapes.add_textbox(Inches(0.66), Inches(7.08), Inches(pill_w - 0.20), Inches(0.32))
    tf = tb.text_frame
    tf.word_wrap = False
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    r_name = p.add_run()
    r_name.text = name
    r_name.font.name = FONT_FAMILY
    r_name.font.size = Pt(10.0)
    r_name.font.bold = True
    r_name.font.color.rgb = NAVY

    r_sep = p.add_run()
    r_sep.text = "   |   ID: " if slide_num < TOTAL_SLIDES else "   |   "
    r_sep.font.name = FONT_FAMILY
    r_sep.font.size = Pt(9.5)
    r_sep.font.bold = True
    r_sep.font.color.rgb = TEAL

    r_id = p.add_run()
    r_id.text = sid
    r_id.font.name = "Consolas" if slide_num < TOTAL_SLIDES else FONT_FAMILY
    r_id.font.size = Pt(10.0 if slide_num < TOTAL_SLIDES else 9.0)
    r_id.font.bold = True
    r_id.font.color.rgb = TEAL

    # Right side: GROUP 08 + slide number
    add_textbox(
        slide, 9.80, 7.09, 3.03, 0.30,
        f"GROUP 08   ·   {slide_num} / {TOTAL_SLIDES}",
        size=9.5, bold=True, color=TEXT_MUTED, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE,
    )


def add_header(slide, kicker: str, title: str, presenter: tuple[str, str], slide_num: int) -> None:
    set_slide_bg(slide, BG_LIGHT)
    add_rect(slide, 0, 0, 13.333, 0.07, NAVY)
    add_rect(slide, 0, 0, 3.2, 0.07, TEAL)
    # Full-width clean header (NO top-right Speaker box!)
    add_textbox(slide, 0.50, 0.16, 12.33, 0.24, kicker.upper(), size=8.8, bold=True, color=TEAL)
    add_textbox(slide, 0.50, 0.40, 12.33, 0.48, title, size=20.0, bold=True, color=NAVY)
    add_rect(slide, 0.50, 0.94, 12.33, 0.018, BORDER)
    add_presenter_footer(slide, presenter, slide_num)


def add_kpi_card(slide, x, y, w, h, value: str, label: str, accent: RGBColor = TEAL):
    add_rect(slide, x, y, w, h, WHITE, border_color=BORDER, rounded=True)
    add_rect(slide, x, y, 0.08, h, accent)
    add_textbox(slide, x + 0.16, y + 0.06, w - 0.22, h * 0.46, value, size=18.0, bold=True, color=accent)
    add_textbox(slide, x + 0.16, y + h * 0.50, w - 0.22, h * 0.48, label, size=8.5, color=TEXT_MUTED)


def build_deck() -> None:
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # ==========================================================================
    # SLIDE 1 — Clean White Introduction / Cover Slide (Title, Course & Instructor)
    # ==========================================================================
    s1 = prs.slides.add_slide(blank)
    set_slide_bg(s1, WHITE)
    add_rect(s1, 0, 0, 13.333, 0.10, NAVY)
    add_rect(s1, 0, 0, 3.8, 0.10, TEAL)

    # University / Department eyebrow
    add_textbox(
        s1, 0.60, 0.44, 12.1, 0.30,
        "DAFFODIL INTERNATIONAL UNIVERSITY  ·  DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING",
        size=10.0, bold=True, color=TEAL,
    )
    add_rect(s1, 0.60, 0.80, 4.35, 0.34, TEAL_LIGHT, border_color=TEAL, rounded=True)
    add_textbox(s1, 0.68, 0.84, 4.20, 0.26, "FALL 2026  |  COMPUTER VISION PROJECT  |  GROUP 08", size=9.0, bold=True, color=TEAL, align=PP_ALIGN.CENTER)

    # Main Project Title
    add_textbox(
        s1, 0.60, 1.38, 12.1, 1.48,
        "AI-Generated Face Detection for Digital Identity\nVerification (e-KYC) and Fraud Prevention",
        size=34, bold=True, color=NAVY,
    )
    add_textbox(
        s1, 0.60, 2.94, 12.1, 0.42,
        "Industry Domain: Cybersecurity (Finance & Banking e-KYC Fraud Defense)   ·   "
        "Single Multi-Generator Dataset: DS0001 (ArtiFact 50,000 Faces, 13 Generators, MIT License)",
        size=11.5, color=TEXT_MUTED,
    )
    add_rect(s1, 0.60, 3.48, 12.13, 0.02, BORDER)

    # Two clean executive cards on white canvas: Course Information & Course Instructor
    add_rect(s1, 0.60, 3.76, 5.90, 2.86, BG_LIGHT, border_color=BORDER, rounded=True)
    add_rect(s1, 0.60, 3.76, 5.90, 0.42, NAVY)
    add_textbox(s1, 0.80, 3.83, 5.50, 0.28, "COURSE INFORMATION", size=10.5, bold=True, color=WHITE)
    add_bullets(s1, 0.78, 4.32, 5.54, 2.20, [
        ("Course:", "Computer Vision (Project-Based Assignment & Presentation)"),
        ("Semester:", "Fall 2026"),
        ("Group:", "GROUP 08 (5 Students)"),
        ("Department:", "Department of Computer Science and Engineering"),
        ("Faculty:", "Faculty of Science and Information Technology"),
        ("University:", "Daffodil International University"),
    ], size=10.5, space_after=5.0)

    add_rect(s1, 6.83, 3.76, 5.90, 2.86, BG_LIGHT, border_color=TEAL, rounded=True)
    add_rect(s1, 6.83, 3.76, 5.90, 0.42, TEAL)
    add_textbox(s1, 7.03, 3.83, 5.50, 0.28, "COURSE INSTRUCTOR", size=10.5, bold=True, color=WHITE)
    add_textbox(s1, 7.03, 4.32, 5.50, 0.36, "Mr. Md. Shahriar Shakil", size=16.5, bold=True, color=NAVY)
    add_textbox(s1, 7.03, 4.68, 5.50, 0.28, "Lecturer (Senior Scale)", size=11.0, bold=True, color=TEAL)
    add_bullets(s1, 7.01, 5.05, 5.54, 1.48, [
        ("Department:", "Department of Computer Science and Engineering"),
        ("Faculty:", "Faculty of Science and Information Technology"),
        ("Institution:", "Daffodil International University"),
        ("E-mail:", "shakil.cse@diu.edu.bd"),
    ], size=10.2, space_after=4.5, lead_color=TEAL)
    add_presenter_footer(s1, M1, 1)

    # ==========================================================================
    # SLIDE 2 — Team Members & Presentation Overview (Topic 1)
    # ==========================================================================
    s2_team = prs.slides.add_slide(blank)
    add_header(s2_team, "Topic 1 · Team Roster & Contents", "GROUP 08 Team Members & Presentation Contents", M1, 2)

    add_textbox(s2_team, 0.50, 1.08, 12.33, 0.28, "Project Team Roster (GROUP 08 — Exactly 5 Members)", size=12.5, bold=True, color=NAVY)
    add_table(
        s2_team, 0.50, 1.40, 12.33, 2.60,
        headers=["Role", "Student Full Name", "Full Student ID", "Primary Technical Ownership", "Slides"],
        rows=[
            ("Member 1", "Md Assaduzzaman", "0242310005101233", "Industry problem, DS0001 audit, MIT license & leak-free splits", "1–4"),
            ("Member 2", "Khadijatul Kobra Keya", "0242310005101223", "Visual EDA (fig01–05), preprocessing & training-only augmentation", "5–6"),
            ("Member 3", "Mymuna Ibnat Priota", "0242310005101804", "4 vision models across 3 families (M1–M4) & baseline benchmark", "7–8"),
            ("Member 4", "Odito Al Nafiu", "0242310005101253", "OPT-1..3, ablations, 13-gen eval, Grad-CAM, FFT & failure analysis", "9–13"),
            ("Member 5", "Ishrat Jahan", "0242310005101164", "Streamlit/Gradio e-KYC app, face-crop, 8/8 UAT & HF Spaces deploy", "14–15"),
        ],
        col_widths=[1.15, 2.75, 2.15, 5.28, 1.00],
        font_size=10.0,
        header_bg=NAVY,
        right_align_cols={4},
    )

    # Presentation Contents / Roadmap Cards (5 clean blocks)
    add_textbox(s2_team, 0.50, 4.16, 12.33, 0.28, "Presentation Contents & Structure", size=12.5, bold=True, color=NAVY)
    agenda = [
        ("01 · Problem & Data", "Slides 3–4\ne-KYC fraud threat,\nKPIs & DS0001 50k", NAVY),
        ("02 · EDA & Splits", "Slides 5–6\nBlur/FFT forensics,\n70/15/15 splits & aug", NAVY_MID),
        ("03 · 4 Vision Models", "Slides 7–8\nTraditional CV, CNNs\n& ViT-B/16 baseline", TEAL),
        ("04 · Opt, Abl & XAI", "Slides 9–13\nOPT-1..3, unseen-gen,\nGrad-CAM & errors", BLUE),
        ("05 · Live App & Gov", "Slides 14–16\nHF Spaces live demo,\nimpact & AI policy", TEAL),
    ]
    ax = 0.50
    for idx, (atitle, abody, acol) in enumerate(agenda):
        add_rect(s2_team, ax, 4.50, 2.34, 1.48, WHITE, border_color=acol, rounded=True)
        add_rect(s2_team, ax, 4.50, 2.34, 0.36, acol)
        add_textbox(s2_team, ax + 0.06, 4.54, 2.22, 0.28, atitle, size=9.6, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        add_textbox(s2_team, ax + 0.08, 4.92, 2.18, 0.98, abody, size=9.3, color=TEXT_DARK, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        ax += 2.50

    # Live URLs Bar
    add_rect(s2_team, 0.50, 6.14, 12.33, 0.72, WHITE, border_color=TEAL, rounded=True)
    add_rect(s2_team, 0.50, 6.14, 0.10, 0.72, TEAL)
    add_textbox(
        s2_team, 0.72, 6.20, 11.95, 0.60,
        f"Live App (Hugging Face Spaces):  {LIVE_URL}\n"
        f"Source Code & Full Reproducible Evidence:  {REPO_URL}",
        size=9.8, bold=False, color=NAVY,
    )

    # ==========================================================================
    # SLIDE 3 — Industry Problem, Objectives & Proposed CV Solution (Topic 2)
    # ==========================================================================
    s2 = prs.slides.add_slide(blank)
    add_header(s2, "Topic 2 · Industry Motivation & Architecture", "Industry Problem, Stakeholders & Proposed e-KYC Solution", M1, 3)

    add_rect(s2, 0.50, 1.12, 6.05, 3.40, WHITE, border_color=BORDER, rounded=True)
    add_textbox(s2, 0.70, 1.24, 5.65, 0.32, "Real-World Cybersecurity Problem (e-KYC Fraud)", size=13.5, bold=True, color=NAVY)
    add_bullets(s2, 0.70, 1.62, 5.65, 2.80, [
        ("Threat:", "Banks, fintechs, and telecoms rely on selfie/portrait e-KYC onboarding; modern GAN & Diffusion models generate photorealistic fake identities at zero cost."),
        ("Why Metadata Fails:", "EXIF metadata is stripped during upload and human reviewers perform near chance on StyleGAN/Diffusion faces."),
        ("Stakeholders:", "e-KYC fraud analysts, digital banking onboarding teams, trust & safety engineers, and compliance auditors."),
        ("Core Objective:", "Build a fast, calibrated, explainable CV screener that catches synthetic faces while minimizing false rejection of real users."),
    ], size=11.0)

    add_rect(s2, 6.75, 1.12, 6.08, 3.40, WHITE, border_color=BORDER, rounded=True)
    add_textbox(s2, 6.95, 1.24, 5.68, 0.32, "Target KPIs vs. Achieved Outcomes", size=13.5, bold=True, color=NAVY)
    add_table(
        s2, 6.95, 1.66, 5.68, 2.68,
        headers=["Industry KPI", "Target", "Achieved (Verified)"],
        rows=[
            ["Test F1 / ROC-AUC", "≥ 0.92 / ≥ 0.96", "0.9331 / 0.9796 (OPT-1: 0.9810)"],
            ["Strict Banking Precision", "High Precision", "97.14% @ 2.59% FPR (t = 0.75)"],
            ["CPU Inference Latency", "< 500 ms / img", "70.4 ms model (203–347 ms E2E)"],
            ["Analyst Explainability", "Visual evidence", "Grad-CAM + 2D FFT per portrait"],
            ["Live Deployment", "Working App", "Live HF Spaces + 8/8 UAT PASS"],
        ],
        col_widths=[1.95, 1.40, 2.33],
        font_size=9.5,
        highlight_rows={0, 1},
    )

    add_textbox(s2, 0.50, 4.70, 12.3, 0.30, "Proposed End-to-End Computer Vision Pipeline", size=13.0, bold=True, color=NAVY)
    stages = [
        ("1. Input Validator", "Rejects invalid ext,\ncorrupt, 0-byte, >15MB", NAVY),
        ("2. Face Detector", "OpenCV crop (+25%)\nRejects non-faces", NAVY_MID),
        ("3. ResNet-50 (OPT-2)", "224×224 RGB tensor\nTrained on 13 gens", TEAL),
        ("4. e-KYC Calibration", "Low (<0.35) / Review\nHigh Risk (≥0.75)", BLUE),
        ("5. Visual Forensics", "Grad-CAM layer4 +\n2D FFT Spectrum", TEAL),
    ]
    sx = 0.50
    for idx, (st_title, st_body, st_col) in enumerate(stages):
        add_rect(s2, sx, 5.08, 2.26, 1.65, WHITE, border_color=st_col, rounded=True)
        add_rect(s2, sx, 5.08, 2.26, 0.42, st_col)
        add_textbox(s2, sx + 0.06, 5.14, 2.14, 0.30, st_title, size=10.0, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        add_textbox(s2, sx + 0.08, 5.58, 2.10, 1.05, st_body, size=9.8, color=TEXT_DARK, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        if idx < len(stages) - 1:
            add_textbox(s2, sx + 2.27, 5.65, 0.24, 0.45, "→", size=18, bold=True, color=TEAL, align=PP_ALIGN.CENTER)
        sx += 2.52

    # ==========================================================================
    # SLIDE 3 — Dataset, License & Sample Visualizations (Topic 3)
    # ==========================================================================
    s3 = prs.slides.add_slide(blank)
    add_header(s3, "Topic 3 · Dataset & Annotations", "Dataset Overview: DS0001 (ArtiFact Face Subset — 50,000 Images)", M1, 4)

    add_table(
        s3, 0.50, 1.12, 5.75, 4.35,
        headers=["Dataset Property", "Verified Specification"],
        rows=[
            ["Source & Citation", "ArtiFact Face Subset (Rahman et al., IEEE ICIP 2023)"],
            ["Storage Tier", "Kaggle: isthisdeception/ds0001-artifact-face-subset"],
            ["License & Rights", "MIT License (permissive academic & app use)"],
            ["Total Images", "50,000 RGB JPEG faces (200 × 200 px, ratio 1.0)"],
            ["Class Balance", "Exact 50/50 — 25,000 Real (0) / 25,000 Fake (1)"],
            ["Synthetic Diversity", "13 generators (~1,923 each): GANs, Diffusion,\nTransformers, Neural Inpainting & 3D Synthetics"],
            ["Integrity Audit", "0 corrupt files, 0 nulls, 0 duplicate MD5 hashes"],
            ["Annotation Schema", "image_id, rel_path, label, generator, width/height, md5"],
        ],
        col_widths=[1.85, 3.90],
        font_size=9.5,
        highlight_rows={4, 5},
    )

    add_rect(s3, 0.50, 5.60, 5.75, 1.26, AMBER_LIGHT, border_color=AMBER, rounded=True)
    add_textbox(s3, 0.66, 5.68, 5.45, 0.26, "Domain-Alignment Design Insight", size=10.5, bold=True, color=AMBER)
    add_textbox(
        s3, 0.66, 5.95, 5.45, 0.85,
        "Because DS0001 consists of tightly cropped 200×200 faces, deploying a raw classifier on uncropped selfies fails. "
        "We solve this in production via automatic OpenCV face detection + 25% margin cropping.",
        size=9.8, color=TEXT_DARK,
    )

    add_image_fit(s3, FIG / "eda/fig02_sample_grid_real_vs_fake.png", 6.45, 1.12, 6.38, 5.45)
    add_textbox(s3, 6.45, 6.62, 6.38, 0.30, "Fig 02: 4 Real human faces (top row) vs. 12 distinct AI generators in DS0001.", size=8.8, italic=True, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

    # ==========================================================================
    # SLIDE 4 — Visual EDA (Topic 3 & 4)
    # ==========================================================================
    s4 = prs.slides.add_slide(blank)
    add_header(s4, "Topic 3 · Visual Exploratory Data Analysis", "Class Balance, 13-Generator Spread & Environmental Variations", M2, 5)

    add_image_fit(s4, FIG / "eda/fig01_class_generator_distribution.png", 0.50, 1.10, 7.25, 2.85)
    add_image_fit(s4, FIG / "eda/fig03_environmental_variations.png", 0.50, 4.08, 7.25, 2.80)

    add_kpi_card(s4, 7.98, 1.10, 2.35, 1.08, "50 / 50%", "Balanced Real & Fake\nAcross Train/Val/Test", TEAL)
    add_kpi_card(s4, 10.48, 1.10, 2.35, 1.08, "1.84× Gap", "Laplacian Sharpness\nReal 0.0085 vs 0.0046", BLUE)

    add_rect(s4, 7.98, 2.32, 4.85, 4.56, WHITE, border_color=BORDER, rounded=True)
    add_textbox(s4, 8.16, 2.44, 4.50, 0.32, "Key EDA Findings (Stratified n = 4,000)", size=12.5, bold=True, color=NAVY)
    add_bullets(s4, 8.16, 2.84, 4.50, 3.90, [
        ("Identical Illumination:", "Mean brightness is nearly identical (Real 0.458 ± 0.109 vs. Fake 0.449 ± 0.110) — naive color/brightness thresholds cannot separate classes."),
        ("Micro-Texture Smoothing:", "Real portraits show nearly 2× higher median Laplacian sharpness (0.00847 vs. 0.00459), revealing synthetic skin over-smoothing."),
        ("Real-World Variations:", "Data-driven extremes (Fig 03) confirm strong diversity in dark/bright lighting, soft focus blur, contrast, and warm/cool color casts."),
        ("Implication for Modeling:", "Requires both spectral/texture cues and deep spatial representations trained across all 13 generator families."),
    ], size=10.5, space_after=7)

    # ==========================================================================
    # SLIDE 5 — Frequency Forensics, Splits & Augmentation (Topic 4)
    # ==========================================================================
    s5 = prs.slides.add_slide(blank)
    add_header(s5, "Topic 4 · Preprocessing, Augmentation & Splits", "Spectral Forensics, Leak-Free Splits & Training-Only Augmentation", M2, 6)

    add_image_fit(s5, FIG / "eda/fig05_average_fft_spectrum.png", 0.50, 1.10, 12.33, 2.45)
    add_textbox(
        s5, 0.50, 3.60, 12.33, 0.28,
        "Fig 05 (2D FFT High-Freq Tail r=70–99 px): Real = 1.488  |  All Fakes = 1.266  |  StyleGAN2 = 1.391  |  Stable Diffusion = 1.778 (divergent spectral signatures!)",
        size=9.2, bold=True, color=NAVY_MID, align=PP_ALIGN.CENTER,
    )

    add_rect(s5, 0.50, 3.96, 5.50, 2.95, WHITE, border_color=BORDER, rounded=True)
    add_textbox(s5, 0.68, 4.06, 5.15, 0.30, "Leak-Free Splits & Preprocessing Rules", size=12.0, bold=True, color=NAVY)
    add_bullets(s5, 0.68, 4.42, 5.15, 2.40, [
        ("Canonical Split (70 / 15 / 15):", "35,000 Train / 7,500 Val / 7,500 Test — jointly stratified by (label, generator), verified 0 overlap on image_id, rel_path & MD5."),
        ("Unseen-Gen Ablation Split:", "Holds out stable_diffusion + stylegan3 exclusively in test (0 samples in train/val)."),
        ("Deterministic Eval Pipeline:", "RGB enforcement → 224×224 bicubic resize → ImageNet normalization (verified 7/7 pytest PASS)."),
        ("Training-Only Augmentation:", "Basic (RandomFlip) for baselines; Robust (JPEG q=40–95 + Gaussian Blur + Color Jitter) strictly on Train."),
    ], size=9.8, space_after=4.5)

    add_image_fit(s5, FIG / "eda/fig06_augmentation_preview.png", 6.20, 3.96, 6.63, 2.65)
    add_textbox(s5, 6.20, 6.65, 6.63, 0.26, "Fig 06: Visual verification of deterministic eval resize vs. training-only robust augmentations.", size=8.6, italic=True, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

    # ==========================================================================
    # SLIDE 6 — Vision Architectures (Topic 5)
    # ==========================================================================
    s6 = prs.slides.add_slide(blank)
    add_header(s6, "Topic 5 · Vision Architectures & Baselines", "4 Meaningful Vision Models Across 3 Distinct Architectural Families", M3, 7)

    cards = [
        ("FAMILY 1 · TRADITIONAL CV", "M1: Handcrafted Forensics", NAVY, [
            ("46 Forensic Features:", "16-bin 2D FFT radial spectrum + 10-bin uniform LBP + 12 RGB/YCbCr stats + 8 Laplacian/Sobel/corr."),
            ("Classifiers:", "Random Forest (300 trees) vs. RBF-SVM (StandardScaler fitted on Train only)."),
            ("Role:", "Interpretable non-DL baseline (18.9 ms CPU); zero pre-trained weights."),
        ]),
        ("FAMILY 2 · CONVOLUTIONAL (CNNs)", "M2: ResNet-50  &  M3: EfficientNet-B0", TEAL, [
            ("M2a Frozen Probe (4.1k params):", "ImageNet-1K ResNet-50 frozen backbone — isolates pre-trained baseline."),
            ("M2b Fine-Tuned (23.5M, 89.7 MB):", "Full end-to-end fine-tuning (Adam 1e-4, AMP, 5 epochs) — team training."),
            ("M3 EfficientNet-B0 (4.0M, 15.3 MB):", "6× smaller compound-scaled CNN testing edge/server efficiency trade-off."),
        ]),
        ("FAMILY 3 · VISION TRANSFORMER", "M4: ViT-B/16 (Self-Attention)", BLUE, [
            ("Architecture (85.8M, 327.3 MB):", "16×16 patch embeddings + global multi-head self-attention (timm)."),
            ("Training Setup:", "ImageNet-1K pretrained, fine-tuned with Adam (lr=3e-5, batch 32, AMP, 5 epochs)."),
            ("Role:", "Evaluates whether global spatial attention outperforms local CNN texture filters."),
        ]),
    ]
    cx = 0.50
    for kicker, heading, col, blts in cards:
        add_rect(s6, cx, 1.12, 3.94, 3.05, WHITE, border_color=BORDER, rounded=True)
        add_rect(s6, cx, 1.12, 3.94, 0.30, col)
        add_textbox(s6, cx + 0.12, 1.15, 3.70, 0.24, kicker, size=8.5, bold=True, color=WHITE)
        add_textbox(s6, cx + 0.14, 1.48, 3.66, 0.34, heading, size=12.0, bold=True, color=NAVY)
        add_bullets(s6, cx + 0.12, 1.86, 3.70, 2.22, blts, size=9.6, space_after=4.5)
        cx += 4.19

    add_image_fit(s6, FIG / "models/fig07_m1_feature_importance.png", 0.50, 4.30, 6.70, 2.55)
    add_rect(s6, 7.42, 4.30, 5.41, 2.55, WHITE, border_color=BORDER, rounded=True)
    add_textbox(s6, 7.62, 4.42, 5.0, 0.30, "Controlled Experimental Protocol", size=12.0, bold=True, color=NAVY)
    add_bullets(s6, 7.62, 4.78, 5.0, 1.98, [
        ("Identical Test Benchmark:", "All 4 models evaluated on the exact same 7,500 canonical test images."),
        ("Strict Model Selection:", "Early stopping & best checkpoint selected strictly by Validation F1 (zero test peeking)."),
        ("Reproducibility:", "Global SEED=42, mixed-precision training on Kaggle T4 GPU, all runs logged in experiment_registry.csv."),
    ], size=10.0, space_after=5)

    # ==========================================================================
    # SLIDE 7 — Baseline Model Comparison (Topic 6)
    # ==========================================================================
    s7 = prs.slides.add_slide(blank)
    add_header(s7, "Topic 6 · Baseline Model Comparison", "Baseline Benchmark: Traditional CV vs. CNNs vs. ViT-B/16", M3, 8)

    add_table(
        s7, 0.50, 1.08, 12.33, 2.28,
        headers=["ID", "Model Architecture", "Family", "Params", "Size (MB)", "Test Acc", "Precision", "Recall", "Test F1", "ROC-AUC", "GPU ms"],
        rows=[
            ["M1", "RBF-SVM (FFT+LBP+Color)", "Traditional CV", "46 feats", "—", "74.39%", "76.76%", "69.95%", "0.7320", "0.8177", "18.9 (CPU)"],
            ["M2a", "ResNet-50 (Frozen Probe)", "Classic CNN", "23.51M", "89.69", "76.97%", "76.87%", "77.17%", "0.7702", "0.8499", "—"],
            ["M2b", "ResNet-50 (Full Fine-Tuned)", "Classic CNN", "23.51M", "89.69", "91.31%", "90.96%", "91.73%", "0.9134", "0.9726", "6.30"],
            ["M3", "EfficientNet-B0", "Lightweight CNN", "4.01M", "15.30", "89.27%", "91.61%", "86.45%", "0.8896", "0.9595", "7.95"],
            ["M4", "ViT-B/16", "Vision Transformer", "85.80M", "327.30", "90.76%", "92.42%", "88.80%", "0.9058", "0.9695", "18.25"],
        ],
        col_widths=[0.60, 2.55, 1.55, 0.85, 0.88, 0.90, 0.92, 0.85, 0.88, 0.95, 1.40],
        font_size=9.2,
        highlight_rows={2},
        right_align_cols={3, 4, 5, 6, 7, 8, 9, 10},
    )

    add_image_fit(s7, FIG / "models/fig08_baseline_model_comparison.png", 0.50, 3.50, 8.35, 3.38)

    add_rect(s7, 9.05, 3.50, 3.78, 3.38, WHITE, border_color=TEAL, rounded=True)
    add_textbox(s7, 9.22, 3.62, 3.45, 0.32, "Why ResNet-50 Advances to Part 4", size=11.8, bold=True, color=TEAL)
    add_bullets(s7, 9.22, 4.00, 3.45, 2.75, [
        ("Pre-Trained vs. Fine-Tuned:", "Full fine-tuning boosts ResNet-50 F1 by +14.32% over frozen ImageNet probe (0.7702 → 0.9134)."),
        ("Beats ViT-B/16 & EffNet:", "Highest Test F1 (0.9134), Recall (91.73%), & AUC (0.9726)."),
        ("Speed & Footprint:", "2.9× faster and 3.6× smaller than ViT-B/16 (6.30 vs. 18.25 ms)."),
        ("Local Inductive Bias:", "CNN filters capture fine skin & pixel-level synthesis cues better than 16×16 ViT patches."),
    ], size=9.6, space_after=5)

    # ==========================================================================
    # SLIDE 8 — Optimization Experiments (Topic 5 & 6)
    # ==========================================================================
    s8 = prs.slides.add_slide(blank)
    add_header(s8, "Topic 5 & 6 · Optimization Before / After", "Three Controlled Optimizations on Winning ResNet-50 Backbone", M4, 9)

    add_table(
        s8, 0.50, 1.08, 12.33, 2.48,
        headers=["Optimization", "Configuration (Before → After)", "Eval Condition", "Acc", "Prec", "Recall", "F1", "AUC"],
        rows=[
            ["OPT-1: Optimizer & LR", "Before: M2b Adam 1e-4 (5 ep)", "Clean Test", "91.31%", "90.96%", "91.73%", "0.9134", "0.9726"],
            ["OPT-1: Optimizer & LR", "After: AdamW 2e-4 + CosineLR + LS 0.05 (7 ep)", "Clean Test", "93.75%", "93.97%", "93.49%", "0.9373", "0.9810"],
            ["OPT-2: Robustness Aug", "Before: OPT-1 Basic Flip Only", "Degraded (JPEG60+Blur)", "56.33%", "53.42%", "98.99%", "0.6939", "0.7105"],
            ["OPT-2: Robustness Aug", "After: JPEG(40-95) + Blur + Jitter (Train-Only)", "Clean / Degraded", "93.40% / 55.76%", "94.36% / 53.09%", "92.32% / 98.83%", "0.9333 / 0.6908", "0.9796 / 0.7089"],
            ["OPT-3: e-KYC Threshold", "After: Calibrated Best-F1 (t = 0.490 on Val)", "Clean Test (OPT-2)", "93.37%", "94.16%", "92.48%", "0.9331", "0.9796"],
            ["OPT-3: e-KYC Threshold", "After: Strict Banking Low-FPR ≤3% (t = 0.750)", "Clean Test (OPT-2)", "92.68%", "97.14%", "87.95%", "0.9232", "0.9796"],
        ],
        col_widths=[1.85, 3.65, 1.80, 1.15, 1.15, 1.08, 0.95, 0.70],
        font_size=8.6,
        highlight_rows={1, 5},
        right_align_cols={3, 4, 5, 6, 7},
    )

    add_image_fit(s8, FIG / "models/fig09_robustness_before_after.png", 0.50, 3.70, 5.75, 3.15)
    add_image_fit(s8, FIG / "models/fig10_threshold_pr_roc_curve.png", 6.45, 3.70, 6.38, 3.15)

    # ==========================================================================
    # SLIDE 9 — Ablations & Confusion Matrices (Topic 6)
    # ==========================================================================
    s9 = prs.slides.add_slide(blank)
    add_header(s9, "Topic 6 · Controlled Ablation & Quantitative Evaluation", "Ablation Studies, Confusion Matrices & Hardware Speed", M4, 10)

    add_textbox(s9, 0.50, 1.08, 6.30, 0.28, "Controlled Ablation Studies (ABL-1A & ABL-1B)", size=12.0, bold=True, color=NAVY)
    add_table(
        s9, 0.50, 1.40, 6.30, 2.30,
        headers=["Ablation Study", "Evaluation Split", "Acc", "F1", "ROC-AUC"],
        rows=[
            ["ABL-1A: Without Robust Aug", "Clean / Degraded", "93.75% / 56.33%", "0.937 / 0.694", "0.981 / 0.711"],
            ["ABL-1A: With Robust Aug", "Clean / Degraded", "93.40% / 55.76%", "0.933 / 0.691", "0.980 / 0.709"],
            ["ABL-1B: 11 Seen Generators", "Seen-11 Val (6.3k)", "94.33%", "0.9430", "0.9857"],
            ["ABL-1B: Unseen SD + StyleGAN3", "Unseen-2 Test (7.7k)", "56.76%", "0.2989", "0.6168"],
        ],
        col_widths=[2.10, 1.55, 1.05, 0.85, 0.75],
        font_size=8.6,
        highlight_rows={2},
        right_align_cols={2, 3, 4},
    )

    add_kpi_card(s9, 0.50, 3.88, 2.00, 1.05, "6.17 ms", "GPU Latency (T4)\n~162 images / sec", TEAL)
    add_kpi_card(s9, 2.65, 3.88, 2.00, 1.05, "70.38 ms", "Model CPU Latency\n~14.2 images / sec", BLUE)
    add_kpi_card(s9, 4.80, 3.88, 2.00, 1.05, "2.59% FPR", "97/3,750 Real FPs\nat Strict t = 0.75", NAVY)

    add_rect(s9, 0.50, 5.08, 6.30, 1.80, CRIMSON_LIGHT, border_color=CRIMSON, rounded=True)
    add_textbox(s9, 0.68, 5.16, 5.95, 0.26, "Honest Scientific Takeaway from Both Ablations", size=10.5, bold=True, color=CRIMSON)
    add_bullets(s9, 0.68, 5.45, 5.95, 1.38, [
        ("Heavy Blur Destroys Real Texture:", "Simultaneous blur r=0.8 + JPEG q=60 flattens real skin pores, causing real faces to look AI-smooth (98.8% recall, high FPR)."),
        ("Unseen-Generator Gap:", "Zero-shot recall drops sharply on unseen stable_diffusion (8.7%) and stylegan3 (28.2%), proving continual updates are essential."),
    ], size=9.4, space_after=4, lead_color=CRIMSON)

    add_image_fit(s9, FIG / "eval/fig11_confusion_matrices.png", 7.00, 1.15, 5.83, 5.25)
    add_textbox(s9, 7.00, 6.48, 5.83, 0.40, "Fig 11: Final ResNet-50 reduces errors by 74% vs. M1 Traditional CV (1,921 → 497 errors out of 7,500 test images).", size=8.8, italic=True, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

    # ==========================================================================
    # SLIDE 10 — Per-Generator Breakdown (Topic 6 & 7)
    # ==========================================================================
    s10 = prs.slides.add_slide(blank)
    add_header(s10, "Topic 6 & 7 · Granular Generalization", "Per-Generator Detection Rate Across All 13 Synthetic Generators", M4, 11)

    add_image_fit(s10, FIG / "eval/fig12_per_generator_performance.png", 0.50, 1.10, 7.65, 5.75)

    add_rect(s10, 8.35, 1.10, 4.48, 5.75, WHITE, border_color=BORDER, rounded=True)
    add_textbox(s10, 8.55, 1.22, 4.10, 0.34, "Generator-Level Forensic Analysis", size=13.0, bold=True, color=NAVY)
    add_bullets(s10, 8.55, 1.65, 4.10, 5.05, [
        ("Near-Perfect (98%–100%):", "cips (100%), face_synthetics (100%), stargan (100%), stable_diffusion (99.3%), taming_transformer (99.3%), sfhq (99.0%), gansformer (97.9%), stylegan1 (97.9%)."),
        ("Authentic Real Specificity:", "94.27% (3,535 / 3,750 real portraits approved cleanly at t=0.49; rises to 97.41% at strict t=0.75)."),
        ("Hardest Photorealistic GANs:", "stylegan3 (74.3%) and stylegan2 (79.5%) eliminate classic checkerboard upsampling artifacts and closely match real FFHQ skin pores."),
        ("Partial Inpainting Challenge:", "mat (81.3%) and lama (88.6%) modify only masked facial sub-regions while leaving authentic camera pixels intact elsewhere."),
    ], size=10.3, space_after=8)

    # ==========================================================================
    # SLIDE 11 — Explainability (Topic 7)
    # ==========================================================================
    s11 = prs.slides.add_slide(blank)
    add_header(s11, "Topic 7 · Model Explainability (XAI)", "Visual Explanations: Grad-CAM Spatial Attention & 2D FFT Spectra", M4, 12)

    add_image_fit(s11, FIG / "xai/fig13_gradcam_correct_predictions.png", 0.50, 1.10, 5.65, 5.45)
    add_textbox(s11, 0.50, 6.60, 5.65, 0.30, "Fig 13: Native PyTorch Grad-CAM (layer4[-1]) on correctly classified Real & AI faces.", size=8.6, italic=True, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

    add_image_fit(s11, FIG / "xai/fig15_fft_real_vs_fake_cases.png", 6.35, 1.10, 6.48, 3.25)
    add_textbox(s11, 6.35, 4.40, 6.48, 0.28, "Fig 15: Spatial faces paired with 2D FFT log-magnitude spectra (Real vs. 3 AI paradigms).", size=8.6, italic=True, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

    add_rect(s11, 6.35, 4.76, 6.48, 2.08, WHITE, border_color=TEAL, rounded=True)
    add_textbox(s11, 6.53, 4.86, 6.12, 0.28, "What the Forensic Model Attends To (Analyst Value)", size=11.5, bold=True, color=TEAL)
    add_bullets(s11, 6.53, 5.18, 6.12, 1.60, [
        ("Facial Boundaries & Eyes:", "Grad-CAM consistently focuses on eye reflections, nose/lip geometry, hairline transitions, and cheek micro-texture rather than background shortcuts."),
        ("Spectral Confirmation:", "2D FFT exposes periodic peaks in GANs and elevated high-frequency residuals in Diffusion, giving e-KYC analysts dual spatial + spectral evidence."),
    ], size=9.8, space_after=4)

    # ==========================================================================
    # SLIDE 12 — Failure Cases (Topic 7)
    # ==========================================================================
    s12 = prs.slides.add_slide(blank)
    add_header(s12, "Topic 7 · Error Analysis", "Failure-Case Analysis: False Positives & False Negatives", M4, 13)

    add_image_fit(s12, FIG / "xai/fig14_failure_cases_fp_fn.png", 0.50, 1.10, 5.75, 5.45)
    add_textbox(s12, 0.50, 6.60, 5.75, 0.30, "Fig 14: Top 4 hardest False Positives (top) & top 4 False Negatives across generators (bottom).", size=8.5, italic=True, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

    add_kpi_card(s12, 6.48, 1.10, 3.05, 1.00, "215 FP (5.73%)", "Real flagged as Fake @ t=0.49\n(Drops to 97 FP @ t=0.75)", AMBER)
    add_kpi_card(s12, 9.78, 1.10, 3.05, 1.00, "282 FN (7.52%)", "Fake missed as Real\n93.3% from top 5 generators", CRIMSON)

    add_table(
        s12, 6.48, 2.25, 6.35, 2.30,
        headers=["Generator (FN Source)", "Missed (FN)", "Share of FNs", "Primary Root Cause"],
        rows=[
            ["stylegan3", "74 / 288", "26.2%", "Alias-free synthesis removes grid artifacts"],
            ["stylegan2", "59 / 288", "20.9%", "Photorealistic skin pores & lighting"],
            ["mat (Inpainting)", "54 / 289", "19.1%", "Real camera pixels preserved outside mask"],
            ["projected_gan", "43 / 288", "15.2%", "Multi-scale feature matching"],
            ["lama (Inpainting)", "33 / 289", "11.7%", "Localized mask edits look natural"],
            ["Other 8 Gens Combined", "19 / 2,308", "6.7%", "99.18% combined detection rate"],
        ],
        col_widths=[1.75, 1.00, 0.95, 2.65],
        font_size=8.6,
        highlight_rows={5},
        right_align_cols={1, 2},
    )

    add_rect(s12, 6.48, 4.70, 6.35, 2.15, WHITE, border_color=BORDER, rounded=True)
    add_textbox(s12, 6.66, 4.80, 6.00, 0.28, "Why Hard False Positives Occur & Practical Mitigation", size=11.0, bold=True, color=NAVY)
    add_bullets(s12, 6.66, 5.12, 6.00, 1.65, [
        ("FP Pattern:", "Hardest real FPs (P_fake 0.977–0.986) feature soft-focus blur, aggressive beauty smoothing, or studio lighting that mimics synthetic skin smoothness."),
        ("e-KYC Mitigation:", "Our 3-tier decision engine routes uncertain portraits (0.35–0.75) to Human Analyst Review and uses Strict t=0.75 (97.14% precision) for auto-rejection."),
    ], size=9.6, space_after=4.5)

    # ==========================================================================
    # SLIDE 13 — Working App Demo (Topic 8)
    # ==========================================================================
    s13 = prs.slides.add_slide(blank)
    add_header(s13, "Topic 8 · Live Working Vision Application", "Deployed e-KYC App (Hugging Face Spaces + Streamlit)", M5, 14)

    add_rect(s13, 0.50, 1.08, 12.33, 0.62, NAVY, rounded=True)
    add_textbox(
        s13, 0.70, 1.15, 11.95, 0.48,
        f"LIVE DEMO NOW:  {LIVE_URL}   |   Local Backup: streamlit run 07_app/app.py\n"
        "Automated End-to-End UAT: 8 / 8 pytest PASS  ·  CPU End-to-End Latency (incl. Grad-CAM + FFT): 203–347 ms  ·  Upload, Webcam & Demo Gallery",
        size=9.8, bold=True, color=WHITE,
    )

    add_image_fit(s13, FIG / "app/fig16_app_real_prediction.png", 0.50, 1.82, 6.05, 2.38)
    add_image_fit(s13, FIG / "app/fig17_app_fake_prediction_gradcam.png", 6.78, 1.82, 6.05, 2.38)
    add_textbox(s13, 0.50, 4.22, 6.05, 0.24, "T01 Authentic Real Face: P(Fake)=0.14%, LOW RISK, 237.4 ms", size=8.6, bold=True, color=TEAL, align=PP_ALIGN.CENTER)
    add_textbox(s13, 6.78, 4.22, 6.05, 0.24, "T03 Stable Diffusion Face: P(Fake)=99.80%, HIGH RISK, 281.2 ms", size=8.6, bold=True, color=CRIMSON, align=PP_ALIGN.CENTER)

    add_image_fit(s13, FIG / "app/fig18_app_invalid_input_handling.png", 0.50, 4.52, 7.65, 2.35)
    add_rect(s13, 8.35, 4.52, 4.48, 2.35, TEAL_LIGHT, border_color=TEAL, rounded=True)
    add_textbox(s13, 8.53, 4.62, 4.15, 0.28, "In-Class Live Demo Walkthrough", size=11.2, bold=True, color=TEAL)
    add_bullets(s13, 8.53, 4.94, 4.15, 1.85, [
        ("Step 1 (Real Face):", "Show Authentic portrait → LOW RISK Approve + Grad-CAM."),
        ("Step 2 (AI Face):", "Show Stable Diffusion / StyleGAN2 → HIGH RISK Flag."),
        ("Step 3 (Edge Cases):", "Upload non-face landscape / .txt file → safe warning banner, zero crash."),
        ("Step 4 (Mode Switch):", "Toggle Balanced (0.49) vs. Strict Banking (0.75) threshold."),
    ], size=9.4, space_after=3.5)

    # ==========================================================================
    # SLIDE 14 — Benefits, Limitations & Improvements (Topic 9)
    # ==========================================================================
    s14 = prs.slides.add_slide(blank)
    add_header(s14, "Topic 9 · Industry Impact & Roadmap", "Industry Benefits, Validated Limitations & Future Improvements", M5, 15)

    cols = [
        ("INDUSTRY BENEFITS", TEAL, [
            ("Low-Friction Fraud Defense:", "97.14% precision at strict e-KYC threshold (t=0.75) flags 88% of synthetic portraits while keeping customer FPR at 2.59%."),
            ("Cost-Effective CPU Deployment:", "70.4 ms model inference (203–347 ms E2E with Grad-CAM) runs on standard CPU servers without expensive GPUs."),
            ("Human-in-the-Loop Auditability:", "3-tier Risk Routing (Approve / Review / Reject) + Grad-CAM & 2D FFT empower compliance officers to justify decisions."),
            ("Privacy by Design:", "In-memory screening only; performs authenticity verification without biometric face recognition or image retention."),
        ]),
        ("VALIDATED LIMITATIONS", CRIMSON, [
            ("Heavy Blur + JPEG Drop:", "Simultaneous strong blur (r=0.8) & JPEG q=60 reduces accuracy to 55.8% by erasing natural skin high-frequency detail."),
            ("Unseen-Generator Generalization:", "Holding out stable_diffusion + stylegan3 drops test accuracy to 56.8% (AUC 0.617) — zero-shot detection remains hard."),
            ("Photorealistic & Partial Edits:", "StyleGAN3 (74.3%) and localized inpainting (MAT 81.3%) represent the hardest false-negative cluster."),
            ("Dataset Scope & Bias:", "Trained on 200×200 cropped faces (DS0001); real faces reflect FFHQ/CelebA-HQ demographics without formal subgroup audit."),
        ]),
        ("FUTURE IMPROVEMENTS", BLUE, [
            ("Dual-Stream Fusion:", "Fuse spatial ResNet/ConvNeXt features with explicit frequency/SRM noise residual branches for stronger compression resilience."),
            ("Cross-Dataset & Continual Learning:", "Evaluate on DiFF & Synthbuster and schedule periodic fine-tuning as new diffusion generators emerge."),
            ("Demographic Fairness Audit:", "Benchmark false-positive parity across age, gender, and race using FairFace before regulated banking rollout."),
            ("Active Capture Quality Gate:", "Enforce minimum sharpness (Laplacian variance) & liveness checks at selfie capture to block blurred/recompressed inputs."),
        ]),
    ]
    cx = 0.50
    for heading, col, blts in cols:
        add_rect(s14, cx, 1.14, 3.94, 5.70, WHITE, border_color=BORDER, rounded=True)
        add_rect(s14, cx, 1.14, 3.94, 0.44, col)
        add_textbox(s14, cx + 0.14, 1.21, 3.66, 0.30, heading, size=11.0, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        add_bullets(s14, cx + 0.16, 1.72, 3.62, 4.98, blts, size=10.2, space_after=8.5, lead_color=col)
        cx += 4.19

    # ==========================================================================
    # SLIDE 15 — Contributions & AI Usage Declaration (Topic 10)
    # ==========================================================================
    s15 = prs.slides.add_slide(blank)
    add_header(s15, "Topic 10 · Governance & Compliance", "Individual Team Member Contributions & AI Usage Declaration", ALL5, 16)

    add_textbox(s15, 0.50, 1.08, 7.65, 0.30, "Verified Team Member Contributions (GROUP 08 — Total = 100%)", size=12.5, bold=True, color=NAVY)
    add_table(
        s15, 0.50, 1.44, 7.65, 4.40,
        headers=["Member", "Full Name & Student ID", "Verified Contributions", "Share"],
        rows=[
            ["M1", "Md Assaduzzaman\n0242310005101233", "Problem framing, DS0001 50k audit & MIT license, leak-free 70/15/15 & unseen-gen splits", "20%"],
            ["M2", "Khadijatul Kobra Keya\n0242310005101223", "Visual EDA (fig01–fig05, FFT & blur stats), transforms/dataset pipeline, fig06 & 7/7 pytest", "20%"],
            ["M3", "Mymuna Ibnat Priota\n0242310005101804", "4 vision models across 3 families (M1 RBF-SVM, M2 ResNet-50, M3 EffNet-B0, M4 ViT), table01 & fig08", "20%"],
            ["M4", "Odito Al Nafiu\n0242310005101253", "OPT-1..3, ABL-1A/B, table02–05, 13-gen eval, latency, Grad-CAM & FFT (fig09–fig15), error analysis", "20%"],
            ["M5", "Ishrat Jahan\n0242310005101164", "Streamlit & Gradio e-KYC app, OpenCV face-crop, validator, 8/8 UAT (fig16–18) & HF Spaces deploy", "20%"],
            ["Total", "5 Students (All Verified)", "End-to-End Computer Vision Pipeline, Report & Live Application", "100%"],
        ],
        col_widths=[0.68, 2.02, 4.25, 0.70],
        font_size=8.6,
        highlight_rows={5},
        right_align_cols={3},
    )

    add_rect(s15, 8.38, 1.44, 4.45, 4.40, WHITE, border_color=TEAL, rounded=True)
    add_rect(s15, 8.38, 1.44, 4.45, 0.42, TEAL)
    add_textbox(s15, 8.50, 1.50, 4.20, 0.30, "AI USAGE DECLARATION  (< 25% POLICY)", size=10.5, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    add_bullets(s15, 8.54, 1.98, 4.14, 3.75, [
        ("Estimated AI Assistance:", "Strictly below 25% (~15% total substantive project work — verified in 01_management/ai_usage_log.md)."),
        ("AI Tools Used:", "Gemini / Antigravity & ChatGPT (for syntax debugging, boilerplate scaffolding, and markdown/slide formatting)."),
        ("Affected Sections:", "Blueprint templates, plotting boilerplate, layout review, and debugging OpenCV 5.x & HF ZeroGPU compatibility."),
        ("100% Team-Owned Work:", "All Kaggle GPU training runs, dataset audits, hyperparameter decisions, failure analysis, live HF Spaces deploy, and UAT validation were independently executed and verified by GROUP 08."),
        ("Integrity Statement:", "Zero fabricated metrics, zero invented references — every value traces to committed JSON/CSV logs."),
    ], size=9.1, space_after=5.0)

    add_rect(s15, 0.50, 6.06, 12.33, 0.78, NAVY, rounded=True)
    add_textbox(
        s15, 0.70, 6.13, 11.95, 0.64,
        f"Thank You — Questions & Live Demo Q&A\n"
        f"GitHub: {REPO_URL}   |   Live App: {LIVE_URL}",
        size=10.5, bold=True, color=WHITE, align=PP_ALIGN.CENTER,
    )

    OUT_PPTX.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUT_PPTX))

    verify_prs = Presentation(str(OUT_PPTX))
    assert len(verify_prs.slides) == TOTAL_SLIDES
    # Verify NO "Speaker:" box remains anywhere & Slide 1 has all 5 IDs
    for i, sl in enumerate(verify_prs.slides, 1):
        txt = "\n".join(shp.text_frame.text for shp in sl.shapes if shp.has_text_frame)
        assert "Speaker:" not in txt, f"Slide {i} still has Speaker: box!"
    # Verify Slide 1 has Instructor info & Slide 2 has all 5 IDs
    s1_txt = "\n".join(shp.text_frame.text for shp in verify_prs.slides[0].shapes if shp.has_text_frame)
    assert "Shahriar Shakil" in s1_txt, "Slide 1 missing Course Instructor name!"
    s2_tbl_txt = "\n".join(cell.text for shp in verify_prs.slides[1].shapes if shp.has_table for row in shp.table.rows for cell in row.cells)
    for m in TEAM:
        assert m[2] in s2_tbl_txt, f"Slide 2 missing student ID {m[2]}!"
    print(f"[PASS] Saved {OUT_PPTX} ({TOTAL_SLIDES} slides) — White Title Slide (Course & Instructor) + Team & Agenda Slide verified!")


if __name__ == "__main__":
    build_deck()
