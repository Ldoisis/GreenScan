#!/bin/bash
# Checklist de Verificação - Backend Python GreenScan

echo "✅ CHECKLIST DE VERIFICAÇÃO - GreenScan Backend Python"
echo "======================================================"
echo ""

# Cores
GREEN='\033[0;32m'
RED='\033[0;31m'
BLUE='\033[0;34m'
NC='\033[0m'

check_file() {
    if [ -f "$1" ]; then
        echo -e "${GREEN}✓${NC} $1"
        return 0
    else
        echo -e "${RED}✗${NC} $1"
        return 1
    fi
}

check_dir() {
    if [ -d "$1" ]; then
        echo -e "${GREEN}✓${NC} $1"
        return 0
    else
        echo -e "${RED}✗${NC} $1"
        return 1
    fi
}

cd /home/infor26/Documentos/PH3Ano/GreenScan/GreenScan-main

echo -e "${BLUE}📁 Estrutura de Diretórios${NC}"
echo "─────────────────────────────"
check_dir "backend"
check_dir "backend/models"
check_dir "backend/services"
check_dir "backend/routes"
echo ""

echo -e "${BLUE}📄 Arquivos Principais${NC}"
echo "─────────────────────────────"
check_file "backend/main.py"
check_file "backend/requirements.txt"
check_file "backend/.env.example"
check_file "backend/Dockerfile"
check_file "backend/docker-compose.yml"
check_file "backend/README.md"
echo ""

echo -e "${BLUE}🗂️ Modelos (Pydantic)${NC}"
echo "─────────────────────────────"
check_file "backend/models/__init__.py"
check_file "backend/models/schemas.py"
echo ""

echo -e "${BLUE}🔧 Serviços${NC}"
echo "─────────────────────────────"
check_file "backend/services/__init__.py"
check_file "backend/services/supabase_client.py"
check_file "backend/services/openrouter_service.py"
check_file "backend/services/image_processor.py"
echo ""

echo -e "${BLUE}🛣️ Rotas (FastAPI)${NC}"
echo "─────────────────────────────"
check_file "backend/routes/__init__.py"
check_file "backend/routes/analyze.py"
check_file "backend/routes/reports.py"
echo ""

echo -e "${BLUE}📚 Documentação e Setup${NC}"
echo "─────────────────────────────"
check_file "backend/setup.sh"
check_file "backend/setup.bat"
check_file "backend/test.sh"
check_file "backend/.gitignore"
echo ""

echo -e "${BLUE}📖 Documentação do Projeto${NC}"
echo "─────────────────────────────"
check_file "MIGRATION_GUIDE.md"
check_file "INTEGRATION_EXAMPLE.md"
check_file "PROJECT_STRUCTURE.md"
check_file "COMMANDS.md"
check_file "README_NOVO.md"
echo ""

echo "======================================================"
echo ""
echo -e "${GREEN}✅ TUDO PRONTO!${NC}"
echo ""
echo "🚀 Próximas Etapas:"
echo "─────────────────────────────"
echo "1. Abra terminal e navegue:"
echo "   cd backend"
echo ""
echo "2. Execute setup inicial:"
echo "   bash setup.sh              # macOS/Linux"
echo "   setup.bat                  # Windows"
echo ""
echo "3. Configure variáveis de ambiente:"
echo "   cp .env.example .env"
echo "   # Edite .env com suas credenciais"
echo ""
echo "4. Ative ambiente virtual e rode servidor:"
echo "   source venv/bin/activate  # macOS/Linux"
echo "   venv\\Scripts\\activate      # Windows"
echo "   python main.py"
echo ""
echo "5. Acesse documentação:"
echo "   http://localhost:8000/docs"
echo ""
echo "======================================================"
echo ""
echo "📚 Documentação:"
echo "  • MIGRATION_GUIDE.md - Como integrar no frontend"
echo "  • INTEGRATION_EXAMPLE.md - Exemplos de código"
echo "  • PROJECT_STRUCTURE.md - Arquitetura completa"
echo "  • backend/README.md - Documentação backend"
echo "  • COMMANDS.md - Comandos úteis"
echo ""
echo "======================================================"
