"""
Module contenant les fonctions de tri de base.
Chaque fonction doit être documentée et testée.
"""

from typing import List


def bubble_sort(arr: List[int]) -> List[int]:
    """
    Tri à bulles.
    """
    arr = arr.copy()  # Ne pas modifier la liste originale
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def insertion_sort(arr: List[int]) -> List[int]:
    """
    Tri par insertion.
    """
    arr = arr.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr
