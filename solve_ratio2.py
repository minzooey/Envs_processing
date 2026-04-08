# 내분비 계산 함수 (AD vs BC)
import numpy as np

def solve_ratio2(P, A, B, C, D):
    Px, Py = P
    Ax, Ay = A
    Bx, By = B
    Cx, Cy = C
    Dx, Dy = D

    E1 = (Py * Dx - Py * Cx) - (Px * Dy - Px * Cy)
    E2 = (Py * Ax - Py * Bx) - (Px * Ay - Px * By)
    E3 = Dy * Cx - Dx * Cy
    E4 = Ay * Bx - Ax * By
    E5 = Dy * Bx + Ay * Cx - (Dx * By + Ax * Cy)

    alpha = E3 + E4 - E5
    beta = E1 - E2 - 2 * E4 + E5
    gamma = E2 + E4

    if alpha == 0:
        if beta != 0:
            k = -gamma / beta
        else:
            return np.nan, np.nan
    else:
        discriminant = beta**2 - 4 * alpha * gamma
        if discriminant < 0:
            return np.nan, np.nan
        sqrt_disc = np.sqrt(discriminant)
        k1 = (-beta + sqrt_disc) / (2 * alpha)
        k2 = (-beta - sqrt_disc) / (2 * alpha)
        if 0 <= k1 <= 1:
            k = k1
        elif 0 <= k2 <= 1:
            k = k2
        else:
            return np.nan, np.nan

    l = 1 - k
    return k, l
