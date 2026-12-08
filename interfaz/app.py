"""Interfaz gráfica (Tkinter).

Aquí solo se dibuja la ventana, se leen los campos y se muestran resultados.
Todos los cálculos están en el paquete `logica`.
"""
import math
import random
import tkinter as tk
from tkinter import ttk, messagebox

from logica import (NSC, compilar, numero, lista_numeros,
                    fmt, polinomio_texto, factor, unir_terminos,
                    taylor_coeficientes, biseccion, newton_raphson, derivada_numerica,
                    validar_puntos, lagrange, diferencias_divididas,
                    evaluar_newton, newton_a_potencias)


# ───────────────────────── Colores y fuentes ─────────────────────────
BG = "#0f1b3d"        # fondo azul oscuro
PANEL = "#16264f"     # panel central
ACCENT = "#f5b82e"    # amarillo
BTN = "#2a4a9b"
BTN_HOVER = "#3a62c8"
TEXT = "#f2f5ff"
SOFT = "#8fa3d9"
FONT = "Helvetica"

SIMBOLOS = ["∑", "∫", "π", "√", "∞", "Δ", "θ", "λ", "≈", "≠", "≤", "≥", "±",
            "f(x)", "dx", "x²", "eˣ", "sen x", "cos x", "ln x", "f′(x)", "∂", "φ", "σ",
            "x₀", "xₙ", "÷", "×", "∈", "∀", "lim", "→", "α", "β", "μ", "ε"]
COLORES_SIMB = ["#2b4380", "#35529b", "#3d5fb3", "#4a6cc2", "#6a5a2a", "#7a6430"]


def fmt_fila(fila):
    """Da formato a una fila de tabla (la primera columna es el número de iteración)."""
    return (fila[0], *[fmt(v) for v in fila[1:]])


