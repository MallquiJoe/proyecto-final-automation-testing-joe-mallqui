# proyecto-final-automation-testing-joel-mueras

Framework de automatización en Python con:
- Selenium WebDriver (UI tests contra https://www.saucedemo.com)
- Requests (API tests contra https://reqres.in)
- Pytest para ejecución y reporte HTML
- Page Object / utils para separar lógica
- GitHub Actions para CI

## Estructura
Ver la raíz del repo. Tests en `tests/`, utilidades en `utils/`.

## Requisitos
- Python 3.8+
- Chrome/Chromium (para ejecución local)
- ChromeDriver (se usa webdriver-manager para autodescarga)

## Ejecutar localmente
1. Crear virtualenv e instalar:
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt