import pytest
from src.generador_cuentas import generar_opciones_usuario, limpiar_texto

@pytest.fixture
def datos():
    n=[limpiar_texto(x) for x in "Carlos Alberto".split()]
    a=[limpiar_texto(x) for x in "Quispe Rojas".split()]
    return n,a
def test_op1(datos):
    n,a=datos; assert generar_opciones_usuario(n,a)[0]=="cquispe"
def test_lista(datos):
    n,a=datos; assert isinstance(generar_opciones_usuario(n,a),list)
