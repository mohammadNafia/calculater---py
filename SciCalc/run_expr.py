
from src.Services.calculator import Calculator

c = Calculator()
expressions = [
    "1+2+3+4*2/1-22=",
    "2+3*4=",
    "(2+3)*4=",
    "10//3=",
    "10%3=",
    "2**8=",
    "-5+10=",
]
for e in expressions:
    expr = e.rstrip('=')
    try:
        res = c._evaluate_expression(expr)
        print(f"{e} -> {res}")
    except Exception as ex:
        print(f"{e} -> Error: {ex}")
