#!/bin/bash
# ============================================================
# GreenScan — Iniciar Servidor Flask
# ============================================================

echo ""
echo "╔════════════════════════════════════════════════════════╗"
echo "║   🚀 GreenScan — Iniciando Servidor Flask             ║"
echo "╚════════════════════════════════════════════════════════╝"
echo ""

# Verificar Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 não instalado"
    exit 1
fi

echo "✅ Python3 encontrado"

# Criar virtual environment se não existir
if [ ! -d "venv" ]; then
    echo "📦 Criando virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "❌ Erro ao criar virtual environment"
        exit 1
    fi
    echo "✅ Virtual environment criado"
fi

# Ativar virtual environment
echo "📦 Ativando virtual environment..."
source venv/bin/activate

# Instalar dependências
echo "📦 Instalando dependências..."
pip install -q -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Erro ao instalar dependências"
    exit 1
fi

echo "✅ Dependências instaladas"

# Iniciar servidor
echo ""
echo "📡 Iniciando Flask em http://localhost:5000..."
echo ""
python3 run.py
