import zlib

import numpy as np

from .grid import coarse_grain


def compute_entropy(grid: np.ndarray) -> int:
    """Compute entropy proxy: zlib-compressed size of binarized grid."""
    binary = (grid > 0).astype(np.uint8)
    return len(zlib.compress(binary.tobytes()))


def compute_complexity(grid: np.ndarray, b: int, k: int) -> int:
    """Compute apparent complexity: zlib-compressed size of coarse-grained grid."""
    cg = coarse_grain(grid, b, k)
    return len(zlib.compress(cg.tobytes()))
