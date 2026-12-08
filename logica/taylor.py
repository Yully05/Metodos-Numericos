"""Polinomio de Taylor.

El polinomio de Taylor de grado n de f alrededor de a es

    P_n(x) = c_0 + c_1 (x-a) + c_2 (x-a)^2 + ... + c_n (x-a)^n,   con  c_k = f^(k)(a) / k!

Lo difícil es obtener las derivadas f^(k)(a). Derivar a mano exigiría que el usuario
las escriba, y derivar numéricamente pierde precisión rápidamente al subir el orden.

Este programa usa otro camino: la FÓRMULA INTEGRAL DE CAUCHY. Para una función
analítica (derivable en el plano complejo) en un círculo de radio r alrededor de a:

    c_k = f^(k)(a) / k! = (1 / 2πi) ∮ f(z) / (z-a)^(k+1) dz

Parametrizando el círculo como z = a + r·e^{iθ} (dz = i·r·e^{iθ} dθ) queda

    c_k = 1 / (2π r^k) · ∫₀^{2π} f(a + r e^{iθ}) · e^{-ikθ} dθ

Esa integral se aproxima con la regla del trapecio usando N puntos igualmente
espaciados, θ_j = 2πj/N. Para funciones periódicas y suaves, el trapecio es
extremadamente preciso, y la suma resultante es justamente una transformada
discreta de Fourier (DFT):

    c_k ≈ 1 / (N r^k) · Σ_{j=0}^{N-1} f(a + r e^{iθ_j}) · e^{-i k θ_j}

LIMITACIÓN: la fórmula solo es válida si f es derivable en TODO el círculo de radio r.
Si hay una singularidad dentro (por ejemplo ln(x) con a = 0, o 1/(x-0.3) con a = 0),
el resultado es incorrecto y no se produce ningún error. Usa un centro `a` que
esté a más de r de cualquier punto problemático de la función.
"""
import cmath
import math

GRADO_MAX = 12


def taylor_coeficientes(fc, a, n, r=0.5, N=64):
    """Coeficientes c_k = f^(k)(a) / k!  para k = 0..n.

    Se usa la fórmula integral de Cauchy: se evalúa f en N puntos complejos de un
    círculo de radio r alrededor de a. Así no hay que derivar a mano ni usar
    derivadas numéricas (que pierden precisión en órdenes altos).

    fc debe ser la función compilada con NSC (acepta números complejos).
    """
    if not 0 <= n <= GRADO_MAX:
        raise ValueError(f"El grado n debe estar entre 0 y {GRADO_MAX}.")
    try:
        # Evaluar f en N puntos del círculo  (números complejos).
        puntos = [fc(a + r * cmath.exp(2j * math.pi * j / N)) for j in range(N)]
        coefs = []
        for k in range(n + 1):
            s = sum(p * cmath.exp(-2j * math.pi * j * k / N) for j, p in enumerate(puntos)) / N
            c = (s / r ** k).real
            coefs.append(0.0 if abs(c) < 1e-11 else c)
    except Exception:
        # Fallo de evaluación (dominio, división por cero...): mensaje claro para el usuario.
        raise ValueError("No pude calcular el polinomio en ese centro.\n"
                         "La función debe estar definida y ser derivable cerca de a.") from None
    if not all(math.isfinite(c) for c in coefs):
        raise ValueError("No pude calcular el polinomio en ese centro.\n"
                         "La función debe estar definida y ser derivable cerca de a.")
    return coefs
