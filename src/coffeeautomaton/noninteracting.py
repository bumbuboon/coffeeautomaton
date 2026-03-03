import numpy as np


# Direction offsets: up, down, left, right
_DR = np.array([-1, 1, 0, 0], dtype=np.int32)
_DC = np.array([0, 0, -1, 1], dtype=np.int32)


def sweep(
    rows: np.ndarray, cols: np.ndarray, n: int, rng: np.random.Generator
) -> None:
    """Move all particles one step simultaneously (fully vectorized), in-place."""
    num = len(rows)
    dirs = rng.integers(0, 4, size=num)
    rows += _DR[dirs]
    cols += _DC[dirs]
    # Reflecting boundary via clip
    np.clip(rows, 0, n - 1, out=rows)
    np.clip(cols, 0, n - 1, out=cols)
