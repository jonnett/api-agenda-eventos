@echo off
cd /d "%~dp0"
if not exist "venv\Scripts\python.exe" (
  echo Primero ejecuta install.bat
  pause
  exit /b 1
)
echo API en http://127.0.0.1:8000/api/v1/
echo Para detenerla cierra esta ventana o presiona Ctrl+C.
venv\Scripts\python.exe manage.py runserver
pause
