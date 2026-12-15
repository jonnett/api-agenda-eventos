@echo off
cd /d "%~dp0"
echo Instalando la API Agenda de Eventos...

set "PY=python"
where py >nul 2>&1 && set "PY=py -3"

if not exist "venv\Scripts\python.exe" (
  echo Creando el entorno virtual...
  %PY% -m venv venv
)

echo Instalando paquetes...
venv\Scripts\python.exe -m pip install -r requirements.txt

echo Creando la base de datos...
venv\Scripts\python.exe manage.py migrate

echo Cargando datos de ejemplo...
venv\Scripts\python.exe manage.py poblar

echo.
echo Listo. Para encender la API usa run.bat
pause
