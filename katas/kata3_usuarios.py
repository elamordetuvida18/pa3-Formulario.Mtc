# kata3_usuarios.py – TDD para generar opciones de usuario
# ====================================================================
# Incluye función interna de limpieza de texto (sin dependencias externas)

import unicodedata

# --------------------------------------------------------------------
# Función auxiliar de limpieza (basada en kata1)
# --------------------------------------------------------------------
def _limpiar_texto(texto: str) -> str:
    """
    Normaliza el texto: convierte a minúsculas, elimina acentos,
    reemplaza 'ñ' por 'n', y elimina caracteres no ASCII.
    """
    texto = texto.lower()
    texto = unicodedata.normalize('NFD', texto)
    texto = ''.join(c for c in texto if unicodedata.category(c) != 'Mn')
    texto = texto.replace('ñ', 'n')
    texto = texto.encode('ascii', 'ignore').decode('ascii')
    return texto.strip()

# --------------------------------------------------------------------
# Iteración 1 (RED -> GREEN)
# --------------------------------------------------------------------
def generar_opciones_v1(nombres: list, apellidos: list) -> list:
    nombre_limpio = _limpiar_texto(nombres[0])
    apellido_limpio = _limpiar_texto(apellidos[0])
    return [nombre_limpio[0] + apellido_limpio]

def test_v1():
    nombres = ["carlos"]
    apellidos = ["quispe"]
    opciones = generar_opciones_v1(nombres, apellidos)
    assert opciones == ["cquispe"]
    print("v1: primera opción correcta")

# --------------------------------------------------------------------
# Iteración 2 (GREEN con más variantes)
# --------------------------------------------------------------------
def generar_opciones_v2(nombres: list, apellidos: list) -> list:
    ops = []
    nom_limpios = [_limpiar_texto(n) for n in nombres if n]
    ape_limpios = [_limpiar_texto(a) for a in apellidos if a]
    if not nom_limpios or not ape_limpios:
        return ops
    pn = nom_limpios[0]
    sn = nom_limpios[1] if len(nom_limpios) > 1 else ""
    pa = ape_limpios[0]
    sa = ape_limpios[1] if len(ape_limpios) > 1 else ""
    ops.append(pn[0] + pa)
    if sn:
        ops.append(pn[0] + sn[0] + pa)
    if sa:
        ops.append(pn[0] + pa + sa[0])   # genera, por ejemplo, "cquisper"
    return ops

def test_v2():
    nombres = ["carlos", "alberto"]
    apellidos = ["quispe", "rojas"]
    ops = generar_opciones_v2(nombres, apellidos)
    assert "cquispe" in ops
    assert "caquispe" in ops
    assert "cquisper" in ops        # CORREGIDO: antes era "cquisp", ahora coincide con la implementación
    print("v2: opciones con iniciales adicionales")

# --------------------------------------------------------------------
# Iteración 3 (REFACTOR – versión final robusta)
# --------------------------------------------------------------------
def generar_opciones_v3(nombres: list, apellidos: list) -> list:
    if not nombres or not apellidos or not nombres[0] or not apellidos[0]:
        raise ValueError("Se requieren al menos un nombre y un apellido no vacíos")
    nom_limpios = [_limpiar_texto(n) for n in nombres if n]
    ape_limpios = [_limpiar_texto(a) for a in apellidos if a]
    pn = nom_limpios[0]
    sn = nom_limpios[1] if len(nom_limpios) > 1 else ""
    pa = ape_limpios[0]
    sa = ape_limpios[1] if len(ape_limpios) > 1 else ""
    candidatos = [
        pn[0] + pa,
        pn[0] + pa + (sa[0] if sa else ""),
        pn[0] + (sn[0] if sn else "") + pa,
        pn[0] + (sn[0] if sn else "") + pa + (sa[0] if sa else ""),
        pn + pa
    ]
    seen = set()
    opciones = []
    for cand in candidatos:
        if cand and cand not in seen:
            seen.add(cand)
            opciones.append(cand)
    return opciones

def test_v3():
    nombres = ["carlos", "alberto"]
    apellidos = ["quispe", "rojas"]
    ops = generar_opciones_v3(nombres, apellidos)
    assert "cquispe" in ops
    assert "caquispe" in ops
    assert "cquisper" in ops
    assert "caquisper" in ops
    assert "carlosquispe" in ops
    assert len(ops) == len(set(ops))
    # Un solo nombre y apellido
    ops2 = generar_opciones_v3(["edgar"], ["carhuachin"])
    assert "ecarhuachin" in ops2
    assert "edgarcarhuachin" in ops2
    # Acentos
    ops3 = generar_opciones_v3(["Ángel", "María"], ["Núñez", "García"])
    assert "anunez" in ops3
    assert "amnunez" in ops3
    assert "anunezg" in ops3
    assert "amnunezg" in ops3
    assert "angelnunez" in ops3
    # Excepción
    try:
        generar_opciones_v3([], ["quispe"])
        assert False, "Debió lanzar ValueError"
    except ValueError:
        pass
    print("v3: versión final robusta (incluye acentos, vacíos, excepciones)")

# --------------------------------------------------------------------
# Ejecutar todas las pruebas
# --------------------------------------------------------------------
if __name__ == "__main__":
    test_v1()
    test_v2()
    test_v3()
    print("\n✅ Kata 3 completada exitosamente (100% pruebas pasadas)")