import numpy as np


def make_initial_grid(n: int) -> np.ndarray:
    """Create n×n binary grid: top half = 1 (cream), bottom half = 0 (coffee)."""
    grid = np.zeros((n, n), dtype=np.int8)
    grid[: n // 2, :] = 1
    return grid


def make_initial_particles(n: int) -> tuple[np.ndarray, np.ndarray]:
    """Return (rows, cols) arrays for cream particles (top half of n×n grid)."""
    half = n // 2
    rows, cols = np.meshgrid(np.arange(half), np.arange(n), indexing="ij")
    return rows.ravel().astype(np.int32), cols.ravel().astype(np.int32)


def occupancy_grid(rows: np.ndarray, cols: np.ndarray, n: int) -> np.ndarray:
    """Convert particle positions to occupancy count grid."""
    grid = np.zeros((n, n), dtype=np.int32)
    np.add.at(grid, (rows, cols), 1)
    return grid


def coarse_grain(grid: np.ndarray, b: int, k: int) -> np.ndarray:
    """Coarse-grain grid into b×b boxes, quantize density to k levels."""
    n = grid.shape[0]
    nb = n // b
    # Reshape into blocks and sum
    blocked = grid[:nb * b, :nb * b].reshape(nb, b, nb, b)
    density = blocked.sum(axis=(1, 3)).astype(np.float64) / (b * b)
    # Quantize to k levels: [0, 1/k), [1/k, 2/k), ..., [(k-1)/k, 1]
    quantized = np.clip((density * k).astype(np.int32), 0, k - 1)
    return quantized.astype(np.uint8)
