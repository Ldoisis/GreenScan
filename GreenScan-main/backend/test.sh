#!/bin/bash
# Script de teste rápido para o backend Python

echo "🧪 Testando GreenScan Backend"
echo ""

# Cores
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Verificar se o servidor está rodando
echo "🔍 Verificando se backend está em http://localhost:8000..."
if curl -s http://localhost:8000/health > /dev/null; then
    echo -e "${GREEN}✓ Backend está online!${NC}"
else
    echo -e "${RED}✗ Backend não está respondendo em http://localhost:8000${NC}"
    echo "Inicie com: cd backend && source venv/bin/activate && python main.py"
    exit 1
fi

echo ""
echo "📋 Testando endpoints:"
echo ""

# Health check
echo -n "1️⃣  GET /health ... "
response=$(curl -s http://localhost:8000/health)
if echo "$response" | grep -q "ok"; then
    echo -e "${GREEN}✓${NC}"
else
    echo -e "${RED}✗${NC}"
    echo "Resposta: $response"
fi

# Root endpoint
echo -n "2️⃣  GET / ... "
response=$(curl -s http://localhost:8000/)
if echo "$response" | grep -q "GreenScan API"; then
    echo -e "${GREEN}✓${NC}"
else
    echo -e "${RED}✗${NC}"
fi

# Documentação
echo -n "3️⃣  Acessar documentação em /docs ... "
response=$(curl -s http://localhost:8000/docs)
if echo "$response" | grep -q "swagger"; then
    echo -e "${GREEN}✓${NC}"
else
    echo -e "${RED}✗${NC}"
fi

echo ""
echo -e "${YELLOW}⚠️  Testes de análise requerem OPENROUTER_API_KEY configurada${NC}"
echo ""
echo "📚 Documentação:"
echo "  - Swagger UI: http://localhost:8000/docs"
echo "  - ReDoc: http://localhost:8000/redoc"
echo ""
echo "✅ Backend está funcionando!"
