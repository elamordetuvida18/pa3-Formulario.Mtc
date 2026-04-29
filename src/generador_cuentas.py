"""Lógica de negocio para generación de cuentas MTC."""
import unicodedata, secrets, string
from datetime import datetime, timedelta

def limpiar_texto(texto: str) -> str:
    texto = texto.lower().replace('ñ','n').replace('Ñ','n')
    texto = unicodedata.normalize('NFD', texto)
    return texto.encode('ascii','ignore').decode('ascii').strip()

def generar_contrasena(longitud: int = 12) -> str:
    if longitud < 4: raise ValueError("Mínimo 4")
    minus = string.ascii_lowercase; mayus = string.ascii_uppercase
    digitos = string.digits; especiales = "!@#$%^&*()-_=+[]{}|;:,.<>?/"
    todos = minus+mayus+digitos+especiales
    pwd = [secrets.choice(minus), secrets.choice(mayus),
           secrets.choice(digitos), secrets.choice(especiales)]
    for _ in range(longitud-4): pwd.append(secrets.choice(todos))
    secrets.SystemRandom().shuffle(pwd)
    return ''.join(pwd)

def generar_opciones_usuario(nombres: list, apellidos: list) -> list:
    if not nombres or not apellidos: raise ValueError("Faltan datos")
    pn = nombres[0]; sn = nombres[1] if len(nombres)>1 else ""
    pa = apellidos[0]; sa = apellidos[1] if len(apellidos)>1 else ""
    ini1=pn[0]; ini2=sn[0] if sn else ""
    ape2ini=sa[0] if sa else ""
    candidatos=[ini1+pa, ini1+pa+ape2ini,
                ini1+ini2+pa if ini2 else ini1+pa+sa[:2],
                ini1+ini2+pa+ape2ini if ini2 else ini1+pa+ape2ini,
                pn+pa]
    seen=set(); opciones=[]
    for c in candidatos:
        if c not in seen and c: seen.add(c); opciones.append(c)
    return opciones

def calcular_fecha_caducidad(fecha_inicio: str, dias: int) -> str:
    if dias<0: raise ValueError("Días negativos")
    fecha = datetime.strptime(fecha_inicio, "%d/%m/%Y")
    return (fecha + timedelta(days=dias)).strftime("%d/%m/%Y")
