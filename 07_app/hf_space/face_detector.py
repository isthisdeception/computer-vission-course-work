"""STEP-016: Automatic Face Detection & Cropping for uncropped real-world e-KYC portraits."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, Tuple

import cv2
import numpy as np
from PIL import Image


@dataclass
class FaceCropResult:
    face_found: bool
    cropped_face: Optional[Image.Image]
    annotated_image: Image.Image
    num_faces: int
    bbox: Optional[Tuple[int, int, int, int]] = None
    message: str = ""


def _load_cascade() -> cv2.CascadeClassifier:
    cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    clf = cv2.CascadeClassifier(cascade_path)
    if clf.empty():
        raise RuntimeError(f"Failed to load OpenCV Haar cascade from {cascade_path}")
    return clf


_CASCADE = None


def detect_and_crop_face(
    rgb_image: Image.Image,
    *,
    margin_ratio: float = 0.25,
    assume_cropped: bool = False,
) -> FaceCropResult:
    """Detect primary human face and crop with margin matching DS0001's face framing."""
    global _CASCADE
    arr = np.asarray(rgb_image.convert("RGB"))
    h, w, _ = arr.shape

    if assume_cropped:
        return FaceCropResult(
            face_found=True,
            cropped_face=rgb_image.convert("RGB"),
            annotated_image=rgb_image.convert("RGB"),
            num_faces=1,
            bbox=(0, 0, w, h),
            message="Using pre-cropped face mode (face detector skipped by user option).",
        )

    if _CASCADE is None:
        _CASCADE = _load_cascade()

    gray = cv2.cvtColor(arr, cv2.COLOR_RGB2GRAY)
    gray = cv2.equalizeHist(gray)

    faces = _CASCADE.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(max(30, min(h, w) // 10), max(30, min(h, w) // 10)),
    )

    if len(faces) == 0:
        # Retry once with slightly relaxed minNeighbors for tightly cropped portraits
        faces = _CASCADE.detectMultiScale(gray, scaleFactor=1.08, minNeighbors=3, minSize=(30, 30))

    if len(faces) == 0:
        return FaceCropResult(
            face_found=False,
            cropped_face=None,
            annotated_image=rgb_image.convert("RGB"),
            num_faces=0,
            bbox=None,
            message=(
                "No human face detected in this image. Please upload a clear front-facing portrait "
                "(or enable 'Already cropped face' in the sidebar if testing a pre-cropped 200x200 face)."
            ),
        )

    # Pick the largest detected face (primary e-KYC subject)
    areas = [fw * fh for (_, _, fw, fh) in faces]
    best_idx = int(np.argmax(areas))
    x, y, fw, fh = [int(v) for v in faces[best_idx]]

    # Expand box with margin to preserve hairline, chin, and surrounding context (like DS0001)
    mx = int(fw * margin_ratio)
    my = int(fh * margin_ratio)
    x1 = max(0, x - mx)
    y1 = max(0, y - my)
    x2 = min(w, x + fw + mx)
    y2 = min(h, y + fh + my)

    cropped = Image.fromarray(arr[y1:y2, x1:x2])

    annotated = arr.copy()
    cv2.rectangle(annotated, (x1, y1), (x2, y2), (31, 122, 76), max(2, min(h, w) // 120))
    msg = f"Detected {len(faces)} face(s); cropped primary subject ({x2 - x1}x{y2 - y1} px)."
    if len(faces) > 1:
        msg += " Note: Multiple faces found — analyzed the largest foreground face."

    return FaceCropResult(
        face_found=True,
        cropped_face=cropped,
        annotated_image=Image.fromarray(annotated),
        num_faces=len(faces),
        bbox=(x1, y1, x2, y2),
        message=msg,
    )
