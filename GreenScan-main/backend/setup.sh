#!/bin/bash
# Script para setup inicial do backend Python

set -e

echo "🚀 Instalando GreenScan Backend (Python)..."

# Verificar se Python 3.9+ está instalado
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Python $python_version detectado"

# Criar ambiente virtual
if [ ! -d "venv" ]; then
    echo "📦 Criando ambiente virtual..."
    python3 -m venv venv
fi

# Ativar ambiente virtual
echo "🔄 Ativando ambiente virtual..."
source venv/bin/activate

# Instalar dependências
echo "📥 Instalando dependências..."
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt

# Copiar .env.example para .env se não existir
if [ ! -f ".env" ]; then
    echo "📝 Criando arquivo .env..."
    cp .env.example .env
    echo "⚠️  IMPORTANTE: Edite o arquivo .env com suas credenciais!"
fi

echo ""
echo "✅ Setup completo!"
echo ""
echo "Próximos passos:"
echo "1. Edite backend/.env com suas credenciais"
echo "2. Rode: source venv/bin/activate"
echo "3. Rode: python main.py"
echo "4. Acesse: http://localhost:8000/docs"
