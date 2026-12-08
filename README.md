# Herramienta Computacional de Métodos Numéricos

<div align="center">

![Estado](https://img.shields.io/badge/estado-Terminado-yellow?style=for-the-badge)
![Plataforma](https://img.shields.io/badge/plataforma-Escritorio-0078D6?style=for-the-badge&logo=windows&logoColor=white)

</div>
<div align="center">

<a href="https://www.python.org/"><img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/python/python-original.svg" title="Python" alt="Python" width="40" height="40"/></a>
&nbsp;&nbsp;&nbsp;&nbsp;
<a href="https://code.visualstudio.com/"><img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/vscode/vscode-original.svg" title="Visual Studio Code" alt="Visual Studio Code" width="40" height="40"/></a>

</div>

## Descripción del Proyecto

Este repositorio contiene el desarrollo de un proyecto universitario realizado en parejas, cuyo objetivo principal es **implementar la programación como una herramienta práctica para resolver problemas de análisis numérico**. 

A través de este software, automatizamos los cálculos y algoritmos matemáticos vistos en clase, permitiendo obtener aproximaciones rápidas, precisas y reduciendo el margen de error humano en procesos iterativos complejos.

---

## Métodos Implementados

El programa cuenta con módulos dedicados para el cálculo de los siguientes temas fundamentales:

### 1. Aproximación de Funciones
* **Polinomios de Taylor:** Aproximación de funciones derivables alrededor de un punto dado $x_0$ mediante una suma de términos calculados a partir de sus derivadas:
  $$P_n(x) = \sum_{k=0}^{n} \frac{f^{(k)}(x_0)}{k!}(x - x_0)^k$$
  El usuario **no necesita derivar**: los coeficientes $c_k = f^{(k)}(x_0)/k!$ se obtienen con la **fórmula integral de Cauchy**, evaluando $f$ en puntos complejos de un círculo alrededor de $x_0$ y aplicando una transformada discreta de Fourier. Es más precisa que derivar numéricamente, sobre todo en órdenes altos.

### 2. Búsqueda de Raíces
* **Método de Bisección:** Algoritmo cerrado que divide repetidamente un intervalo $[a, b]$ a la mitad y selecciona el subintervalo donde la función cambia de signo ($f(a) \cdot f(b) < 0$).
* **Método de Newton-Raphson:** Algoritmo abierto de rápida convergencia que utiliza la recta tangente (primera derivada) para aproximar la raíz de una función:
  $$x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}$$

### 3. Interpolación Polinómica
* **Interpolación de Lagrange:** Construcción de un polinomio único de grado menor o igual a $n$ que pasa exactamente por un conjunto de $n+1$ puntos dados:
  $$P(x) = \sum_{i=0}^{n} y_i \prod_{j \neq i} \frac{x - x_j}{x_i - x_j}$$
* **Diferencias Divididas de Newton:** Cálculo incremental del polinomio interpolador, ideal para añadir nuevos puntos de datos sin tener que recalcular todo el polinomio desde cero:
  $$P(x) = f[x_0] + f[x_0,x_1](x-x_0) + f[x_0,x_1,x_2](x-x_0)(x-x_1) + \cdots$$

> Lagrange y Newton producen **el mismo polinomio** (es único); solo cambia la forma de escribirlo. La aplicación muestra ambas formas, y la tabla de diferencias divididas completa.


---

## Estructura del Proyecto

La lógica matemática está separada de la interfaz gráfica, de modo que los métodos se pueden usar y probar sin abrir ninguna ventana.

```
Metodos-Numericos/
├── Proyecto_Simulacion.py     # Punto de entrada: abre la aplicación
├── logica/                    # Matemática (no depende de Tkinter)
│   ├── expresiones.py         # Lectura segura de funciones y números
│   ├── formato.py             # Números y polinomios a texto
│   ├── taylor.py              # Polinomio de Taylor (fórmula de Cauchy)
│   ├── biseccion.py           # Método de bisección
│   ├── newton_raphson.py      # Método de Newton-Raphson
│   └── interpolacion.py       # Lagrange y diferencias divididas
├── interfaz/                  # Ventana y pantallas (Tkinter)
│   └── app.py                 # Clase App y una pantalla por método
└── tests/
    └── test_logica.py         # Pruebas de la lógica
```

---

## Requisitos

* **Python 3.8 o superior.** No se necesita instalar librerías externas: solo se usa la biblioteca estándar.
* **Tkinter**, que ya viene incluido en las instalaciones de Python para Windows y macOS. En Linux puede requerir instalarlo: `sudo apt install python3-tk`.

---

## Cómo Escribir las Funciones

Los campos de función aceptan expresiones de texto:

| Se escribe | Significado |
|---|---|
| `x^3 - 2*x - 5` | Potencias con `^` y producto con `*` (no se puede omitir) |
| `sin(x)`, `sen(x)`, `cos(x)`, `tan(x)` | Trigonométricas |
| `exp(x)`, `e^x` | Exponencial |
| `ln(x)`, `log(x)` | Logaritmo natural y logaritmo base 10 |
| `sqrt(x)`, `abs(x)` | Raíz cuadrada y valor absoluto |
| `pi`, `e` | Constantes (también valen en campos numéricos: `pi/2`, `1e-6`) |

Las listas de puntos (interpolación) se separan con comas, punto y coma o espacios.

---

## Limitaciones Conocidas

* **Taylor:** la función debe ser derivable en un círculo de radio 0.5 alrededor del centro. Si hay un punto problemático cerca (por ejemplo `ln(x)` con centro en 0), el resultado puede ser incorrecto: se recomienda elegir un centro alejado de las singularidades. El grado máximo es 12.
* **Bisección:** requiere $f(a) \cdot f(b) < 0$ y no detecta raíces donde la función solo toca el eje sin cruzarlo (como $x^2$ en 0).
* **Newton-Raphson:** puede divergir con un mal valor inicial y se detiene si $f'(x) \approx 0$. Si no se escribe la derivada, se aproxima numéricamente.
* **Interpolación:** con muchos puntos equiespaciados el polinomio puede oscilar cerca de los extremos (fenómeno de Runge).

---

## Pruebas

Las pruebas verifican los métodos con casos de resultado conocido (por ejemplo, interpolar los puntos de $x^3$ debe devolver $x^3$):

```bash
python -m unittest discover tests
```

---

## Objetivos de Aprendizaje

- **Traducción Matemática a Código:** Llevar fórmulas y teoremas matemáticos a una lógica de programación estructurada.
- **Análisis de Error y Convergencia:** Comprender cómo influyen las tolerancias, el número de iteraciones y los valores iniciales en la exactitud de los resultados.
- **Trabajo Colaborativo:** Aplicar buenas prácticas de desarrollo en equipo, división de tareas y control de versiones.

---

## Cómo Ejecutar el Proyecto

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/Yully05/Herramienta-Computacional-de-Metodos-Numericos.git
   ```
2. **Ingresar a la carpeta del proyecto:**
   ```bash
   cd Metodos-Numericos
   ```
3. **Ejecutar el programa principal:**
   ```bash
   python Proyecto_Simulacion.py
   ```

---

## Autores

<div align="center">

<table>
  <tr>
    <td align="center">
      <a href="https://github.com/SantiagoLopezUV">
        <img src="https://github.com/SantiagoLopezUV.png?size=120" width="120" height="120" style="border-radius:50%" alt="Integrante 1"/><br/>
        <sub><b>Santiago López</b></sub>
      </a>
    </td>
    <td align="center">
      <a href="https://github.com/Yully05">
        <img src="https://github.com/Yully05.png?size=120" width="120" height="120" style="border-radius:50%" alt="Integrante 2"/><br/>
        <sub><b>Yully Velandia</b></sub>
      </a>
    </td>
  </tr>
</table>

</div>

---

## Contexto Académico

* **Asignatura:** Simulación y Computación Numérica
* **Institución:** Universidad del Valle
* **Periodo:** 2026-II
