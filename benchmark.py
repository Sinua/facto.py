"""Time to reach the k-th permutation: jump straight there vs. step with next_permutation.

Usage: pip install matplotlib && python benchmark.py
"""
import math
from timeit import default_timer as timer

import matplotlib.pyplot as plt

from facto import decimal_to_coefficients, next_permutation, permutation_from_coefficients


def time_jump(items, k):
    start = timer()
    permutation_from_coefficients(items, decimal_to_coefficients(k))
    return timer() - start


def time_steps(items, k):
    perm = list(items)
    start = timer()
    for _ in range(k):
        next_permutation(perm)
    return timer() - start


def main(max_n=9):
    for n in range(3, max_n + 1):
        items = list(range(1, n + 1))
        ks = [math.factorial(j) - 1 for j in range(2, n + 1)]
        fig, ax = plt.subplots()
        ax.plot(ks, [time_jump(items, k) for k in ks], "o-", label="facto (segment tree)")
        ax.plot(ks, [time_steps(items, k) for k in ks], "o-", label="next_permutation × k")
        ax.set(xscale="log", yscale="log", xlabel="k", ylabel="seconds", title=f"n = {n}")
        ax.legend()
        fig.savefig(f"benchmark_n{n}.png")
        plt.close(fig)
        print(f"n={n}: saved benchmark_n{n}.png")


if __name__ == "__main__":
    main()
