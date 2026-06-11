@echo off
REM ============================================================
REM GreenScan — Iniciar Servidor Flask (Windows)
REM ============================================================

echo.
echo ╔════════════════════════════════════════════════════════╗
echo ║   🚀 GreenScan — Iniciando Servidor Flask             ║
echo ╚════════════════════════════════════════════════════════╝
echo.

REM Verificar Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python não encontrado no PATH
    pause
    exit /b 1
)

echo ✅ Python encontrado

REM Criar virtual environment se não existir
if not exist "venv" (
    echo 📦 Criando virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ❌ Erro ao criar virtual environment
        pause
        exit /b 1
    )
    echo ✅ Virtual environment criado
)

REM Ativar virtual environment
echo 📦 Ativando virtual environment...
call venv\Scripts\activate.bat

REM Instalar dependências
echo 📦 Instalando dependências...
pip install -q -r requirements.txt

if errorlevel 1 (
    echo ❌ Erro ao instalar dependências
    pause
    exit /b 1
)

echo ✅ Dependências instaladas

REM Iniciar servidor
echo.
echo 📡 Iniciando Flask em http://localhost:5000...
echo.
python run.py

pause
