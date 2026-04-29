import pytest
from datetime import date
from src.modelos import CuentaUsuario, Base
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

@pytest.fixture
def db():
    engine = create_engine('sqlite:///:memory:')
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    s = Session()
    yield s
    s.close()   # Se cierra la sesión para evitar warnings

def test_crear(db):
    c = CuentaUsuario(
        nombres="A", apellidos="B", usuario="a@b",
        contrasena="Ab1!", fecha_caducidad=date.today()
    )
    db.add(c)
    db.commit()
    assert c.id is not None

def test_duplicado(db):
    db.add(CuentaUsuario(
        nombres="X", apellidos="Y", usuario="dup@b",
        contrasena="Ab1!", fecha_caducidad=date.today()
    ))
    db.commit()
    db.add(CuentaUsuario(
        nombres="Z", apellidos="W", usuario="dup@b",
        contrasena="Xy2!", fecha_caducidad=date.today()
    ))
    with pytest.raises(Exception):
        db.commit()
    db.rollback()