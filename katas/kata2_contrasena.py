# kata2_contrasena.py – TDD para generación de contraseñas
# ====================================================================
import string
import secrets

# RED: test inicial que espera una contraseña de 12 caracteres
def generar_contrasena_v1() -> str:
    """Versión mínima: contraseña fija de longitud 12 (solo letras)"""
    return "Abcdef123456"

def test_v1():
    pwd = generar_contrasena_v1()
    assert len(pwd) == 12
    print("v1 pasa longitud")

# GREEN: añadimos requisitos de complejidad
def generar_contrasena_v2() -> str:
    """Añade al menos una mayúscula, minúscula, dígito y símbolo"""
    minus = string.ascii_lowercase
    mayus = string.ascii_uppercase
    digitos = string.digits
    especiales = "!@#$%^&*()-_=+"
    todos = minus+mayus+digitos+especiales
    pwd = [
        secrets.choice(minus),
        secrets.choice(mayus),
        secrets.choice(digitos),
        secrets.choice(especiales)
    ]
    for _ in range(8):  # 12 - 4 = 8
        pwd.append(secrets.choice(todos))
    secrets.SystemRandom().shuffle(pwd)
    return ''.join(pwd)

def test_v2():
    pwd = generar_contrasena_v2()
    assert len(pwd) == 12
    assert any(c.islower() for c in pwd)
    assert any(c.isupper() for c in pwd)
    assert any(c.isdigit() for c in pwd)
    assert any(c in string.punctuation or c in "!@#$%^&*()-_=+[]{}|;:,.<>?/" for c in pwd)
    print("v2 pasa complejidad")

# REFACTOR: permitir longitud variable y validar entrada
def generar_contrasena_v3(longitud: int = 12) -> str:
    if longitud < 4:
        raise ValueError("La longitud mínima es 4")
    minus = string.ascii_lowercase
    mayus = string.ascii_uppercase
    digitos = string.digits
    especiales = "!@#$%^&*()-_=+[]{}|;:,.<>?/"
    todos = minus+mayus+digitos+especiales
    pwd = [secrets.choice(minus), secrets.choice(mayus),
           secrets.choice(digitos), secrets.choice(especiales)]
    for _ in range(longitud - 4):
        pwd.append(secrets.choice(todos))
    secrets.SystemRandom().shuffle(pwd)
    return ''.join(pwd)

def test_v3():
    pwd12 = generar_contrasena_v3(12)
    assert len(pwd12) == 12
    pwd8 = generar_contrasena_v3(8)
    assert len(pwd8) == 8
    # Test de excepción con longitud inválida
    try:
        generar_contrasena_v3(3)
        assert False, "Debió lanzar ValueError"
    except ValueError:
        pass
    print("v3 pasa longitud variable y excepciones")

if __name__ == "__main__":
    test_v1()
    test_v2()
    test_v3()
    print("Kata 2 completada: TDD generar_contrasena")