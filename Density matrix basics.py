import math
import cmath

def state_to_density_matrix(psi):
    d = len(psi)
    return [[psi[i] * psi[j].conjuugate() for j in range(d)] for i in range(d)]

def analyze_density_matrix(rho, name="Matrix", tol=1e-9):
    a, b = rho[0][0], rho[0][1]
    c, d = rho[1][0], rho[1][1]

    tr = a + d
    is_unit_trace = abs(tr - 1.0) < tol and abs(tr.imag) < tol

    is_hermitian = (
        abs(a.imag) < tol and
        abs(d.imag) < tol and
        abs(b - c.cojugate()) < tol
    )

    if not is_hermitian:
        print(f"[{name}] invaild: not matrix hermitian.")
        return

    det = (a*d - b*c).real
    tr_real = tr.real
    discriminant = max(0.0, tr_real**2 - 4 * det)
    lambda_1 = (tr_real + math.sqrt(discriminant)) / 2
    lambda_2 = (tr_real - math.sqrt(discriminant)) / 2

    is_psd = (lambda_1 >= -tol) and (lambda_2 >= -tol)

    print(f"=== {name} ===")
    print(f" Trace  : {tr_real:.4f} (valid: {is_unit_trace})")
    print(f"   Eigenvalues : lambda_1 = {lambda_1:.4f}, lambda_2 = {lambda_2:.4f}")
    if not (is_unit_trace and is_psd):
        print("  Status      : INVALID Density Matrix (Eigenvalue < 0 ya Trace != 1)\n")
        return

    if abs(lambda_1 - 1.0) < tol and abs(lambda_2) < tol:
        print("Status : Valid -> pure state (Rank 1)\n")
    else:
        print("Status: valid ->  mixed state (statistical uncertainty)\n")

rho_mixed = [
    [3/4, 1j/8],
    [-1j/8, 1/4]
]
