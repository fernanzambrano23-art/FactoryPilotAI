
@echo off
chcp 65001 >nul
title FactoryPilot AI - Inicio del simulador
color 0A
cd /d "%~dp0"

echo ==========================================
echo          FACTORYPILOT AI V2.0
echo     Simulador de lineas productivas
echo ==========================================
echo.

echo [1/5] Verificando entorno virtual...

if not exist ".venv\Scripts\python.exe" (
    echo ERROR: No se encuentra el entorno virtual.
    echo Ejecuta primero instalar.bat.
    pause
    exit /b 1
)

echo Entorno virtual disponible.
echo.

echo [2/5] Verificando Ollama...

where ollama >nul 2>&1

if errorlevel 1 (
    echo ADVERTENCIA: Ollama no esta instalado
    echo o no se encuentra en el PATH.
    echo El simulador utilizara el asistente por reglas.
    goto django
)

powershell -NoProfile -Command "try { Invoke-RestMethod 'http://127.0.0.1:11434/api/tags' -TimeoutSec 3 | Out-Null; exit 0 } catch { exit 1 }"

if errorlevel 1 (
    echo Iniciando servidor Ollama...
    start "Ollama" /min ollama serve
    timeout /t 5 /nobreak >nul
)

echo [3/5] Verificando modelo de IA...

ollama show qwen2.5:1.5b >nul 2>&1

if errorlevel 1 (
    echo ADVERTENCIA: Modelo de IA no disponible.
    echo Para instalarlo ejecuta:
    echo ollama pull qwen2.5:1.5b
) else (
    echo Modelo Qwen2.5 disponible.
)

:django

echo.
echo [4/5] Verificando Django...

".venv\Scripts\python.exe" manage.py check

if errorlevel 1 goto error

".venv\Scripts\python.exe" manage.py migrate

if errorlevel 1 goto error

echo.
echo [5/5] Iniciando FactoryPilot AI...
echo.
echo Direccion: http://127.0.0.1:8000/
echo No cierres esta ventana mientras uses el simulador.
echo.

start "" powershell -NoProfile -WindowStyle Hidden -Command "for ($i=0; $i -lt 30; $i++) { try { Invoke-WebRequest 'http://127.0.0.1:8000/' -UseBasicParsing -TimeoutSec 2 | Out-Null; Start-Process 'http://127.0.0.1:8000/'; exit } catch { Start-Sleep -Seconds 1 } }"

".venv\Scripts\python.exe" manage.py runserver 127.0.0.1:8000 --noreload

pause
exit /b

:error
echo.
echo ERROR: No se pudo iniciar FactoryPilot AI.
pause
exit /b 1
