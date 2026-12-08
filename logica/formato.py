"""Conversión de números y polinomios a texto legible. Aquí solo se produce texto;
no hay cálculo matemático."""


def fmt(v):
    """Número con 10 cifras significativas (1/3 -> 0.3333333333)."""
    return f"{v:.10g}"


def polinomio_texto(coef):
    """coef va de menor a mayor grado: [1, -3, 2] Devuelve 'P(x) = 2x^2 - 3x + 1'."""
    termos = []
    # Se recorre de mayor a menor grado para escribir el polinomio como se lee.
    for grado in range(len(coef) - 1, -1, -1):
        c = coef[grado]
        if abs(c) < 1e-12:          # coeficientes (casi) cero no se escriben
            continue
        signo = "-" if c < 0 else "+"
        c = abs(c)                  # el signo se coloca aparte, entre términos
        if grado == 0:
            cuerpo = f"{c:.6g}"
        elif grado == 1:
            cuerpo = f"{c:.6g}x"
        else:
            cuerpo = f"{c:.6g}x^{grado}"
        termos.append((signo, cuerpo))
    if not termos:
        return "P(x) = 0"
    # El primer término solo lleva signo si es negativo; los demás van con " + " / " - ".
    texto = ("-" if termos[0][0] == "-" else "") + termos[0][1]
    for s, c in termos[1:]:
        texto += f" {s} {c}"
    return "P(x) = " + texto


def factor(a):
    """Texto del factor (x - a): 'x' si a = 0, '(x - 2)' o '(x + 2)' en otro caso."""
    if abs(a) < 1e-12:
        return "x"
    return f"(x - {a:.6g})" if a > 0 else f"(x + {-a:.6g})"


def unir_terminos(terminos):
    """Une una lista de (coeficiente, texto_del_factor) en una sola expresión.
    Sirve para la forma de Taylor, c·(x-a)^k, y la de Newton, c·(x-x0)(x-x1)...
    Ejemplo: [(1, ""), (2, "x"), (-1, "x^2")] -> '1 + 2·x - x^2'.
    """
    partes = []
    for c, fac in terminos:
        if abs(c) < 1e-12:
            continue
        signo = "-" if c < 0 else "+"
        c = abs(c)
        if not fac:                      # término independiente: solo el número
            cuerpo = f"{c:.6g}"
        elif abs(c - 1) < 1e-12:         # coeficiente 1: se omite ("1·x" -> "x")
            cuerpo = fac
        else:
            cuerpo = f"{c:.6g}·{fac}"
        partes.append((signo, cuerpo))
    if not partes:
        return "0"
    texto = ("-" if partes[0][0] == "-" else "") + partes[0][1]
    for sg, cuerpo in partes[1:]:
        texto += f" {sg} {cuerpo}"
    return texto
