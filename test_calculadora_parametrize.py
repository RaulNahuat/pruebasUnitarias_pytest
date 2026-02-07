import pytest
from calculadora import calculadora

"""
Uso de pytest.mark.parametrize para probar múltiples casos en una sola prueba.
- Permite pasar varios conjuntos de datos
- Cada tupla representa un caso distinto
- La prueba se ejecuta una vez por caso
"""

#Prueba 1: todos pasan
@pytest.mark.parametrize(
    "num1, num2, operacion, esperado",
    [
        (1, 2, 'sumar', 3),
        (0, 5, 'restar', -5),
        (-1, 1, 'multiplicar', -1),
        (2.5, 2.5, 'dividir', 1),
    ]
)
def test_sumar_varios_casos_todos_pasan(num1, num2, operacion, esperado):
    assert calculadora(num1, num2, operacion) == esperado

#Prueba 2: algunos pasan, otros no
@pytest.mark.parametrize(
    "num1, num2, operacion, esperado",
    [
        (1, 2, 'sumar', 3),
        (0, 5, 'restar', 5),
        (-1, 1, 'multiplicar', 0),
        (2.5, 2.5, 'dividir', 5.0),
    ]
)
def test_sumar_varios_casos_algunos_pasan(num1, num2, operacion, esperado):
    assert calculadora(num1, num2, operacion) == esperado


