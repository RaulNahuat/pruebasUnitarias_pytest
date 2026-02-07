import pytest
from calculadora import calculadora

"""
Uso de @pytest.mark.skip para omitir pruebas
- Permite excluir casos específicos durante la ejecución
- útil para pruebas en desarrollo o bugs conocidos
"""

@pytest.mark.parametrize(
    "num1, num2, operacion, esperado",
    [
        (1, 2, 'sumar', 3),
        pytest.param(0, 5, 'restar', -5, marks=pytest.mark.skip(reason="En revisión")), #omitido
        (10, 2, 'dividir',5 ),
        pytest.param(10, 2, 'mulltiplicar', 12, marks=pytest.mark.skip(reason="Bug conocido")), #omitido
    ]
)

def test_casos_omitidos(num1, num2, operacion, esperado):
    assert calculadora(num1, num2, operacion) == esperado

#omitir una prueba completa
@pytest.mark.skip(reason="Funcionalidad aún no completada")
def test_potencia():
    assert calculadora(2, 3, 'potencia') == 8


    