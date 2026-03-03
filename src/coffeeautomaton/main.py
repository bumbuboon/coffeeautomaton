import argparse

from .simulate import SimulationConfig, run_interacting, run_noninteracting
from .plot import plot_results


def main() -> None:
    parser = argparse.ArgumentParser(description="Coffee Automaton simulation")
    parser.add_argument("-n", type=int, default=100, help="Grid size (default: 100)")
    parser.add_argument("-b", type=int, default=5, help="Coarse-grain box size (default: 5)")
    parser.add_argument("-k", type=int, default=3, help="Quantization levels (default: 3)")
    parser.add_argument("--sweeps", type=int, default=20000, help="Number of sweeps (default: 20000)")
    parser.add_argument("--measure-every", type=int, default=200, help="Measure interval (default: 200)")
    parser.add_argument("--seed", type=int, default=42, help="Random seed (default: 42)")
    parser.add_argument("-o", "--output", type=str, default=None, help="Output image path")
    args = parser.parse_args()

    if args.output is None:
        output_path = f"coffee_automaton_n{args.n}_b{args.b}_k{args.k}_s{args.sweeps}.png"
    else:
        output_path = args.output

    cfg = SimulationConfig(
        n=args.n,
        b=args.b,
        k=args.k,
        sweeps=args.sweeps,
        measure_every=args.measure_every,
        seed=args.seed,
    )

    print(f"Config: n={cfg.n}, b={cfg.b}, k={cfg.k}, sweeps={cfg.sweeps}, "
          f"measure_every={cfg.measure_every}, seed={cfg.seed}")

    print("\nRunning interacting simulation...")
    inter = run_interacting(cfg)

    print("\nRunning non-interacting simulation...")
    noninter = run_noninteracting(cfg)

    print("\nGenerating plot...")
    plot_results(inter, noninter, output_path)


if __name__ == "__main__":
    main()
