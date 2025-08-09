import pytest
import myFunctions


def test_soma():
    assert myFunctions.soma(1, 2) == 3
    assert myFunctions.soma("3", "4") == 7
    assert myFunctions.soma("3.7", "4.1") == 7.8
    assert myFunctions.soma("", " ") == 0
    assert myFunctions.soma("  ", "") == 0
    assert myFunctions.soma("-3", "5") == 2
    assert myFunctions.soma(-2, 3) == 1


def test_produto():
    assert myFunctions.produto(3, 5) == 15
    assert myFunctions.produto("2", "3") == 6
    assert myFunctions.produto("2.5", "4.5") == 11.25
    assert myFunctions.produto("", " ") == 0
    assert myFunctions.produto("  ", "") == 0
    assert myFunctions.produto("-3", "5") == -15
    assert myFunctions.produto(-2, 3) == -6


def test_equacaoParabolica():
    x0, x1 = myFunctions.equacaoParabolica(1, -3, 2)
    assert round(x0, 5) == 2.0
    assert round(x1, 5) == 1.0

    x0, x1 = myFunctions.equacaoParabolica(1, 2, 1)
    assert round(x0, 5) == -1.0
    assert round(x1, 5) == -1.0

    with pytest.raises(ValueError):
        myFunctions.equacaoParabolica(1, 0, 1)  # delta negativo

    with pytest.raises(ZeroDivisionError):
        myFunctions.equacaoParabolica(0, 2, 1)  # a = 0, divisão por zero
