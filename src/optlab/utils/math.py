from __future__ import annotations

import numpy as np


def norm_pdf(x: np.ndarray | float) -> np.ndarray | float:
    """Standard normal pdf n(x)."""
    x = np.asarray(x, dtype=float)
    return (1.0 / np.sqrt(2.0 * np.pi)) * np.exp(-0.5 * x * x)


def norm_cdf(x: np.ndarray | float) -> np.ndarray | float:
    """Standard normal cdf N(x) using erfc for better tails."""
    x = np.asarray(x, dtype=float)
    return 0.5 * np.erfc(-x / np.sqrt(2.0))
