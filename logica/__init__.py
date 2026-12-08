"""Lógica matemática del proyecto. No depende de Tkinter, se puede usar y probar sola."""
from .expresiones import NS, NSC, compilar, numero, lista_numeros
from .formato import fmt, polinomio_texto, factor, unir_terminos
from .taylor import taylor_coeficientes
from .biseccion import biseccion
from .newton_raphson import newton_raphson, derivada_numerica
from .interpolacion import (validar_puntos, lagrange, diferencias_divididas,
                            evaluar_newton, newton_a_potencias)
