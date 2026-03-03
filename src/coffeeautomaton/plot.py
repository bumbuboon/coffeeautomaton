import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from .simulate import SimulationResult


def _normalize(values: list[int]) -> np.ndarray:
    """Min-max normalize to [0, 1]."""
    arr = np.array(values, dtype=np.float64)
    lo, hi = arr.min(), arr.max()
    if hi - lo < 1e-12:
        return np.zeros_like(arr)
    return (arr - lo) / (hi - lo)


def _smooth(values: np.ndarray, window: int = 5) -> np.ndarray:
    """Simple moving average smoothing."""
    if len(values) < window:
        return values
    kernel = np.ones(window) / window
    padded = np.pad(values, (window // 2, window // 2), mode="edge")
    return np.convolve(padded, kernel, mode="valid")[: len(values)]


def plot_results(
    inter: SimulationResult,
    noninter: SimulationResult,
    output_path: str,
) -> None:
    """Create side-by-side entropy and complexity plots."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    # Entropy
    ax1.plot(
        inter.times, _normalize(inter.entropy),
        "-", color="tab:blue", label="Interacting",
    )
    ax1.plot(
        noninter.times, _normalize(noninter.entropy),
        "--", color="tab:orange", label="Non-interacting",
    )
    ax1.set_xlabel("Sweeps")
    ax1.set_ylabel("Entropy (normalized)")
    ax1.set_title("Entropy")
    ax1.legend()

    # Complexity (smoothed)
    ax2.plot(
        inter.times, _smooth(_normalize(inter.complexity)),
        "-", color="tab:blue", label="Interacting",
    )
    ax2.plot(
        noninter.times, _smooth(_normalize(noninter.complexity)),
        "--", color="tab:orange", label="Non-interacting",
    )
    ax2.set_xlabel("Sweeps")
    ax2.set_ylabel("Apparent complexity (normalized)")
    ax2.set_title("Apparent Complexity")
    ax2.legend()

    fig.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.close(fig)
    print(f"Plot saved to {output_path}")
