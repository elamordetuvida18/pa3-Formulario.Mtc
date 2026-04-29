"""Interfaz de línea de comandos del generador de cuentas MTC."""
from src.modelos import CuentaUsuario, crear_sesion
from src.generador_cuentas import limpiar_texto, generar_contrasena, generar_opciones_usuario, calcular_fecha_caducidad
from datetime import datetime

def main():
    nombres = input("Nombre(s): ").strip()
    apellidos = input("Apellido(s): ").strip()
    fecha_ini = input("Fecha inicio (DD/MM/AAAA): ").strip()
    dias = int(input("Días de vigencia: "))
    n_list = [limpiar_texto(x) for x in nombres.split()]
    a_list = [limpiar_texto(x) for x in apellidos.split()]
    pwd = generar_contrasena()
    ops = generar_opciones_usuario(n_list, a_list)
    cad = calcular_fecha_caducidad(fecha_ini, dias)
    print("\nOpciones:")
    for i,usr in enumerate(ops,1): print(f"{i}) {usr}@mtc.gob.pe")
    print(f"Contraseña: {pwd}\nCaducidad: {cad}")
    session = crear_sesion()
    cuenta = CuentaUsuario(
        nombres=nombres, apellidos=apellidos,
        usuario=ops[0]+"@mtc.gob.pe", contrasena=pwd,
        fecha_caducidad=datetime.strptime(cad,"%d/%m/%Y").date())
    session.add(cuenta); session.commit()
    print("Guardado en BD.")
if __name__=="__main__": main()
