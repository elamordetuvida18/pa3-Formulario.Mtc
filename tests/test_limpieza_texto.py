import pytest
from src.generador_cuentas import limpiar_texto

@pytest.mark.parametrize("e,s",[
    ("Ángel","angel"),("Núñez","nunez"),("ÁLVAREZ","alvarez"),
    ("José","jose"),("",""),("abc","abc"),("Ñoño","nono")])
def test_limpiar(e,s): assert limpiar_texto(e)==s
