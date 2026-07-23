import numpy as np


def construct_one_dim_S_perp(d):
    """Construct S = Delta^perp for Delta = diag(d-1, -1, ..., -1)."""
    delta = np.diag([d - 1] + [-1] * (d - 1))
    return delta


def get_basis_S(d, delta):
    """Generate a normalized Hermitian basis for S = Delta^perp."""
    basis_full = []

    for i in range(d - 1):
        matrix = np.zeros((d, d))
        matrix[i, i] = 1
        matrix[d - 1, d - 1] = -1
        basis_full.append(matrix)

    for i in range(d):
        for j in range(i + 1, d):
            real_part = np.zeros((d, d), dtype=complex)
            real_part[i, j] = 1
            real_part[j, i] = 1
            basis_full.append(real_part)

            imaginary_part = np.zeros((d, d), dtype=complex)
            imaginary_part[i, j] = 1j
            imaginary_part[j, i] = -1j
            basis_full.append(imaginary_part)

    delta_normalized = delta / np.sqrt(np.trace(delta @ delta))

    basis_s = []
    for matrix in basis_full:
        projected = (
            matrix
            - np.trace(matrix @ delta_normalized) * delta_normalized
        )
        if np.linalg.norm(projected) > 1e-10:
            basis_s.append(projected / np.linalg.norm(projected, "fro"))

    return [matrix / np.linalg.norm(matrix, 2) for matrix in basis_s]
