"""
Module de benchmark pour tester les performances des algos.
"""

import timeit
import matplotlib.pyplot as plt
from algorithms.sortinggpt import bubble_sort, insertion_sort
import numpy as np


def benchmark_sorting():
    sizes = [10, 100, 500, 1000]
    bubble_times = []
    insertion_times = []

    for n in sizes:
        arr = list(np.random.randint(0, 1000, n))
        bubble_times.append(timeit.timeit(lambda: bubble_sort(arr), number=5))
        insertion_times.append(timeit.timeit(lambda: insertion_sort(arr), number=5))

    plt.plot(sizes, bubble_times, label="Bubble Sort")
    plt.plot(sizes, insertion_times, label="Insertion Sort")
    plt.xlabel("Taille de la liste")
    plt.ylabel("Temps (s)")
    plt.title("Benchmark tri")
    plt.legend()
    plt.show()


if __name__ == "__main__":
    benchmark_sorting()
