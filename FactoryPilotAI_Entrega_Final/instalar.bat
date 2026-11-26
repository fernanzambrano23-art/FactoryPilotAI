
@echo off
chcp 65001 >nul
title FactoryPilot AI - Instalador
color 0A
cd /d "%~dp0"

echo ==========================================
echo         FACTORYPILOT AI V2.0
echo          INSTALADOR DEL SISTEMA
echo ==========================================
echo.

echo [1/7] Verificando Python 3.13...

py -3.13 --version

if errorlevel 1 (
    echo ERROR: Python 3.13 no esta instalado.
    echo Descargalo desde https://www.python.org/downloads/
    pause
    exit /b 1
)

echo.
echo [2/7] Configurando entorno virtual...

if not exist ".venv\Scripts\python.exe" (
    py -3.13 -m venv .venv
    if errorlevel 1 goto error
)

echo Entorno virtual disponible.

echo.
echo [3/7] Instalando dependencias...

".venv\Scripts\python.exe" -m pip install --upgrade pip
if errorlevel 1 goto error

".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto error

echo.
echo [4/7] Configurando base de datos SQLite...

".venv\Scripts\python.exe" manage.py migrate
if errorlevel 1 goto error

echo.
echo [5/7] Verificando Ollama...

where ollama >nul 2>&1

if errorlevel 1 (
    echo ADVERTENCIA: Ollama no esta instalado.
    echo Descargalo desde https://ollama.com/download/windows
    echo El simulador podra funcionar mediante reglas.
    goto verificar
)

ollama --version

powershell -NoProfile -Command "try { Invoke-RestMethod 'http://127.0.0.1:11434/api/tags' -TimeoutSec 3 | Out-Null; exit 0 } catch { exit 1 }"

if errorlevel 1 (
    start "Ollama" /min ollama serve
    timeout /t 5 /nobreak >nul
)

echo.
echo [6/7] Verificando modelo de inteligencia artificial...

ollama show qwen2.5:1.5b >nul 2>&1

if errorlevel 1 (
    echo Descargando modelo Qwen2.5:1.5b...
    ollama pull qwen2.5:1.5b
    if errorlevel 1 goto error
) else (
    echo Modelo de inteligencia artificial disponible.
)

:verificar

echo.
echo [7/7] Verificando el aplicativo...

".venv\Scripts\python.exe" manage.py check
if errorlevel 1 goto error

".venv\Scripts\python.exe" manage.py test
if errorlevel 1 goto error

echo.
echo ==========================================
echo       INSTALACION BASE COMPLETADA
echo ==========================================
echo.
echo Para abrir FactoryPilot AI:
echo Ejecuta iniciar.bat
echo.
echo Si Ollama no estaba instalado,
echo completa su instalacion para habilitar la IA.
echo.

pause
exit /b 0

:error

echo.
echo ==========================================
echo         ERROR DE INSTALACION
echo ==========================================
echo Revisa los mensajes anteriores.
echo Verifica Python, Ollama y la conexion a Internet.

pause
exit /b 1
