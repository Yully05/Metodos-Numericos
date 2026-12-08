"""Método de bisección

Teorema del valor intermedio: si f es continua en [a, b] y f(a)·f(b) < 0 (signos opuestos),
existe al menos una raíz de f dentro de [a, b].

Idea: se parte el intervalo por la mitad, c = (a+b)/2, y se queda con la mitad donde
sigue habiendo cambio de signo. Repetir encierra la raíz en intervalos cada vez más pequeños.

Error: tras n iteraciones el intervalo mide (b-a)/2^n, así que el punto medio está a lo sumo a
(b-a)/2^(n+1) de la raíz. Para lograr una tolerancia tol hacen falta aproximadamente
n ≥ log2((b-a)/tol) iteraciones. Converge siempre (si hay cambio de signo), pero despacio:
gana un bit binario de precisión por iteración.

Limitación: no ve raíces donde f toca el eje sin cruzarlo (como x² en 0).
"""


def biseccion(f, a, b, tol, max_iter):
    """Devuelve (raíz, filas). Cada fila es (iter, a, b, c, f(c), error) con números sin formatear."""
    fa, fb = f(a), f(b)
    # Condición del teorema: signos opuestos en los extremos.
    if fa * fb > 0:
        raise ValueError("f(a) y f(b) deben tener signos opuestos.\nCambia el intervalo [a, b].")
    filas, c = [], a
    for i in range(1, max_iter + 1):
        c = (a + b) / 2                 # punto medio del intervalo actual
        fc = f(c)
        error = abs(b - a) / 2          # cota del error: la raíz está a lo sumo a esta distancia de c
        filas.append((i, a, b, c, fc, error))
        # Se detiene si c es raíz exacta o si ya se alcanzó la tolerancia pedida.
        if fc == 0 or error < tol:
            break
        # Elegir la mitad que conserva el cambio de signo.
        if fa * fc < 0:
            b = c                       # la raíz está en [a, c]
        else:
            a, fa = c, fc               # la raíz está en [c, b]  (fb no se necesita volver a usar)
    return c, filas
