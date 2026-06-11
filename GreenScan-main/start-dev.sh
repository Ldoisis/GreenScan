#!/bin/bash

# ============================================================
# GreenScan — Script para Iniciar Backend + Frontend Juntos
# ============================================================

set -e

# Cores
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${BLUE}╔════════════════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║   🚀 GreenScan — Iniciando Backend + Frontend         ║${NC}"
echo -e "${BLUE}╚════════════════════════════════════════════════════════╝${NC}"
echo ""

# Função para cleanup ao Ctrl+C
cleanup() {
    echo ""
    echo -e "${YELLOW}⏹️  Encerrando serviços...${NC}"
    
    # Mata o backend
    if [ ! -z "$BACKEND_PID" ]; then
        kill $BACKEND_PID 2>/dev/null || true
    fi
    
    # npm dev fecha automaticamente com Ctrl+C
    echo -e "${GREEN}✅ Serviços encerrados${NC}"
    exit 0
}

trap cleanup SIGINT SIGTERM

# 1. Verificar se venv existe
if [ ! -d "backend/venv" ]; then
    echo -e "${YELLOW}⚠️  venv não encontrado. Criando...${NC}"
    cd backend
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt > /dev/null 2>&1
    cd ..
    echo -e "${GREEN}✅ venv criado${NC}"
fi

# 2. Iniciar Backend em background
echo -e "${YELLOW}📡 Iniciando Backend (http://localhost:8000)...${NC}"
cd backend
source venv/bin/activate
python main.py > /tmp/greenscan-backend.log 2>&1 &
BACKEND_PID=$!
cd ..

sleep 2

# Verificar se backend iniciou corretamente
if ! kill -0 $BACKEND_PID 2>/dev/null; then
    echo -e "${RED}❌ Erro ao iniciar Backend${NC}"
    echo "Log:"
    cat /tmp/greenscan-backend.log
    exit 1
fi

echo -e "${GREEN}✅ Backend iniciado (PID: $BACKEND_PID)${NC}"
echo -e "   Docs: ${BLUE}http://localhost:8000/docs${NC}"
echo ""

# 3. Iniciar Frontend
echo -e "${YELLOW}🎨 Iniciando Frontend (http://localhost:3000)...${NC}"
echo -e "${GREEN}✅ Frontend iniciado${NC}"
echo -e "   App: ${BLUE}http://localhost:3000${NC}"
echo ""

echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}🎉 Ambos os serviços estão rodando!${NC}"
echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""
echo "Pressione Ctrl+C para parar todos os serviços"
echo ""

# 4. Iniciar Frontend (bloqueia o terminal)
npm run dev
