import numpy as np
import numba


@numba.njit
def _sweep_kernel(grid, n, rand_rows, rand_cols, rand_dirs):
    DR = np.array([-1, 1, 0, 0], dtype=np.int32)
    DC = np.array([0, 0, -1, 1], dtype=np.int32)
    n2 = n * n
    for i in range(n2):
        r = rand_rows[i]
        c = rand_cols[i]
        d = rand_dirs[i]
        nr = r + DR[d]
        nc = c + DC[d]
        if nr < 0 or nr >= n or nc < 0 or nc >= n:
            continue
        if grid[r, c] != grid[nr, nc]:
            grid[r, c], grid[nr, nc] = grid[nr, nc], grid[r, c]


def sweep(grid: np.ndarray, rng: np.random.Generator) -> None:
    """Perform one sweep of Kawasaki dynamics (n² attempted swaps) in-place."""
    n = grid.shape[0]
    n2 = n * n
    rows = rng.integers(0, n, size=n2).astype(np.int32)
    cols = rng.integers(0, n, size=n2).astype(np.int32)
    dirs = rng.integers(0, 4, size=n2).astype(np.int32)
    _sweep_kernel(grid, n, rows, cols, dirs)
