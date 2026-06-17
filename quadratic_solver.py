import sympy

x = sympy.Symbol("x")


def quadratic(a, b, c):
    discriminant = b**2 - 4 * a * c
    roots = [
        (-b + sympy.sqrt(discriminant)) / (2 * a),
        (-b - sympy.sqrt(discriminant)) / (2 * a),
    ]
    return roots


result = quadratic(1, -5, 6)
print(result)
