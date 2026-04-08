# 내분비 계산 함수 (AB vs DC)
import numpy as np

def solve_ratio1(P, A, B, C, D):
    Px, Py = P
    Ax, Ay = A
    Bx, By = B
    Cx, Cy = C
    Dx, Dy = D

    E1 = (Py * Bx - Py * Cx) - (Px * By - Px * Cy)
    E2 = (Py * Ax - Py * Dx) - (Px * Ay - Px * Dy)
    E3 = By * Cx - Bx * Cy
    E4 = Ay * Dx - Ax * Dy
    E5 = By * Dx + Ay * Cx - (Bx * Dy + Ax * Cy)

    alpha = E3 + E4 - E5
    beta = E1 - E2 - 2 * E4 + E5
    gamma = E2 + E4

    if alpha == 0:
        if beta != 0:
            m = -gamma / beta
        else:
            return np.nan, np.nan
    else:
        discriminant = beta**2 - 4 * alpha * gamma
        if discriminant < 0:
            return np.nan, np.nan
        sqrt_disc = np.sqrt(discriminant)
        m1 = (-beta + sqrt_disc) / (2 * alpha)
        m2 = (-beta - sqrt_disc) / (2 * alpha)
        if 0 <= m1 <= 1:
            m = m1
        elif 0 <= m2 <= 1:
            m = m2
        else:
            return np.nan, np.nan

    n = 1 - m
    return m, n

