"""Método de Newton-Raphson.

Se parte de una estimación x_n y se reemplaza f por su recta tangente en ese punto:
    y = f(x_n) + f'(x_n)·(x - x_n)

La raíz de esa recta (y = 0) es la siguiente estimación:
    x_{n+1} = x_n - f(x_n) / f'(x_n)

Convergencia: si x_0 está suficientemente cerca de una raíz simple, el método es
CUADRÁTICO: el error se eleva aproximadamente al cuadrado en cada paso (e_{n+1} ≈ f''/(2f')·e_n²),
es decir, los dígitos correctos se duplican. Es mucho más rápido que la bisección,
pero no garantiza convergencia: puede divergir con un mal x_0 y falla si f'(x) ≈ 0 (tangente horizontal).
"""
from .formato import fmt


def derivada_numerica(f, h=1e-6):
    """Devuelve una función que aproxima f'(x) con diferencias centrales:

        f'(x) ≈ (f(x+h) - f(x-h)) / (2h)

    Tiene error de orden h² (mejor que la diferencia hacia adelante, de orden h).
    Se usa cuando el usuario no escribe la derivada.
    """
    def df(x):
        return (f(x + h) - f(x - h)) / (2 * h)
    return df


def newton_raphson(f, df, x0, tol, max_iter):
    """Devuelve (raíz, filas). Cada fila es (iter, xn, f(xn), f'(xn), xn+1, error) sin formatear."""
    filas, x = [], x0
    for i in range(1, max_iter + 1):
        fx = f(x)
        d = df(x)
        # Tangente (casi) horizontal: la fórmula dividiría por ~0 y se dispararía.
        if abs(d) < 1e-14:
            raise ValueError(f"f'(x) ≈ 0 en x = {fmt(x)}. El método no puede continuar.\nPrueba otro x0.")
        x_nuevo = x - fx / d                # paso de Newton
        error = abs(x_nuevo - x)            # tamaño del paso, como estimación del error
        filas.append((i, x, fx, d, x_nuevo, error))
        x = x_nuevo
        if error < tol:
            break
    return x, filas
