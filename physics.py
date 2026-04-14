import numpy as np


def deflection_curve(x, L, P, E, I):
    """
    Returns deflection curve along beam length
    """
    return (P * x**2 / (6 * E * I)) * (3 * L - x)


def bending_moment(x, L, P):
    """
    Returns bending moment diagram
    """
    return P * (L - x)


def shear_force(x, P):
    """
    Returns shear force diagram
    """
    return np.full_like(x, P)