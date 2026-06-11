@echo off
REM Script para setup inicial do backend Python no Windows

echo.
echo 🚀 Instalando GreenScan Backend (Python)...
echo.

REM Verificar se Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python não encontrado! Instale Python 3.9+ de https://www.python.org
    pause
    exit /b 1
)

for /f "tokens=2" %%i in ('python --version 2^>^&1') do set python_version=%%i
echo ✓ Python %python_version% detectado
echo.

REM Criar ambiente virtual
if not exist "venv\" (
    echo 📦 Criando ambiente virtual...
    python -m venv venv
)

REM Ativar ambiente virtual
echo 🔄 Ativando ambiente virtual...
call venv\Scripts\activate.bat

REM Instalar dependências
echo 📥 Instalando dependências...
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt

REM Copiar .env.example para .env se não existir
if not exist ".env" (
    echo 📝 Criando arquivo .env...
    copy .env.example .env
    echo ⚠️  IMPORTANTE: Edite o arquivo .env com suas credenciais!
)

echo.
echo ✅ Setup completo!
echo.
echo Próximos passos:
echo 1. Edite backend\.env com suas credenciais
echo 2. Rode: venv\Scripts\activate.bat
echo 3. Rode: python main.py
echo 4. Acesse: http://localhost:8000/docs
echo.
pause
