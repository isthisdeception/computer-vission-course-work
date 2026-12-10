"""STEP-016: Crash-proof image input validation for the e-KYC vision application."""

from __future__ import annotations

import io
from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Optional

from PIL import Image, UnidentifiedImageError

ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}
MAX_FILE_BYTES = 15 * 1024 * 1024  # 15 MB
MIN_DIM_PX = 48


@dataclass
class ValidationResult:
    ok: bool
    image: Optional[Image.Image] = None
    error: str = ""
    warnings: List[str] = field(default_factory=list)
    width: int = 0
    height: int = 0
    original_format: str = ""


def validate_image_bytes(raw_bytes: bytes, filename: str = "upload.jpg") -> ValidationResult:
    """Validate uploaded or captured file bytes safely before face detection / inference."""
    warnings: List[str] = []

    if not raw_bytes:
        return ValidationResult(ok=False, error="Uploaded file is empty (0 bytes). Please upload a valid portrait image.")

    if len(raw_bytes) > MAX_FILE_BYTES:
        mb = len(raw_bytes) / (1024 ** 2)
        return ValidationResult(
            ok=False,
            error=f"File size ({mb:.1f} MB) exceeds the 15 MB e-KYC upload limit. Please upload a smaller image.",
        )

    ext = Path(filename).suffix.lower()
    if ext and ext not in ALLOWED_EXTENSIONS:
        return ValidationResult(
            ok=False,
            error=f"Unsupported file type '{ext}'. Allowed formats: {', '.join(sorted(ALLOWED_EXTENSIONS))}.",
        )

    try:
        with Image.open(io.BytesIO(raw_bytes)) as im:
            im.verify()
        with Image.open(io.BytesIO(raw_bytes)) as im:
            orig_fmt = str(im.format or ext.lstrip(".").upper())
            orig_mode = im.mode
            rgb = im.convert("RGB")
    except (UnidentifiedImageError, OSError, ValueError) as exc:
        return ValidationResult(
            ok=False,
            error=f"Corrupted or unreadable image file ({type(exc).__name__}). Please upload a valid JPG/PNG image.",
        )

    w, h = rgb.size
    if w < MIN_DIM_PX or h < MIN_DIM_PX:
        return ValidationResult(
            ok=False,
            error=f"Image resolution ({w}x{h}) is too small (minimum {MIN_DIM_PX}x{MIN_DIM_PX} px required).",
        )

    if w < 160 or h < 160:
        warnings.append(f"Low resolution input ({w}x{h} px) — detection confidence may be reduced.")
    if orig_mode != "RGB":
        warnings.append(f"Converted color mode from {orig_mode} to RGB automatically.")

    return ValidationResult(
        ok=True,
        image=rgb,
        warnings=warnings,
        width=w,
        height=h,
        original_format=orig_fmt,
    )
