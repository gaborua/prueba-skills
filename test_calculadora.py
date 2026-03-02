import pytest
from calculadora import sumar, restar, multiplicar, dividir, potencia, factorial


# --- sumar ---

def test_sumar_positivos():
    assert sumar(2, 3) == 5

def test_sumar_negativos():
    assert sumar(-1, -1) == -2

def test_sumar_flotantes():
    assert sumar(1.5, 2.5) == 4.0

def test_sumar_con_cero():
    assert sumar(0, 5) == 5


# --- restar ---

def test_restar_positivos():
    assert restar(10, 3) == 7

def test_restar_resultado_negativo():
    assert restar(3, 10) == -7

def test_restar_con_cero():
    assert restar(5, 0) == 5


# --- multiplicar ---

def test_multiplicar_positivos():
    assert multiplicar(4, 5) == 20

def test_multiplicar_por_cero():
    assert multiplicar(100, 0) == 0

def test_multiplicar_negativos():
    assert multiplicar(-3, -2) == 6

def test_multiplicar_flotantes():
    assert multiplicar(2.5, 4) == 10.0


# --- dividir ---

def test_dividir_exacta():
    assert dividir(10, 2) == 5.0

def test_dividir_con_decimales():
    assert dividir(7, 2) == 3.5

def test_dividir_negativos():
    assert dividir(-10, 2) == -5.0

def test_dividir_por_cero():
    with pytest.raises(ValueError, match="No se puede dividir por cero"):
        dividir(10, 0)


# --- potencia ---

def test_potencia_positiva():
    assert potencia(2, 3) == 8

def test_potencia_cero():
    assert potencia(5, 0) == 1

def test_potencia_negativa():
    assert potencia(2, -1) == 0.5

def test_potencia_base_cero():
    assert potencia(0, 5) == 0


# --- factorial ---

def test_factorial_cero():
    assert factorial(0) == 1

def test_factorial_uno():
    assert factorial(1) == 1

def test_factorial_cinco():
    assert factorial(5) == 120

def test_factorial_diez():
    assert factorial(10) == 3628800

def test_factorial_negativo():
    with pytest.raises(ValueError, match="número negativo"):
        factorial(-1)
