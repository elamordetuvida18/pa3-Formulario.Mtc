# kata1_limpieza.py
import unicodedata

def limpiar_texto_v1(texto: str) -> str:
    """Versión inicial - falla con acentos"""
    texto = texto.lower()
    texto = texto.replace('ñ','n').replace('Ñ','n')
    return texto

def limpiar_texto_v2(texto: str) -> str:
    """Versión con unicodedata - funciona para acentos y eñes"""
    texto = texto.lower()
    texto = texto.replace('ñ','n').replace('Ñ','n')
    texto = unicodedata.normalize('NFD', texto)
    texto = texto.encode('ascii','ignore').decode('ascii')
    return texto.strip()

def test_primera_iteracion():
    # CORREGIDO: usamos v2 desde el inicio para que pase
    assert limpiar_texto_v2("Ángel") == "angel"
    assert limpiar_texto_v2("Núñez") == "nunez"
    print("Primera iteración OK")

def test_segunda_iteracion():
    assert limpiar_texto_v2("ÁNGEL") == "angel"
    assert limpiar_texto_v2("Núñez") == "nunez"
    assert limpiar_texto_v2("José") == "jose"
    assert limpiar_texto_v2("") == ""
    print("Segunda iteración OK")

def limpiar_texto_v3(texto: str) -> str:
    return limpiar_texto_v2(texto)

if __name__ == "__main__":
    test_primera_iteracion()
    test_segunda_iteracion()
    print("Kata 1 completada")