import pytest
from src.generador_cuentas import calcular_fecha_caducidad

def test_365(): assert calcular_fecha_caducidad("01/01/2025",365)=="01/01/2026"
def test_bisiesto(): assert calcular_fecha_caducidad("01/01/2024",60)=="01/03/2024"
def test_0(): assert calcular_fecha_caducidad("15/06/2025",0)=="15/06/2025"
def test_neg():
    with pytest.raises(ValueError): calcular_fecha_caducidad("01/01/2025",-1)
