"""Interpolación polinómica: Lagrange y diferencias divididas de Newton.

Dados n puntos (x_i, y_i) con x_i distintos, existe UN ÚNICO polinomio de grado a lo sumo
n-1 que pasa por todos. Lagrange y Newton son dos formas distintas de escribir ese mismo polinomio.

Los polinomios se representan como listas de coeficientes de menor a mayor grado:
[c0, c1, c2] significa c0 + c1·x + c2·x².

Aviso: con muchos puntos equiespaciados el polinomio puede oscilar mucho cerca de
los extremos (fenómeno de Runge); más puntos no siempre significa mejor aproximación.
"""

def validar_puntos(xs, ys):
    """Comprueba que haya la misma cantidad de x e y, al menos 2, y sin x repetidos."""
    if len(xs) != len(ys) or len(xs) < 2:
        raise ValueError("Necesitas la misma cantidad de x e y (mínimo 2 puntos).")
    # Con x repetidos habría divisiones por cero (x_i - x_j = 0) y el polinomio no sería único.
    if len(set(xs)) != len(xs):
        raise ValueError("Los valores de x no pueden repetirse.")


def _por_binomio(poli, raiz):
    """Multiplica el polinomio por (x - raiz) y devuelve el resultado.

    Si poli = Σ p_k x^k entonces  poli·(x - raiz) = Σ p_k x^(k+1) - raiz·Σ p_k x^k.
    Por eso cada p_k aporta al coeficiente k+1 (por la x) y al k (por el -raiz).
    """
    nuevo = [0.0] * (len(poli) + 1)
    for k, c in enumerate(poli):
        nuevo[k] += -raiz * c
        nuevo[k + 1] += c
    return nuevo


def lagrange(xs, ys, x_eval):
    """Devuelve (valor del polinomio en x_eval, coeficientes del polinomio expandido).
    Forma de Lagrange:
        P(x) = Σ_i  y_i · L_i(x),     L_i(x) = Π_{j≠i} (x - x_j) / (x_i - x_j)
    Cada L_i vale 1 en x_i y 0 en los demás x_j, así que P(x_i) = y_i.
    """
    validar_puntos(xs, ys)
    n = len(xs)

    # (1) Valor numérico en x_eval, directamente con la fórmula.
    total = 0.0
    for i in range(n):
        li = 1.0                                        # L_i(x_eval)
        for j in range(n):
            if i != j:
                li *= (x_eval - xs[j]) / (xs[i] - xs[j])
        total += ys[i] * li

    # (2) Polinomio expandido. Para cada i: numerador Π(x - x_j) construido
    #     multiplicando de a un binomio, y denominador Π(x_i - x_j) como número.
    #     Luego coef += y_i · numerador / denominador.
    coef = [0.0] * n
    for i in range(n):
        poli = [1.0]
        den = 1.0
        for j in range(n):
            if i != j:
                poli = _por_binomio(poli, xs[j])
                den *= xs[i] - xs[j]
        for k, c in enumerate(poli):
            coef[k] += ys[i] * c / den
    return total, coef


def diferencias_divididas(xs, ys):
    """Tabla de diferencias divididas.

    tabla[j][i] = f[x_i, ..., x_{i+j}]  (orden j, empezando en el punto i).
    Los coeficientes del polinomio de Newton son la primera entrada de cada
    orden: coefs[j] = tabla[j][0].
    """
    validar_puntos(xs, ys)
    n = len(xs)
    tabla = [list(ys)]      # orden 0: los propios y_i
    for j in range(1, n):
        previo = tabla[j - 1]
        # Cada columna sale de la anterior; tiene un elemento menos (n - j).
        tabla.append([(previo[i + 1] - previo[i]) / (xs[i + j] - xs[i])
                      for i in range(n - j)])
    coefs = [tabla[j][0] for j in range(n)]
    return tabla, coefs


def evaluar_newton(xs, coefs, x):
    """Evalúa P(x) = c0 + c1(x-x0) + c2(x-x0)(x-x1) + ... con esquema de Horner.
    Anidado así hace solo una multiplicación y una suma por término, sin recalcular
    productos. Se evalúa desde adentro hacia afuera.
    """
    valor = coefs[-1]
    for k in range(len(coefs) - 2, -1, -1):
        valor = valor * (x - xs[k]) + coefs[k]
    return valor


def newton_a_potencias(xs, coefs):
    """Pasa la forma de Newton a coeficientes de x^k (de menor a mayor grado)
    Se va acumulando la "base" B_j(x) = (x-x0)(x-x1)...(x-x_{j-1}) y se suma
    c_j · B_j(x) al resultado; después B_{j+1} = B_j · (x - x_j).
    """
    n = len(coefs)
    resultado = [0.0] * n
    base = [1.0]                      # (x-x0)(x-x1)... construido poco a poco
    for j, c in enumerate(coefs):
        for k, b in enumerate(base):
            resultado[k] += c * b         # resultado += c_j · B_j
        if j < n - 1:
            base = _por_binomio(base, xs[j])   # B_{j+1} = B_j · (x - x_j)
    return resultado
