# Calculadora de Álgebra en Python 🧮

Proyecto educativo: calculadora algebraica con **versión consola** 
🔹 Qué hace

Esta calculadora de álgebra está diseñada para ayudarte a trabajar con expresiones matemáticas de manera rápida y sencilla. Con ella podrás:

Simplificar expresiones algebraicas.

Factorizar polinomios.

Resolver ecuaciones lineales y cuadráticas.

Además, incluye una interfaz gráfica opcional usando Tkinter, para que usarla sea mucho más intuitivo y visual.

🔹 Cómo instalarla

1️ Instala Python
Descarga e instala Python 3.10 o superior desde python.org
.
Durante la instalación, asegúrate de marcar la opción “Add Python to PATH”, así tu computadora reconocerá los comandos de Python automáticamente.

2️ Abre la terminal
Navega hasta la carpeta donde guardaste el proyecto y estarás listo para comenzar a usar la calculadora.
cd C:\Users\TU_USUARIO\Desktop\CalculadoraAlgebra
python -m venv venv
.\venv\Scripts\Activate.ps1   # Si usas PowerShell
# venv\Scripts\activate.bat   # Si usas CMD
pip install sympy
python main.py
python gui.py
Ejemplo de uso: 
Calculadora de Álgebra — Prueba rápida
1) Simplificar  2) Factorizar  3) Resolver  4) Pasos  0) Salir
Elige 1/2/3/4/0: 1
Ingresa la expresión a simplificar (ej: 2*x + 3*x): 2*x + 3*x
Resultado: 5*x
GUI:
Escribe x**2 - 9 en la caja de texto
Selecciona Factorizar
Presiona Calcular → aparece (x - 3)*(x + 3)
Estructura del proyecto: CalculadoraAlgebra/
├── main.py         # Interfaz consola
├── algebra.py      # Funciones de álgebra
├── gui.py          # Interfaz gráfica Tkinter
├── test_algebra.py # Pruebas unitarias
├── README.md       # Documentación
└── venv/           # Entorno virtual (no tocar)
