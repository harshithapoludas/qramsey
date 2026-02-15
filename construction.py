import numpy as np

def construct_one_dim_S_perp(d):
    """
    Construct S = Delta^perp where Delta = diag([d-1, -1, -1, ..., -1])
    S^perp = span{Delta}
    dim(S^perp) = 1
    We know alpha(S) = 2 exactly
    """
    Delta = np.diag([d-1] + [-1]*(d-1))
    # Delta is traceless: trace = (d-1) + (d-1)*(-1) = 0 ✓
    
    # S is the orthogonal complement to Delta in the space of Hermitian matrices
    # For computation, we'll work with a basis of S
    # Basis: all traceless Hermitian matrices orthogonal to Delta
    
    return Delta

def get_basis_S(d, Delta):
    """
    Generate orthonormal basis for S = Delta^perp
    """
    # All traceless Hermitian matrices
    basis_full = []
    
    # Diagonal traceless (d-1 independent)
    for i in range(d-1):
        M = np.zeros((d,d))
        M[i,i] = 1
        M[d-1,d-1] = -1
        basis_full.append(M)
    
    # Off-diagonal Hermitian
    for i in range(d):
        for j in range(i+1, d):
            # Real part
            M_real = np.zeros((d,d), dtype=complex)
            M_real[i,j] = 1
            M_real[j,i] = 1
            basis_full.append(M_real)
            
            # Imaginary part
            M_imag = np.zeros((d,d), dtype=complex)
            M_imag[i,j] = 1j
            M_imag[j,i] = -1j
            basis_full.append(M_imag)
    
    # Orthogonalize against Delta using Gram-Schmidt
    # Inner product: <A,B> = Tr(A^† B) = Tr(A B) for Hermitian
    Delta_normalized = Delta / np.sqrt(np.trace(Delta @ Delta))
    
    basis_S = []
    for M in basis_full:
        # Remove component along Delta
        M_proj = M - np.trace(M @ Delta_normalized) * Delta_normalized
        if np.linalg.norm(M_proj) > 1e-10:
            basis_S.append(M_proj / np.linalg.norm(M_proj, 'fro'))
    
    # Normalize to operator norm ≤ 1
    basis_S_normalized = [M / np.linalg.norm(M, 2) for M in basis_S]
    
    return basis_S_normalized
