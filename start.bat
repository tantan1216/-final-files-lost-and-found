@echo off
setlocal
cd /d "%~dp0"

python -c "import flask" >nul 2>&1
if errorlevel 1 (
  echo Installing Flask...
  python -m pip install -r requirements.txt
)

echo Starting Lost and Found Portal...
echo URL: http://127.0.0.1:8000/  (press Ctrl+C to stop the server)
start "" /b powershell -NoProfile -Command "Start-Sleep -Seconds 2; Start-Process 'http://127.0.0.1:8000/'"
python server.py

pause
