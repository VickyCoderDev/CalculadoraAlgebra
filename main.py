from algebra import simplificar, factorizar, resolver_ecuacion
print("Calculadora de Álgebra — Prueba rápida")
print("1) Simplificar  2) Factorizar  3) Resolver")
op = input("Elige 1/2/3: ")
if op == "1":
    expr = input("Ingresa la expresión a simplificar (ej: 2*x + 3*x): ")
    print("Resultado:", simplificar(expr))
elif op == "2":
    expr = input("Ingresa la expresión a factorizar (ej: x**2 + 2*x): ")
    print("Resultado:", factorizar(expr))
elif op == "3":
    eq = input("Ingresa la ecuación a resolver (ej: 2*x+3=7): ")
    print("Resultado:", resolver_ecuacion(eq))
else:
    print("Opción inválida")
