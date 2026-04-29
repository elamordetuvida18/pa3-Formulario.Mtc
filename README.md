# Formulario MTC – Altas y Bajas de Acceso

Proyecto académico para demostrar **Pruebas Unitarias y TDD** con ORM.

## Estructura
- `frontend/`: Interfaz del formulario en HTML/CSS/JS.
- `katas/`: Tres katas que documentan el proceso Red-Green-Refactor.
- `src/`: Lógica de negocio (generador de cuentas, modelos ORM).
- `tests/`: Suite de pruebas unitarias e integración.
- `app.py`: Servidor Flask que expone el endpoint `/generar`.
- `main.py`: CLI alternativa.

## Instalación y ejecución
```bash
pip install -r requirements.txt
pytest tests/                 # Ejecuta todas las pruebas
python app.py                 # Levanta servidor en http://localhost:5000
python src/main.py            # Versión de línea de comandos