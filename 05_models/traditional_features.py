"""STEP-007: Handcrafted frequency, texture, and color forensic features for M1 baseline."""

from __future__ import annotations

from pathlib import Path
from typing import Tuple

import numpy as np
from PIL import Image
from scipy.ndimage import laplace, sobel
from skimage.feature import local_binary_pattern

FFT_BINS = 16
LBP_POINTS = 8
LBP_RADIUS = 1
LBP_BINS = LBP_POINTS + 2  # uniform LBP -> 10 bins

FEATURE_NAMES: list[str] = (
    [f"fft_radial_bin_{i:02d}" for i in range(FFT_BINS)]
    + [f"lbp_uniform_bin_{i:02d}" for i in range(LBP_BINS)]
    + [
        "rgb_r_mean", "rgb_r_std",
        "rgb_g_mean", "rgb_g_std",
        "rgb_b_mean", "rgb_b_std",
        "ycbcr_y_mean", "ycbcr_y_std",
        "ycbcr_cb_mean", "ycbcr_cb_std",
        "ycbcr_cr_mean", "ycbcr_cr_std",
        "laplacian_var", "laplacian_abs_mean",
        "sobel_mean", "sobel_std", "sobel_p95",
        "corr_rg", "corr_rb", "corr_gb",
    ]
)

# Precompute radial bin mask for canonical 200x200 faces (lazily cached for other sizes)
_RADIAL_CACHE: dict[Tuple[int, int], Tuple[np.ndarray, np.ndarray]] = {}


def _get_radial_bins(h: int, w: int) -> Tuple[np.ndarray, np.ndarray]:
    key = (h, w)
    if key not in _RADIAL_CACHE:
        yy, xx = np.indices((h, w))
        rr = np.sqrt((xx - w / 2.0) ** 2 + (yy - h / 2.0) ** 2)
        max_r = min(h, w) / 2.0
        bin_idx = np.clip((rr / max_r * FFT_BINS).astype(np.int32), 0, FFT_BINS - 1)
        counts = np.bincount(bin_idx.ravel(), minlength=FFT_BINS).astype(np.float64)
        _RADIAL_CACHE[key] = (bin_idx.ravel(), np.maximum(counts, 1.0))
    return _RADIAL_CACHE[key]


def _safe_corr(a: np.ndarray, b: np.ndarray) -> float:
    sa, sb = float(a.std()), float(b.std())
    if sa < 1e-8 or sb < 1e-8:
        return 0.0
    return float(np.corrcoef(a.ravel(), b.ravel())[0, 1])


def extract_forensic_features(img_or_path: Image.Image | Path | str) -> np.ndarray:
    """Extract 46 handcrafted frequency, texture, color, and gradient features."""
    if isinstance(img_or_path, (str, Path)):
        with Image.open(img_or_path) as im:
            rgb_im = im.convert("RGB")
            ycbcr_im = rgb_im.convert("YCbCr")
            rgb = np.asarray(rgb_im, dtype=np.float32) / 255.0
            ycbcr = np.asarray(ycbcr_im, dtype=np.float32) / 255.0
    else:
        rgb_im = img_or_path.convert("RGB")
        ycbcr_im = rgb_im.convert("YCbCr")
        rgb = np.asarray(rgb_im, dtype=np.float32) / 255.0
        ycbcr = np.asarray(ycbcr_im, dtype=np.float32) / 255.0

    h, w, _ = rgb.shape
    luma = 0.299 * rgb[:, :, 0] + 0.587 * rgb[:, :, 1] + 0.114 * rgb[:, :, 2]

    # 1. 16-bin 2D FFT azimuthal radial log-magnitude profile
    f = np.fft.fftshift(np.fft.fft2(luma - float(luma.mean())))
    mag = np.log1p(np.abs(f))
    bin_flat, counts = _get_radial_bins(h, w)
    fft_radial = np.bincount(bin_flat, weights=mag.ravel(), minlength=FFT_BINS) / counts

    # 2. 10-bin uniform LBP micro-texture histogram
    luma_u8 = np.clip(luma * 255.0, 0, 255).astype(np.uint8)
    lbp = local_binary_pattern(luma_u8, P=LBP_POINTS, R=LBP_RADIUS, method="uniform")
    lbp_hist, _ = np.histogram(lbp.ravel(), bins=np.arange(0, LBP_BINS + 1), density=True)

    # 3. 12 RGB + YCbCr channel moments
    color_stats = []
    for arr in (rgb, ycbcr):
        for c in range(3):
            ch = arr[:, :, c]
            color_stats.append(float(ch.mean()))
            color_stats.append(float(ch.std()))

    # 4. 8 Sharpness, gradient & cross-channel correlation features
    lap = laplace(luma)
    gx = sobel(luma, axis=1)
    gy = sobel(luma, axis=0)
    grad_mag = np.hypot(gx, gy)

    extra = [
        float(lap.var()),
        float(np.abs(lap).mean()),
        float(grad_mag.mean()),
        float(grad_mag.std()),
        float(np.percentile(grad_mag, 95)),
        _safe_corr(rgb[:, :, 0], rgb[:, :, 1]),
        _safe_corr(rgb[:, :, 0], rgb[:, :, 2]),
        _safe_corr(rgb[:, :, 1], rgb[:, :, 2]),
    ]

    feat = np.concatenate([fft_radial, lbp_hist, np.array(color_stats + extra, dtype=np.float64)])
    assert feat.shape == (len(FEATURE_NAMES),), f"Expected {len(FEATURE_NAMES)} features, got {feat.shape}"
    return np.nan_to_num(feat, nan=0.0, posinf=0.0, neginf=0.0).astype(np.float32)
