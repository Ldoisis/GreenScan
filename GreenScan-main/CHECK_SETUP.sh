#!/bin/bash
# ============================================================
# GreenScan — Script de Verificação de Setup
# ============================================================

set -e

echo "🔍 Verificando setup do GreenScan..."
echo ""

# Cores para output
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Contador de problemas
PROBLEMS=0

# 1. Verificar Node.js
echo -n "✓ Node.js: "
if command -v node &> /dev/null; then
    NODE_VERSION=$(node -v)
    echo -e "${GREEN}$NODE_VERSION${NC}"
else
    echo -e "${RED}Não instalado${NC}"
    PROBLEMS=$((PROBLEMS+1))
fi

# 2. Verificar Python
echo -n "✓ Python: "
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    echo -e "${GREEN}$PYTHON_VERSION${NC}"
else
    echo -e "${RED}Não instalado${NC}"
    PROBLEMS=$((PROBLEMS+1))
fi

# 3. Verificar npm
echo -n "✓ npm: "
if command -v npm &> /dev/null; then
    NPM_VERSION=$(npm -v)
    echo -e "${GREEN}$NPM_VERSION${NC}"
else
    echo -e "${RED}Não instalado${NC}"
    PROBLEMS=$((PROBLEMS+1))
fi

echo ""
echo "📁 Verificando arquivos de configuração..."

# 4. Verificar .env.local (Frontend)
echo -n "✓ Frontend .env.local: "
if [ -f ".env.local" ]; then
    echo -e "${GREEN}Existe${NC}"
    if grep -q "NEXT_PUBLIC_API_URL" .env.local; then
        echo -e "  ${GREEN}✓ NEXT_PUBLIC_API_URL configurado${NC}"
    else
        echo -e "  ${YELLOW}⚠ NEXT_PUBLIC_API_URL não configurado${NC}"
        PROBLEMS=$((PROBLEMS+1))
    fi
else
    echo -e "${YELLOW}Não encontrado${NC}"
    PROBLEMS=$((PROBLEMS+1))
fi

# 5. Verificar backend .env
echo -n "✓ Backend .env.local: "
if [ -f "backend/.env.local" ]; then
    echo -e "${GREEN}Existe${NC}"
    if grep -q "OPENROUTER_API_KEY" backend/.env.local; then
        echo -e "  ${GREEN}✓ OPENROUTER_API_KEY configurado${NC}"
    else
        echo -e "  ${YELLOW}⚠ OPENROUTER_API_KEY não configurado${NC}"
        PROBLEMS=$((PROBLEMS+1))
    fi
else
    echo -e "${YELLOW}Não encontrado - usar backend/.env.example como template${NC}"
    PROBLEMS=$((PROBLEMS+1))
fi

echo ""
echo "📦 Verificando dependências..."

# 6. Verificar package.json
echo -n "✓ Frontend package.json: "
if [ -f "package.json" ]; then
    echo -e "${GREEN}Existe${NC}"
else
    echo -e "${RED}Não encontrado${NC}"
    PROBLEMS=$((PROBLEMS+1))
fi

# 7. Verificar node_modules
echo -n "✓ Frontend node_modules: "
if [ -d "node_modules" ]; then
    echo -e "${GREEN}Instalado${NC}"
else
    echo -e "${YELLOW}Não instalado - execute: npm install${NC}"
    PROBLEMS=$((PROBLEMS+1))
fi

# 8. Verificar requirements.txt
echo -n "✓ Backend requirements.txt: "
if [ -f "backend/requirements.txt" ]; then
    echo -e "${GREEN}Existe${NC}"
else
    echo -e "${RED}Não encontrado${NC}"
    PROBLEMS=$((PROBLEMS+1))
fi

# 9. Verificar venv
echo -n "✓ Backend venv: "
if [ -d "backend/venv" ]; then
    echo -e "${GREEN}Existe${NC}"
else
    echo -e "${YELLOW}Não criado - execute: cd backend && python -m venv venv${NC}"
    PROBLEMS=$((PROBLEMS+1))
fi

echo ""
echo "🔗 Verificando arquivos de integração..."

# 10. Verificar lib/api.ts
echo -n "✓ lib/api.ts: "
if [ -f "lib/api.ts" ]; then
    echo -e "${GREEN}Existe${NC}"
else
    echo -e "${RED}Não encontrado${NC}"
    PROBLEMS=$((PROBLEMS+1))
fi

# 11. Verificar se page.tsx usa lib/api
echo -n "✓ app/page.tsx (usa lib/api): "
if grep -q "getReports" app/page.tsx 2>/dev/null; then
    echo -e "${GREEN}Sim${NC}"
else
    echo -e "${YELLOW}Não - versão antiga pode estar em uso${NC}"
    PROBLEMS=$((PROBLEMS+1))
fi

# 12. Verificar se ReportForm.tsx usa lib/api
echo -n "✓ components/ReportForm.tsx (usa lib/api): "
if grep -q "createReport" components/ReportForm.tsx 2>/dev/null; then
    echo -e "${GREEN}Sim${NC}"
else
    echo -e "${YELLOW}Não - versão antiga pode estar em uso${NC}"
    PROBLEMS=$((PROBLEMS+1))
fi

echo ""
echo "════════════════════════════════════════════"

if [ $PROBLEMS -eq 0 ]; then
    echo -e "${GREEN}✅ Setup parece estar completo!${NC}"
    echo ""
    echo "Próximas etapas:"
    echo "1. cd backend && source venv/bin/activate && python main.py"
    echo "2. npm run dev"
else
    echo -e "${RED}❌ Encontrados $PROBLEMS problema(s)${NC}"
    echo ""
    echo "Veja SETUP_INSTRUCTIONS.md para resolver os problemas"
fi
