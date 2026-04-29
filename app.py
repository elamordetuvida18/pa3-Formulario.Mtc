from flask import Flask, render_template, request, jsonify, abort
from src.generador_cuentas import limpiar_texto, generar_contrasena, generar_opciones_usuario, calcular_fecha_caducidad
from src.modelos import CuentaUsuario, crear_sesion
from datetime import datetime

app = Flask(__name__, template_folder='frontend')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generar', methods=['POST'])
def generar():
    data = request.get_json(silent=True) or {}
    for campo in ['nombres', 'apellidos', 'fechaInicio', 'diasVigencia']:
        if not data.get(campo):
            abort(400, description=f"Falta {campo}")
    nombres = data['nombres'].strip()
    apellidos = data['apellidos'].strip()
    fecha_ini = data['fechaInicio'].strip()
    dias = int(data['diasVigencia'])
    n_limp = [limpiar_texto(x) for x in nombres.split()]
    a_limp = [limpiar_texto(x) for x in apellidos.split()]
    pwd = generar_contrasena()
    ops = generar_opciones_usuario(n_limp, a_limp)
    cad = calcular_fecha_caducidad(fecha_ini, dias)
    session = crear_sesion()
    cuenta = CuentaUsuario(
        nombres=nombres, apellidos=apellidos,
        usuario=ops[0] + "@mtc.gob.pe", contrasena=pwd,
        fecha_caducidad=datetime.strptime(cad, "%d/%m/%Y").date()
    )
    try:
        session.add(cuenta)
        session.commit()
    except:
        session.rollback()
    finally:
        session.close()   # Cerramos la sesión para liberar recursos
    return jsonify(
        opciones=[f"{u}@mtc.gob.pe" for u in ops],
        contrasena=pwd,
        fecha_caducidad=cad
    )

@app.errorhandler(400)
def err(e):
    return jsonify(error=str(e.description)), 400

if __name__ == '__main__':
    app.run(debug=True)