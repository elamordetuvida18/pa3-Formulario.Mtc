"""Modelos ORM con SQLAlchemy para persistir cuentas institucionales del MTC."""
from sqlalchemy import create_engine, Column, Integer, String, Date, DateTime, func
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

class CuentaUsuario(Base):
    __tablename__ = 'cuentas'
    id = Column(Integer, primary_key=True, autoincrement=True)
    nombres = Column(String(200), nullable=False)
    apellidos = Column(String(200), nullable=False)
    usuario = Column(String(150), unique=True, nullable=False, index=True)
    contrasena = Column(String(30), nullable=False)
    fecha_caducidad = Column(Date, nullable=False)
    creado_en = Column(DateTime, server_default=func.now())

    def __repr__(self):
        return f"<CuentaUsuario usuario={self.usuario!r} caduca={self.fecha_caducidad}>"

    def as_dict(self):
        return {
            "id": self.id,
            "nombres": self.nombres,
            "apellidos": self.apellidos,
            "usuario": self.usuario,
            "fecha_caducidad": self.fecha_caducidad.strftime("%d/%m/%Y"),
        }

def crear_sesion(ruta='sqlite:///cuentas_mtc.db'):
    engine = create_engine(ruta, echo=False)
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    return Session()
