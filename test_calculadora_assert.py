import pytest
from calculadora import calculadora

"""
Pruebas básicas para validar el resultado de una función
- assert comprueba que el resultado sea el esperado
"""

def test_sumar_numeros():
    esperado = 3
    assert calculadora(1, 2, 'sumar') == esperado

def test_restar_numeros():
    esperado = 2
    assert calculadora(5, 3, 'restar') == esperado

def test_multiplicar_numeros():
    esperado = 6
    assert calculadora(2, 3, 'multiplicar') == esperado

def test_dividir_numeros():
    esperado = 2
    assert calculadora(6, 3, 'dividir') == esperado





