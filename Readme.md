# Calculadora de Álgebra en Python 🧮

Proyecto educativo: calculadora algebraica con **versión consola** y **GUI con Tkinter**.

---

## 🔹 Qué hace

Esta calculadora permite realizar operaciones básicas de álgebra:  

- **Simplificar** expresiones algebraicas  
- **Factorizar** polinomios  
- **Resolver** ecuaciones lineales y cuadráticas  
- **Interfaz gráfica** opcional con Tkinter para mayor facilidad de uso  

---

## 🔹 Instalación

### 1️⃣ Instalar Python
- Descarga e instala Python 3.10+ desde [python.org](https://www.python.org/downloads/)  
- Marca la opción **Add Python to PATH** al instalar.

### 2️⃣ Abrir la terminal en la carpeta del proyecto
```powershell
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