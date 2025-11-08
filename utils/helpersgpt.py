"""
Fonctions utilitaires pour le projet.
"""

import numpy as np


def random_list(n: int, low=0, high=1000):
    """
    Génère une liste aléatoire d'entiers.
    """
    return list(np.random.randint(low, high, n))