class App(tk.Tk):
    """Ventana principal. Un único panel central. Cada pantalla (menú, Taylor, bisección...)
    vacía ese panel con limpiar() y vuelve a construir sus widgets.
    """

    def __init__(self):
        super().__init__()
        self.title("Métodos Numéricos")
        self.geometry("980x740")
        self.minsize(820, 680)
        self.configure(bg=BG)

        self.canvas = tk.Canvas(self, bg=BG, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        # Fondo decorativo (símbolos y formas).
        rng = random.Random(7)
        self.fondo = [(rng.random(), rng.random(), rng.choice(SIMBOLOS),
                       rng.randint(16, 40), rng.choice(COLORES_SIMB)) for _ in range(55)]
        self.formas = [(rng.random(), rng.random(), rng.choice(["circulo", "triangulo", "cuadrado"]),
                        rng.randint(18, 40), rng.choice(COLORES_SIMB)) for _ in range(14)]

        self.panel = tk.Frame(self.canvas, bg=PANEL, padx=30, pady=24,
                              highlightbackground=ACCENT, highlightthickness=2)
        self.ventana = self.canvas.create_window(0, 0, window=self.panel, anchor="center")
        self.canvas.bind("<Configure>", self.redibujar)

        estilo = ttk.Style(self)
        estilo.theme_use("clam")
        estilo.configure("Treeview", background="#0f1b3d", fieldbackground="#0f1b3d",
                         foreground=TEXT, rowheight=24, borderwidth=0)
        estilo.configure("Treeview.Heading", background=BTN, foreground=TEXT,
                         font=(FONT, 10, "bold"))
        estilo.map("Treeview", background=[("selected", BTN_HOVER)])

        self.menu()

    # ----- fondo -----
    def redibujar(self, event=None):
        """Se ejecuta al cambiar el tamaño de la ventana: centra el panel y repinta el fondo."""
        w, h = self.canvas.winfo_width(), self.canvas.winfo_height()
        self.canvas.coords(self.ventana, w / 2, h / 2)
        self.canvas.delete("bg")
        # ejes y curvas
        self.canvas.create_line(0, h * 0.5, w, h * 0.5, fill="#22377a", tags="bg")
        self.canvas.create_line(w * 0.5, 0, w * 0.5, h, fill="#22377a", tags="bg")
        seno = []
        for px in range(0, w + 8, 8):
            seno += [px, h * 0.5 - math.sin(px / w * 4 * math.pi) * h * 0.18]
        if len(seno) >= 4:
            self.canvas.create_line(*seno, fill="#3d5fb3", width=2, smooth=True, tags="bg")
        para = []
        for px in range(0, w + 8, 8):
            t = (px - w / 2) / (w / 2)
            para += [px, h * 0.9 - t * t * h * 0.6]
        if len(para) >= 4:
            self.canvas.create_line(*para, fill="#6a5a2a", width=2, smooth=True, tags="bg")
        # formas
        for rx, ry, tipo, s, col in self.formas:
            x, y = rx * w, ry * h
            if tipo == "circulo":
                self.canvas.create_oval(x - s, y - s, x + s, y + s, outline=col, width=2, tags="bg")
            elif tipo == "cuadrado":
                self.canvas.create_rectangle(x - s, y - s, x + s, y + s, outline=col, width=2, tags="bg")
            else:
                self.canvas.create_polygon(x, y - s, x - s, y + s, x + s, y + s,
                                           outline=col, fill="", width=2, tags="bg")
        # símbolos
        for rx, ry, txt, size, col in self.fondo:
            self.canvas.create_text(rx * w, ry * h, text=txt, fill=col,
                                    font=(FONT, size, "bold"), tags="bg")
        self.canvas.tag_lower("bg")

    # ----- utilidades de UI -----
    def limpiar(self):
        """Destruye todos los widgets del panel (se llama al cambiar de pantalla)."""
        for w in self.panel.winfo_children():
            w.destroy()

    def boton(self, parent, texto, comando, ancho=26, color=BTN, fuente=13):
        b = tk.Button(parent, text=texto, command=comando, width=ancho, bg=color, fg=TEXT,
                      activebackground=BTN_HOVER, activeforeground=TEXT, relief="flat",
                      font=(FONT, fuente, "bold"), cursor="hand2", pady=8, bd=0)
        b.bind("<Enter>", lambda e: b.config(bg=BTN_HOVER if color == BTN else "#ffd35e"))
        b.bind("<Leave>", lambda e: b.config(bg=color))
        return b

    def titulo(self, texto, sub=None):
        tk.Label(self.panel, text=texto, bg=PANEL, fg=ACCENT,
                 font=(FONT, 22, "bold")).pack(pady=(0, 4))
        if sub:
            tk.Label(self.panel, text=sub, bg=PANEL, fg=SOFT, font=(FONT, 10)).pack(pady=(0, 12))

    def campos(self, definiciones):
        """definiciones: lista de (etiqueta, valor_por_defecto). Devuelve lista de Entry."""
        marco = tk.Frame(self.panel, bg=PANEL)
        marco.pack(pady=4)
        entradas = []
        for i, (et, defecto) in enumerate(definiciones):
            tk.Label(marco, text=et, bg=PANEL, fg=TEXT, font=(FONT, 11),
                     anchor="e").grid(row=i, column=0, sticky="e", padx=8, pady=4)
            e = tk.Entry(marco, width=34, font=(FONT, 12), bg="#0f1b3d", fg=TEXT,
                         insertbackground=ACCENT, relief="flat",
                         highlightbackground=BTN, highlightthickness=1)
            e.insert(0, defecto)
            e.grid(row=i, column=1, padx=8, pady=4)
            entradas.append(e)
        return entradas

    def tabla(self, columnas, anchos, alto=9):
        marco = tk.Frame(self.panel, bg=PANEL)
        marco.pack(pady=8, fill="x")
        return self.construir_tabla(marco, columnas, anchos, alto)

    def construir_tabla(self, marco, columnas, anchos, alto=9):
        tv = ttk.Treeview(marco, columns=columnas, show="headings", height=alto)
        for c, a in zip(columnas, anchos):
            tv.heading(c, text=c)
            tv.column(c, width=a, anchor="center")
        sb = ttk.Scrollbar(marco, orient="vertical", command=tv.yview)
        tv.configure(yscrollcommand=sb.set)
        tv.pack(side="left", fill="x", expand=True)
        sb.pack(side="right", fill="y")
        return tv

    def barra_botones(self, calcular):
        fila = tk.Frame(self.panel, bg=PANEL)
        fila.pack(pady=8)
        self.boton(fila, "Calcular", calcular, ancho=14, color=ACCENT).pack(side="left", padx=6)
        self.boton(fila, "← Volver", self.menu, ancho=14).pack(side="left", padx=6)
        # el texto del botón amarillo debe verse
        fila.winfo_children()[0].config(fg="#1b1b1b", activeforeground="#1b1b1b")

    def resultado(self):
        lbl = tk.Label(self.panel, text="", bg=PANEL, fg="#7dffb0",
                       font=(FONT, 13, "bold"), wraplength=700, justify="center")
        lbl.pack(pady=4)
        return lbl

    # ───────── Pantalla: menú ─────────
    def menu(self):
        self.limpiar()
        self.titulo("∑  Métodos Numéricos  ∫", "Elige un método")
        opciones = [("1 · Polinomio de Taylor", self.pantalla_taylor),
                    ("2 · Bisección", self.pantalla_biseccion),
                    ("3 · Newton-Raphson", self.pantalla_newton),
                    ("4 · Interpolación de Lagrange", self.pantalla_lagrange),
                    ("5 · Diferencias divididas", self.pantalla_diferencias),
                    ("6 · Futuro", self.pantalla_futuro)]
        rejilla = tk.Frame(self.panel, bg=PANEL)
        rejilla.pack()
        for i, (texto, cmd) in enumerate(opciones):
            self.boton(rejilla, texto, cmd, ancho=28, fuente=13).grid(
                row=i // 2, column=i % 2, padx=8, pady=7)
        tk.Label(self.panel, text="Santiago López · Yully Velandia · Univalle Tuluá", bg=PANEL,
                 fg=SOFT, font=(FONT, 9)).pack(pady=(14, 0))


    # ───────── Pantalla: polinomio de Taylor ─────────
    def pantalla_taylor(self):
        """Polinomio de Taylor: tabla con cada término y la suma parcial, y el error final."""
        self.limpiar()
        self.titulo("Polinomio de Taylor", "Grado de 0 a 12. No tienes que derivar: la app calcula las derivadas.")
        fx, ea, en, ex = self.campos([("f(x) =", "e^x"), ("Centro a =", "0"),
                                      ("Grado n =", "4"), ("Evaluar en x =", "0.5")])
        tv = self.tabla(("k", "f⁽ᵏ⁾(a)", "Término", "Pₖ(x)"), (50, 190, 190, 190), alto=7)
        res = self.resultado()
        poli = tk.Label(self.panel, text="", bg=PANEL, fg=TEXT, font=(FONT, 11),
                        wraplength=700, justify="center")
        poli.pack(pady=4)

        def calcular():
            """Lee los campos, pide los coeficientes a `logica` y llena la tabla con cada término y la suma parcial."""
            try:
                f = compilar(fx.get())
                fc = compilar(fx.get(), ns=NSC)  # versión compleja para derivadas
                a = numero(ea.get(), "a")
                n = int(numero(en.get(), "n"))
                x = numero(ex.get(), "x")
                coefs = taylor_coeficientes(fc, a, n)
                real = f(x)
            except Exception as err:
                messagebox.showerror("Error", str(err))
                return
            tv.delete(*tv.get_children())
            suma = 0.0
            for k, c in enumerate(coefs):
                termino = c * (x - a) ** k
                suma += termino
                tv.insert("", "end", values=(k, fmt(c * math.factorial(k)), fmt(termino), fmt(suma)))
            res.config(text=f"P{n}({ex.get().strip()}) ≈ {fmt(suma)}")
            terminos = [(c, "" if k == 0 else factor(a) + (f"^{k}" if k > 1 else ""))
                        for k, c in enumerate(coefs)]
            poli.config(text=f"f({ex.get().strip()}) = {fmt(real)}   |   Error = {fmt(abs(real - suma))}\n"
                             f"P(x) = {unir_terminos(terminos)}")

        self.barra_botones(calcular)

    # ───────── Pantalla: bisección ─────────
    def pantalla_biseccion(self):
        """Bisección: una fila por iteración con el intervalo [a, b], el punto medio y el error."""
        self.limpiar()
        self.titulo("Método de Bisección", "Usa ^ para potencias y * para multiplicar. Funciones: sin, cos, exp, ln, sqrt…")
        fx, ea, eb, et, ei = self.campos([("f(x) =", "x^3 - 2*x - 5"), ("a =", "2"), ("b =", "3"),
                                          ("Tolerancia =", "1e-6"), ("Máx. iteraciones =", "100")])
        tv = self.tabla(("Iter", "a", "b", "c", "f(c)", "Error"), (50, 130, 130, 130, 130, 110))
        res = self.resultado()

        def calcular():
            """Lee los campos, ejecuta la bisección y muestra una fila por iteración."""
            try:
                f = compilar(fx.get())
                raiz, filas = biseccion(f, numero(ea.get(), "a"), numero(eb.get(), "b"),
                                        numero(et.get(), "tolerancia"), int(numero(ei.get(), "iteraciones")))
            except Exception as err:
                messagebox.showerror("Error", str(err))
                return
            tv.delete(*tv.get_children())
            for fila in filas:
                tv.insert("", "end", values=fmt_fila(fila))
            res.config(text=f"Raíz ≈ {fmt(raiz)}   ({len(filas)} iteraciones)")

        self.barra_botones(calcular)

    # ───────── Pantalla: Newton-Raphson ─────────
    def pantalla_newton(self):
        """Newton-Raphson: una fila por iteración con x_n, f(x_n), f'(x_n) y x_{n+1}."""
        self.limpiar()
        self.titulo("Método de Newton-Raphson", "Si dejas f′(x) vacío, la derivada se calcula numéricamente.")
        fx, dfx, ex0, et, ei = self.campos([("f(x) =", "x^3 - 2*x - 5"), ("f′(x) (opcional) =", "3*x^2 - 2"),
                                            ("x₀ =", "2"), ("Tolerancia =", "1e-8"),
                                            ("Máx. iteraciones =", "50")])
        tv = self.tabla(("Iter", "xₙ", "f(xₙ)", "f′(xₙ)", "xₙ₊₁", "Error"), (50, 125, 125, 125, 125, 110))
        res = self.resultado()

        def calcular():
            """Lee los campos, ejecuta Newton-Raphson y muestra una fila por iteración."""
            try:
                f = compilar(fx.get())
                if dfx.get().strip():
                    df = compilar(dfx.get())
                else:
                    df = derivada_numerica(f)
                raiz, filas = newton_raphson(f, df, numero(ex0.get(), "x₀"),
                                             numero(et.get(), "tolerancia"),
                                             int(numero(ei.get(), "iteraciones")))
            except Exception as err:
                messagebox.showerror("Error", str(err))
                return
            tv.delete(*tv.get_children())
            for fila in filas:
                tv.insert("", "end", values=fmt_fila(fila))
            res.config(text=f"Raíz ≈ {fmt(raiz)}   ({len(filas)} iteraciones)")

        self.barra_botones(calcular)

    # ───────── Pantalla: Lagrange ─────────
    def pantalla_lagrange(self):
        """Lagrange: valor del polinomio interpolador en un punto y su forma expandida."""
        self.limpiar()
        self.titulo("Interpolación de Lagrange", "Escribe los valores separados por coma o espacio.")
        ex, ey, ev = self.campos([("Valores de x =", "1, 2, 4"), ("Valores de y =", "1, 4, 16"),
                                  ("Evaluar en x =", "3")])
        res = self.resultado()
        poli = tk.Label(self.panel, text="", bg=PANEL, fg=TEXT, font=(FONT, 12),
                        wraplength=700, justify="center")
        poli.pack(pady=4)

        def calcular():
            """Lee los puntos, interpola con Lagrange y muestra el valor y el polinomio."""
            try:
                xs = lista_numeros(ex.get(), "x")
                ys = lista_numeros(ey.get(), "y")
                validar_puntos(xs, ys)
                valor, coef = lagrange(xs, ys, numero(ev.get(), "x a evaluar"))
            except Exception as err:
                messagebox.showerror("Error", str(err))
                return
            res.config(text=f"P({ev.get().strip()}) ≈ {fmt(valor)}")
            poli.config(text=polinomio_texto(coef))

        self.barra_botones(calcular)

    # ───────── Pantalla: diferencias divididas ─────────
    def pantalla_diferencias(self):
        """Diferencias divididas: tabla triangular, forma de Newton y forma expandida."""
        self.limpiar()
        self.titulo("Diferencias divididas de Newton", "Escribe los valores separados por coma o espacio.")
        ex, ey, ev = self.campos([("Valores de x =", "1, 2, 3, 5"), ("Valores de y =", "1, 8, 27, 125"),
                                 ("Evaluar en x =", "4")])
        marco = tk.Frame(self.panel, bg=PANEL)
        marco.pack(pady=8, fill="x")
        res = self.resultado()
        poli = tk.Label(self.panel, text="", bg=PANEL, fg=TEXT, font=(FONT, 11),
                        wraplength=700, justify="center")
        poli.pack(pady=4)

        def calcular():
            """Lee los puntos, arma la tabla de diferencias divididas y muestra el valor y el polinomio."""
            try:
                xs = lista_numeros(ex.get(), "x")
                ys = lista_numeros(ey.get(), "y")
                validar_puntos(xs, ys)
                tabla, coefs = diferencias_divididas(xs, ys)
                valor = evaluar_newton(xs, coefs, numero(ev.get(), "x a evaluar"))
            except Exception as err:
                messagebox.showerror("Error", str(err))
                return
            n = len(xs)
            for w in marco.winfo_children():
                w.destroy()
            columnas = ["i", "xᵢ", "f[xᵢ]"] + [f"Orden {j}" for j in range(1, n)]
            ancho = max(70, 720 // len(columnas))
            tv = self.construir_tabla(marco, columnas, [40] + [ancho] * (len(columnas) - 1), alto=min(n, 7))
            for i in range(n):
                fila = [i, fmt(xs[i])]
                for j in range(n):
                    fila.append(fmt(tabla[j][i]) if i < n - j else "")
                tv.insert("", "end", values=fila)
            res.config(text=f"P({ev.get().strip()}) ≈ {fmt(valor)}")
            newton = unir_terminos([(c, "".join(factor(xs[k]) for k in range(j)))
                                    for j, c in enumerate(coefs)])
            poli.config(text=f"Forma de Newton: P(x) = {newton}\n"
                        f"Expandido: {polinomio_texto(newton_a_potencias(xs, coefs))}")

        self.barra_botones(calcular)

    # ───────── Pantalla: futuro ─────────
    def pantalla_futuro(self):
        """Marcador de lugar para un módulo futuro"""
        self.limpiar()
        self.titulo("Futuro")
        tk.Label(self.panel, text="🚧  Próximamente  🚧", bg=PANEL, fg=TEXT,
                 font=(FONT, 20)).pack(pady=30)
        self.boton(self.panel, "← Volver", self.menu, ancho=14).pack(pady=8)
