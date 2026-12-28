import random

from django.shortcuts import render

WORDS = [
    "python", "django", "template", "variable", "function", "keyboard", "algorithm", "database",
    "request", "response", "browser", "network", "package", "module", "object", "string", "integer",
    "iterate", "compile", "runtime", "pointer", "recursion", "boolean", "decorator", "generator",
]


def index(request):
    return render(request, 'speed_test/index.html')


def type_test(request):
    """Intro page on GET; on POST start a round with 10 random words checked client side."""
    if request.method == "POST":
        words = random.sample(WORDS, 10)
        return render(request, 'speed_test/start_type_test.html', {'words': words})
    return render(request, 'speed_test/type_test.html')


def equ_solve(request):
    """Ten linear equations a*x + b = c with integer solutions, timed client side."""
    equations = []
    for _ in range(10):
        a = random.choice([n for n in range(-9, 10) if n not in (0, 1)])
        x = random.randint(-12, 12)
        b = random.randint(-20, 20)
        equations.append({'a': a, 'b': b, 'c': a * x + b, 'x': x})
    return render(request, 'speed_test/equ_solve.html', {'equations': equations})
