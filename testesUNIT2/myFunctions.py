from math import sqrt

def soma(a:int,b:int)->int:
    if type(a) == str:
        if len(a) == 0 or a.isspace():
            a = 0
        elif "." in a:
            a = float(a)
        else:
            a = int(a)
    if type(b) == str:
        if len(b) == 0 or b.isspace():
            b = 0
        elif "." in b:
            b = float(b)
        else:
            b = int(b)

    # Remove round para somar o valor real
    return a + b


def produto(a:int,b:int)->int:
    if type(a) == str:
        if len(a) == 0 or a.isspace():
            a = 0
        elif "." in a:
            a = float(a)
        else:
            a = int(a)
    if type(b) == str:
        if len(b) == 0 or b.isspace():
            b = 0
        elif "." in b:
            b = float(b)
        else:
            b = int(b)

    # Sem arredondamento para o produto real
    return a * b


def equacaoParabolica(a,b,c):
    d = (b**2) - (4*a*c)
    if d < 0:
        raise ValueError("Delta negativo, raízes complexas não suportadas")
    if a == 0:
        raise ZeroDivisionError("Coeficiente 'a' não pode ser zero")
    x0 = (-b + sqrt(d)) / (2 * a)
    x1 = (-b - sqrt(d)) / (2 * a)
    return x0, x1
