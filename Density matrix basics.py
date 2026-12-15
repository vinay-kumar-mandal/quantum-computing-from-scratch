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

    