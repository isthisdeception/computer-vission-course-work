"""STEP-018: Automated 8-scenario end-to-end test suite for the Streamlit e-KYC vision app."""

from __future__ import annotations

import io
import sys
from pathlib import Path

import pytest
from PIL import Image

APP_DIR = Path(__file__).resolve().parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from face_detector import detect_and_crop_face
from inference import EKYCForensicEngine
from validator import validate_image_bytes

DEMO_DIR = APP_DIR / "demo_samples"


@pytest.fixture(scope="module")
def engine() -> EKYCForensicEngine:
    return EKYCForensicEngine(device="cpu")


def test_t01_valid_real_face_1(engine: EKYCForensicEngine):
    p = DEMO_DIR / "ds0001_real_sample_1.jpg"
    val = validate_image_bytes(p.read_bytes(), p.name)
    assert val.ok and val.image is not None
    crop = detect_and_crop_face(val.image, assume_cropped=True)
    assert crop.face_found and crop.cropped_face is not None
    res = engine.predict(crop.cropped_face, threshold=0.49)
    assert not res.is_fake, f"Expected Real, got P(Fake)={res.prob_fake}"
    assert res.risk_tier == "LOW RISK"
    assert res.gradcam_overlay.size == (224, 224)
    assert res.fft_spectrum.size == (224, 224)
    assert res.latency_ms > 0


def test_t02_valid_real_face_2(engine: EKYCForensicEngine):
    p = DEMO_DIR / "ds0001_real_sample_2.jpg"
    val = validate_image_bytes(p.read_bytes(), p.name)
    assert val.ok and val.image is not None
    res = engine.predict(val.image, threshold=0.49)
    assert not res.is_fake, f"Expected Real, got P(Fake)={res.prob_fake}"


def test_t03_valid_ai_stable_diffusion(engine: EKYCForensicEngine):
    p = DEMO_DIR / "ds0001_fake_stable_diffusion.jpg"
    val = validate_image_bytes(p.read_bytes(), p.name)
    assert val.ok and val.image is not None
    res = engine.predict(val.image, threshold=0.49)
    assert res.is_fake, f"Expected AI-Generated, got P(Fake)={res.prob_fake}"
    assert res.risk_tier == "HIGH RISK"
    assert res.gradcam_overlay.size == (224, 224)


def test_t04_valid_ai_stylegan2(engine: EKYCForensicEngine):
    p = DEMO_DIR / "ds0001_fake_stylegan2.jpg"
    val = validate_image_bytes(p.read_bytes(), p.name)
    assert val.ok and val.image is not None
    res = engine.predict(val.image, threshold=0.49)
    assert res.is_fake, f"Expected AI-Generated, got P(Fake)={res.prob_fake}"
    assert res.risk_tier == "HIGH RISK"


def test_t05_non_face_landscape_cleanly_rejected():
    p = DEMO_DIR / "invalid_non_face_landscape.png"
    val = validate_image_bytes(p.read_bytes(), p.name)
    assert val.ok and val.image is not None
    crop = detect_and_crop_face(val.image, assume_cropped=False)
    assert not crop.face_found
    assert crop.cropped_face is None
    assert "No human face detected" in crop.message


def test_t06_unsupported_file_extensions_rejected():
    res_txt = validate_image_bytes(b"hello world", "notes.txt")
    assert not res_txt.ok and "Unsupported file type" in res_txt.error
    res_pdf = validate_image_bytes(b"%PDF-1.4 fake pdf", "document.pdf")
    assert not res_pdf.ok and "Unsupported file type" in res_pdf.error


def test_t07_corrupted_and_empty_files_rejected():
    res_empty = validate_image_bytes(b"", "empty.jpg")
    assert not res_empty.ok and "empty" in res_empty.error.lower()
    res_corrupt = validate_image_bytes(b"not-valid-jpeg-bytes-12345", "broken.jpg")
    assert not res_corrupt.ok and "Corrupted" in res_corrupt.error


def test_t08_tiny_image_rejected_and_dual_threshold(engine: EKYCForensicEngine):
    buf = io.BytesIO()
    Image.new("RGB", (24, 24), (128, 128, 128)).save(buf, format="PNG")
    res_tiny = validate_image_bytes(buf.getvalue(), "tiny.png")
    assert not res_tiny.ok and "too small" in res_tiny.error.lower()

    # Verify strict low-FPR threshold mode runs cleanly
    p = DEMO_DIR / "ds0001_fake_stable_diffusion.jpg"
    val = validate_image_bytes(p.read_bytes(), p.name)
    res_strict = engine.predict(val.image, threshold=0.75)
    assert res_strict.threshold_used == 0.75
    assert res_strict.is_fake
