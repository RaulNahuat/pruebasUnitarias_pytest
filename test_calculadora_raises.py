import pytest
from calculadora import calculadora

"""
Pruebas con pytest.raises para validar excepciones
- Comprueba que la función lance una excepción ante argumentos no válidos
- Criterio: La prueba pasa si la función lanza una excepcion cuando se le pasa un argumento no valido
"""

#Prueba 1: La prueba pasa
def test_err_sumar_numeros():
    with pytest.raises(ValueError):
        calculadora(1, "4", 'sumar')

#Prueba 2: La prueba no pasa
def test_err_dividir_numeros():
    with pytest.raises(ValueError):
        calculadora(6, 3, 'dividir')







