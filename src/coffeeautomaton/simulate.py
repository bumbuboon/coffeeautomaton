from dataclasses import dataclass, field

import numpy as np

from . import interacting, noninteracting
from .grid import make_initial_grid, make_initial_particles, occupancy_grid
from .measures import compute_complexity, compute_entropy


@dataclass
class SimulationConfig:
    n: int = 50
    b: int = 5
    k: int = 3
    sweeps: int = 20000
    measure_every: int = 200
    seed: int = 42


@dataclass
class SimulationResult:
    times: list[int] = field(default_factory=list)
    entropy: list[int] = field(default_factory=list)
    complexity: list[int] = field(default_factory=list)


def run_interacting(cfg: SimulationConfig) -> SimulationResult:
    """Run interacting (Kawasaki) simulation."""
    rng = np.random.default_rng(cfg.seed)
    grid = make_initial_grid(cfg.n)
    result = SimulationResult()

    # Measure initial state
    result.times.append(0)
    result.entropy.append(compute_entropy(grid))
    result.complexity.append(compute_complexity(grid, cfg.b, cfg.k))

    for s in range(1, cfg.sweeps + 1):
        interacting.sweep(grid, rng)
        if s % cfg.measure_every == 0:
            result.times.append(s)
            result.entropy.append(compute_entropy(grid))
            result.complexity.append(compute_complexity(grid, cfg.b, cfg.k))
            print(f"  interacting: sweep {s}/{cfg.sweeps}")

    return result


def run_noninteracting(cfg: SimulationConfig) -> SimulationResult:
    """Run non-interacting (independent random walk) simulation."""
    rng = np.random.default_rng(cfg.seed)
    rows, cols = make_initial_particles(cfg.n)
    result = SimulationResult()

    # Measure initial state
    occ = occupancy_grid(rows, cols, cfg.n)
    result.times.append(0)
    result.entropy.append(compute_entropy(occ))
    result.complexity.append(compute_complexity(occ, cfg.b, cfg.k))

    for s in range(1, cfg.sweeps + 1):
        noninteracting.sweep(rows, cols, cfg.n, rng)
        if s % cfg.measure_every == 0:
            occ = occupancy_grid(rows, cols, cfg.n)
            result.times.append(s)
            result.entropy.append(compute_entropy(occ))
            result.complexity.append(compute_complexity(occ, cfg.b, cfg.k))
            print(f"  non-interacting: sweep {s}/{cfg.sweeps}")

    return result
