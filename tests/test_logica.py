"""Pruebas de la lógica (no necesitan Tkinter).  Ejecutar:  python -m unittest discover tests"""
import math
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from logica import (NSC, compilar, numero, lista_numeros, polinomio_texto, unir_terminos, factor,
                    taylor_coeficientes, biseccion, newton_raphson, derivada_numerica,
                    lagrange, diferencias_divididas, evaluar_newton, newton_a_potencias)


class TestExpresiones(unittest.TestCase):
    def test_compilar_y_numero(self):
        self.assertEqual(compilar("x^2 + 1")(3), 10)
        self.assertAlmostEqual(numero("pi/2"), math.pi / 2)
        self.assertEqual(lista_numeros("1, 2 3;4", "x"), [1, 2, 3, 4])

    def test_nombre_desconocido(self):
        with self.assertRaises(ValueError):
            compilar("__import__('os')")


class TestTaylor(unittest.TestCase):
    def test_funciones_con_complejos(self):
        for expr, a, esperado in [("sen(x)", 0, [0, 1, 0, -1 / 6]),
                                  ("cos(x)", 0, [1, 0, -0.5, 0]),
                                  ("exp(x)", 0, [1, 1, 0.5, 1 / 6]),
                                  ("ln(x)", 1, [0, 1, -0.5, 1 / 3])]:
            coefs = taylor_coeficientes(compilar(expr, ns=NSC), a, 3)
            for c, e in zip(coefs, esperado):
                self.assertAlmostEqual(c, e, places=8, msg=expr)

    def test_grado_fuera_de_rango(self):
        with self.assertRaises(ValueError):
            taylor_coeficientes(compilar("x", ns=NSC), 0, 13)


class TestRaices(unittest.TestCase):
    def test_biseccion(self):
        raiz, filas = biseccion(compilar("x^3-2*x-5"), 2, 3, 1e-8, 100)
        self.assertAlmostEqual(raiz, 2.0945514815, places=6)
        self.assertEqual(len(filas[0]), 6)

    def test_biseccion_sin_cambio_de_signo(self):
        with self.assertRaises(ValueError):
            biseccion(compilar("x^2+1"), 0, 1, 1e-6, 50)

    def test_newton(self):
        f = compilar("x^3-2*x-5")
        for df in (compilar("3*x^2-2"), derivada_numerica(f)):
            raiz, _ = newton_raphson(f, df, 2, 1e-8, 50)
            self.assertAlmostEqual(raiz, 2.0945514815, places=6)

    def test_newton_derivada_cero(self):
        with self.assertRaises(ValueError):
            newton_raphson(compilar("x^2-1"), compilar("2*x"), 0, 1e-8, 10)


class TestInterpolacion(unittest.TestCase):
    def test_lagrange(self):
        valor, coef = lagrange([1, 2, 4], [1, 4, 16], 3)
        self.assertAlmostEqual(valor, 9)
        self.assertEqual(polinomio_texto([round(c, 9) for c in coef]), "P(x) = 1x^2")

    def test_diferencias_divididas(self):
        xs, ys = [1, 2, 3, 5], [1, 8, 27, 125]
        tabla, coefs = diferencias_divididas(xs, ys)
        self.assertEqual(coefs, [1, 7, 6, 1])
        self.assertAlmostEqual(evaluar_newton(xs, coefs, 4), 64)
        pot = newton_a_potencias(xs, coefs)
        for c, e in zip(pot, [0, 0, 0, 1]):
            self.assertAlmostEqual(c, e)

    def test_x_repetidos(self):
        with self.assertRaises(ValueError):
            diferencias_divididas([1, 1], [2, 3])
        with self.assertRaises(ValueError):
            lagrange([1, 1], [2, 3], 1)


class TestFormato(unittest.TestCase):
    def test_factor_y_terminos(self):
        self.assertEqual(factor(0), "x")
        self.assertEqual(factor(2), "(x - 2)")
        self.assertEqual(factor(-2), "(x + 2)")
        self.assertEqual(unir_terminos([(1, ""), (2, "x"), (-1, "x^2")]), "1 + 2·x - x^2")


if __name__ == "__main__":
    unittest.main()
