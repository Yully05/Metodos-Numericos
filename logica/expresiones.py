"""Lectura segura de funciones y números escritos por el usuario.

El usuario escribe texto como "x^3 - 2*x - 5" y aquí se convierte en una función de Python
que se puede evaluar. Como se usa eval() (que ejecuta texto como código), se restringe
a una "lista blanca" de nombres para que no se pueda ejecutar nada peligroso.
"""
import cmath
import math
import re

# Nombres permitidos al evaluar una expresión (versión real): todas las funciones
# y constantes del módulo math (sin, cos, exp, pi, e, sqrt...) más alias en español.
NS = {k: getattr(math, k) for k in dir(math) if not k.startswith("_")}
NS.update({
    "abs": abs, "sen": math.sin, "ln": math.log, "log": math.log10,
    "arcsin": math.asin, "arccos": math.acos, "arctan": math.atan,
})

# Versión compleja de NS. Las funciones de `math` solo aceptan números reales,
# pero Taylor necesita evaluar f en el plano complejo, así que aquí se usan las
# equivalentes de `cmath` (mismos nombres, aceptan números complejos).
NSC = {k: getattr(cmath, k) for k in dir(cmath) if not k.startswith("_")}
NSC.update({
    "abs": abs, "sen": cmath.sin, "ln": cmath.log, "log": cmath.log10,
    "arcsin": cmath.asin, "arccos": cmath.acos, "arctan": cmath.atan,
})


def compilar(expr, variable="x", ns=NS):
    """Convierte un texto como 'x^3 - 2*x - 5' en una función de x.

    ns es el diccionario de nombres permitidos: NS (real) o NSC (complejo).
    Devuelve una función f(v) que evalúa la expresión con x = v.
    """
    # En Python la potencia es ** (el ^ significaría otra cosa), así que se traduce.
    
    expr = expr.strip().replace("^", "**")
    if not expr:
        raise ValueError("Falta escribir la función.")
    try:
        code = compile(expr, "<f>", "eval")
    except SyntaxError:
        raise ValueError(f"No entiendo la expresión: {expr}\n(Usa * para multiplicar: 2*x)")
    for nombre in code.co_names:
        if nombre != variable and nombre not in ns:
            raise ValueError(f"Nombre desconocido: '{nombre}'")

    def f(v):
        """__builtins__ vacío: dentro de la expresión no existe ninguna función de Python
        salvo las que se hayan permitido en ns."""
        return eval(code, {"__builtins__": {}}, {**ns, variable: v})
    return f


def numero(texto, nombre="valor"):
    """Lee un número; acepta expresiones como pi/2 o 1e-6."""
    try:
        return float(eval(texto.strip().replace("^", "**"), {"__builtins__": {}}, NS))
    except Exception:
        raise ValueError(f"'{nombre}' no es un número válido: {texto!r}")


def lista_numeros(texto, nombre):
    """Lee varios números separados por coma, punto y coma o espacio."""
    partes = [p for p in re.split(r"[,;\s]+", texto.strip()) if p]
    return [numero(p, nombre) for p in partes]
