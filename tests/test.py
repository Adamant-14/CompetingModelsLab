"""
Tests unitaires pour les fonctions de tri.
"""

import pytest
from algorithms.sortinggpt import bubble_sort, insertion_sort
from utils.helpersgpt import random_list


def test_sorting_correctness():
    arr = random_list(50)
    assert bubble_sort(arr) == sorted(arr)
    assert insertion_sort(arr) == sorted(arr)
