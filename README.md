# Coffee Automaton

Reproducible implementation of the **Coffee Automaton** described in:

> M. Classes, R. Haslinger, R.P. Shalizi, "How Should Complexity Scale with System Size?", *arXiv:1405.6903* (2014)
> https://arxiv.org/abs/1405.6903

## Overview

The Coffee Automaton is a simple lattice model that illustrates the relationship between thermodynamic entropy, apparent complexity, and the approach to equilibrium. A 2D grid is initialized with "cream" occupying the top half and "coffee" the bottom half. The system evolves via two dynamics:

- **Interacting (Kawasaki dynamics)**: Nearest-neighbor particles swap, preserving local spatial correlations. This produces a transient peak in apparent complexity before reaching equilibrium.
- **Non-interacting (independent random walks)**: Each particle performs an independent random walk with no interaction. Complexity increases monotonically without the characteristic peak.

The code measures:

- **Entropy proxy** — zlib-compressed size of the binarized grid
- **Apparent complexity** — zlib-compressed size of a coarse-grained, quantized representation

## Project Structure

```
src/coffeeautomaton/
├── main.py            # CLI entry point and argument parsing
├── simulate.py        # Simulation runner (interacting & non-interacting)
├── interacting.py     # Kawasaki dynamics sweep
├── noninteracting.py  # Independent random walk sweep
├── grid.py            # Grid initialization and coarse-graining
├── measures.py        # Entropy and complexity computation
├── plot.py            # Matplotlib visualization
└── __init__.py
```

## Requirements

- Python >= 3.13
- [uv](https://docs.astral.sh/uv/) (recommended)

## Usage

```bash
# Install dependencies
uv sync

# Run with default parameters
uv run python -m coffeeautomaton.main

# Or equivalently
uv run python -c "from coffeeautomaton.main import main; main()"
```

## Command-Line Options

| Option | Default | Description |
|---|---|---|
| `-n` | 100 | Grid size (n × n) |
| `-b` | 5 | Coarse-grain box size |
| `-k` | 3 | Quantization levels |
| `--sweeps` | 20000 | Number of Monte Carlo sweeps |
| `--measure-every` | 200 | Measurement interval (in sweeps) |
| `--seed` | 42 | Random seed |
| `-o`, `--output` | `coffee_automaton_n{n}_b{b}_k{k}_s{sweeps}.png` | Output image path |

Example:

```bash
uv run python -m coffeeautomaton.main -n 200 -b 10 -k 4 --sweeps 50000 -o result.png
```

## License

This code is released under the [MIT License](LICENSE).

## Disclaimer

This repository contains an independent reimplementation for educational and research purposes. The original ideas, models, and analysis belong to the authors of [arXiv:1405.6903](https://arxiv.org/abs/1405.6903). This project is not affiliated with or endorsed by the original authors.
