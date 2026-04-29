import pytest
from src.generador_cuentas import generar_contrasena

def test_long(): assert len(generar_contrasena())==12
def test_mayus(): assert any(c.isupper() for c in generar_contrasena())
def test_minus(): assert any(c.islower() for c in generar_contrasena())
def test_digit(): assert any(c.isdigit() for c in generar_contrasena())
def test_simbolo():
    s="!@#$%^&*()-_=+[]{}|;:,.<>?/"
    assert any(c in s for c in generar_contrasena())
def test_len_min():
    with pytest.raises(ValueError): generar_contrasena(3)
