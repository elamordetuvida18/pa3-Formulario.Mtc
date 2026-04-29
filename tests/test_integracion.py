import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as c:
        yield c

def test_raiz(client):
    r = client.get('/')
    assert r.status_code == 200

def test_gen_ok(client):
    r = client.post('/generar', json={
        "nombres": "Carlos",
        "apellidos": "Quispe",
        "fechaInicio": "01/01/2025",
        "diasVigencia": "30"
    })
    assert r.status_code == 200
    data = r.get_json()
    assert "opciones" in data
    assert len(data["opciones"]) > 0
    assert "contrasena" in data
    assert "fecha_caducidad" in data

def test_gen_falta_campo(client):
    r = client.post('/generar', json={"nombres": "A"})
    assert r.status_code == 400