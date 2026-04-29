# kata3_usuarios.py – TDD para generar opciones de usuario
# ====================================================================
from src.generador_cuentas import limpiar_texto

# RED: pensamos en el primer caso: "Carlos Quispe" -> ["cquispe", ...]
def generar_opciones_v1(nombres: list, apellidos: list) -> list:
    """Versión inicial: solo primera letra del nombre + apellido"""
    return [nombres[0][0] + apellidos[0]]

def test_v1():
    nombres = ["carlos"]
    apellidos = ["quispe"]
    opciones = generar_opciones_v1(nombres, apellidos)
    assert opciones == ["cquispe"]
    print("v1: primera opción correcta")

# GREEN: añadimos variantes con inicial del segundo nombre/apellido
def generar_opciones_v2(nombres: list, apellidos: list) -> list:
    ops = []
    pn = nombres[0]
    pa = apellidos[0]
    sn = nombres[1] if len(nombres) > 1 else ""
    sa = apellidos[1] if len(apellidos) > 1 else ""
    ops.append(pn[0] + pa)
    if sn:
        ops.append(pn[0] + sn[0] + pa)
    if sa:
        ops.append(pn[0] + pa + sa[0])
    return ops

def test_v2():
    nombres = ["carlos", "alberto"]
    apellidos = ["quispe", "rojas"]
    ops = generar_opciones_v2(nombres, apellidos)
    assert "cquispe" in ops
    assert "caquispe" in ops
    assert "cquisp" in ops  # cambio: solo inicial del segundo apellido
    print("v2: opciones con iniciales adicionales")

# REFACTOR: eliminar duplicados y añadir variantes más comunes
def generar_opciones_v3(nombres: list, apellidos: list) -> list:
    if not nombres or not apellidos:
        raise ValueError("Faltan nombres o apellidos")
    pn = nombres[0]
    sn = nombres[1] if len(nombres) > 1 else ""
    pa = apellidos[0]
    sa = apellidos[1] if len(apellidos) > 1 else ""
    candidatos = [
        pn[0] + pa,
        pn[0] + pa + (sa[0] if sa else ""),
        pn[0] + (sn[0] if sn else "") + pa,
        pn[0] + (sn[0] if sn else "") + pa + (sa[0] if sa else ""),
        pn + pa
    ]
    seen = set()
    opciones = []
    for c in candidatos:
        if c and c not in seen:
            seen.add(c)
            opciones.append(c)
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
    assert len(ops) == len(set(ops))  # sin duplicados
    # prueba con un solo nombre/apellido
    ops2 = generar_opciones_v3(["edgar"], ["carhuachin"])
    assert "ecarhuachin" in ops2
    print("v3: versión final robusta")

if __name__ == "__main__":
    test_v1()
    test_v2()
    test_v3()
    print("Kata 3 completada: TDD generar_opciones_usuario")