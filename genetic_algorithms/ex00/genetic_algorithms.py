#!/usr/bin/env python3
"""Optimize 4 antenna frequencies with a genetic algorithm."""

import argparse
import os
import random
import re
import subprocess
import sys

LOW, HIGH = 45.0, 50.0
GENES = 4
PLACES = ("dorms", "kitchen", "showers", "cluster", "entrance")
cache = {}


def find_binary():
    """Look for the cellular binary next to this script."""
    folder = os.path.dirname(os.path.abspath(__file__))
    system = "macos" if sys.platform == "darwin" else "linux"
    for name in (f"cellular_{system}", "cellular"):
        path = os.path.join(folder, name)
        if os.path.isfile(path):
            return path
    return os.path.join(folder, f"cellular_{system}")


def evaluate(individual, binary):
    """Run the binary and return the 5 reliability indices."""
    if individual not in cache:
        command = [binary] + [f"{freq:.2f}" for freq in individual]
        output = subprocess.run(command, capture_output=True, text=True,
                                check=True, timeout=10).stdout
        scores = []
        for place in PLACES:
            match = re.search(rf"{place}\s*:\s*(-?\d+(?:\.\d+)?)", output)
            if match is None:
                raise ValueError(f"no value for {place} in the output")
            scores.append(float(match.group(1)))
        cache[individual] = tuple(scores)
    return cache[individual]


def fitness(scores):
    """Reward a good average, but also a good weakest place."""
    return (sum(scores) / len(scores) + min(scores)) / 2


def random_gene():
    return round(random.uniform(LOW, HIGH), 2)


def random_individual():
    return tuple(random_gene() for _ in range(GENES))


def select(ranked):
    """Tournament: take 3 random individuals and keep the best one."""
    # ranked is sorted, so the smallest index is the best
    return ranked[min(random.sample(range(len(ranked)), 3))]


def crossover(mother, father):
    """Each gene comes from one parent, or is their average."""
    return tuple(
        random.choice((m, f, round((m + f) / 2, 2)))
        for m, f in zip(mother, father)
    )


def mutate(individual, rate, kind):
    """Change some genes: a small step (gauss) or a new value (random)."""
    genes = []
    for gene in individual:
        if random.random() < rate:
            if kind == "gauss":
                gene = min(HIGH, max(LOW, gene + random.gauss(0, 0.2)))
                gene = round(gene, 2)
            else:
                gene = random_gene()
        genes.append(gene)
    return tuple(genes)


def next_generation(ranked, rate, kind):
    """Keep the elite, add newcomers, fill the rest with children."""
    size = len(ranked)
    new = ranked[:max(1, size // 10)]
    new += [random_individual() for _ in range(size // 20)]
    while len(new) < size:
        child = crossover(select(ranked), select(ranked))
        new.append(mutate(child, rate, kind))
    return new


def describe(individual, binary):
    scores = evaluate(individual, binary)
    freqs = " ".join(f"{freq:.2f}" for freq in individual)
    values = " ".join(f"{p}={s:.3f}" for p, s in zip(PLACES, scores))
    return f"[{freqs}] fitness={fitness(scores):.3f} | {values}"


def parse_arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("-g", "--generations", type=int, default=50)
    parser.add_argument("-p", "--population", type=int, default=1000)
    parser.add_argument("-m", "--mutation-rate", type=float, default=0.2)
    parser.add_argument("-t", "--mutation-type", default="gauss",
                        choices=("gauss", "random"))
    parser.add_argument("-s", "--seed", type=int)
    parser.add_argument("-b", "--binary", default=find_binary())
    args = parser.parse_args()
    if args.generations < 1:
        parser.error("generations must be at least 1")
    if args.population < 10:
        parser.error("population must be at least 10")
    if not 0 <= args.mutation_rate <= 1:
        parser.error("mutation rate must be between 0 and 1")
    return args


def main():
    args = parse_arguments()
    random.seed(args.seed)
    binary = os.path.abspath(args.binary)
    best = None
    try:
        population = [random_individual() for _ in range(args.population)]
        for number in range(1, args.generations + 1):
            ranked = sorted(
                population,
                key=lambda one: fitness(evaluate(one, binary)),
                reverse=True,
            )
            print(f"Generation {number}: {describe(ranked[0], binary)}")
            if best is None or (fitness(evaluate(ranked[0], binary))
                                > fitness(evaluate(best, binary))):
                best = ranked[0]
            population = next_generation(ranked, args.mutation_rate,
                                         args.mutation_type)
    except KeyboardInterrupt:
        print("\nStopped by the user.")
    except FileNotFoundError:
        print(f"Error: binary not found: {binary}")
    except PermissionError:
        print(f"Error: cannot execute it, try: chmod +x {binary}")
    except OSError:
        print("Error: this binary cannot run on this system "
              "(use Linux or macOS).")
    except (subprocess.SubprocessError, ValueError) as error:
        print(f"Error: the binary failed ({error}).")
    except Exception as error:
        print(f"Unexpected error: {error}")
    if best is not None:
        print(f"\nBest settings found:\n{describe(best, binary)}")


if __name__ == "__main__":
    main()
