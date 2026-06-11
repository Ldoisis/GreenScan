@echo off
REM ============================================================
REM GreenScan — Script para Iniciar Backend + Frontend Juntos
REM Windows CMD
REM ============================================================

echo.
echo [34m╔════════════════════════════════════════════════════════╗[0m
echo [34m║   🚀 GreenScan — Iniciando Backend + Frontend         ║[0m
echo [34m╚════════════════════════════════════════════════════════╝[0m
echo.

REM 1. Verificar se venv existe
if not exist "backend\venv" (
    echo [33m⚠️  venv não encontrado. Criando...
    cd backend
    python -m venv venv
    call venv\Scripts\activate.bat
    pip install -r requirements.txt > nul 2>&1
    cd ..
    echo [32m✅ venv criado[0m
)

REM 2. Iniciar Backend em background
echo [33m📡 Iniciando Backend (http://localhost:8000)...[0m
cd backend
call venv\Scripts\activate.bat
start "GreenScan Backend" python main.py
cd ..

timeout /t 2 /nobreak

echo [32m✅ Backend iniciado[0m
echo    Docs: http://localhost:8000/docs
echo.

REM 3. Iniciar Frontend
echo [33m🎨 Iniciando Frontend (http://localhost:3000)...[0m
echo [32m✅ Frontend iniciado[0m
echo    App: http://localhost:3000
echo.

echo [32m━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━[0m
echo [32m🎉 Ambos os serviços estão rodando![0m
echo [32m━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━[0m
echo.
echo Feche a janela do Backend manualmente para parar
echo.

REM 4. Iniciar Frontend (bloqueia)
npm run dev
