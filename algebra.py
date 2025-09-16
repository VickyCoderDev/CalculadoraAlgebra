from sympy import symbols, simplify, factor, Eq, solve
x = symbols('x')
def simplificar(expr):
    return simplify(expr)
def factorizar(expr):
    return factor(expr)
def resolver_ecuacion(equation):
    left = equation.split('=')[0]
    right = equation.split('=')[1]
    return solve(Eq(eval(left), eval(right)), x)
