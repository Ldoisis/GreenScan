# Estrutura do Projeto GreenScan com Backend Python

```
GreenScan-main/
│
├── 📁 backend/                    # ← NOVO: Backend Python/FastAPI
│   ├── main.py                    # Aplicação principal
│   ├── requirements.txt           # Dependências Python
│   ├── Dockerfile                 # Para containerização
│   ├── docker-compose.yml         # Orquestração de containers
│   ├── .env.example               # Template de variáveis
│   ├── .gitignore                 # Git ignore específico
│   ├── README.md                  # Documentação backend
│   ├── setup.sh                   # Setup Linux/Mac
│   ├── setup.bat                  # Setup Windows
│   ├── test.sh                    # Testes básicos
│   │
│   ├── 📁 models/                 # Modelos Pydantic (tipos)
│   │   ├── __init__.py
│   │   └── schemas.py             # AnalysisResult, WasteReport, etc.
│   │
│   ├── 📁 services/               # Serviços reutilizáveis
│   │   ├── __init__.py
│   │   ├── supabase_client.py     # Cliente Supabase
│   │   ├── openrouter_service.py  # Análise de imagens
│   │   └── image_processor.py     # Validação de imagens
│   │
│   └── 📁 routes/                 # Rotas FastAPI
│       ├── __init__.py
│       ├── analyze.py             # POST /api/analyze
│       └── reports.py             # GET/POST /api/reports
│
├── 📁 app/                        # Frontend Next.js (existente)
│   ├── globals.css
│   ├── layout.tsx
│   ├── page.tsx
│   ├── 📁 api/                    # ← REMOVIDAS (migradas para backend/)
│   │   ├── analyze/route.ts       # Obsoleto - usar backend
│   │   └── reports/route.ts       # Obsoleto - usar backend
│   ├── 📁 dashboard/
│   ├── 📁 report/
│   └── ...
│
├── 📁 components/                 # Componentes React
│   ├── ReportForm.tsx
│   ├── Map.tsx
│   └── ...
│
├── 📁 lib/                        # Utilitários frontend
│   ├── types.ts
│   ├── supabase.ts
│   ├── openrouter.ts              # ← Pode ser removido (backend)
│   └── api.ts                     # ← NOVO: Cliente HTTP para backend
│
├── 📁 node_modules/               # Dependências Node.js
├── 📁 public/                     # Arquivos estáticos
│
├── 📄 package.json                # Dependências Next.js
├── 📄 tsconfig.json
├── 📄 tailwind.config.ts
├── 📄 next.config.mjs
├── 📄 postcss.config.mjs
│
├── 📄 MIGRATION_GUIDE.md          # ← NOVO: Guia de migração
├── 📄 INTEGRATION_EXAMPLE.md      # ← NOVO: Exemplos de código
├── 📄 COMMANDS.md                 # ← NOVO: Comandos úteis
├── 📄 README.md                   # README principal
└── .env.local                     # Variáveis do frontend

```

## Arquitetura

```
┌─────────────────────┐
│   Frontend Next.js  │
│   (localhost:3000)  │
└──────────┬──────────┘
           │
           │ HTTP Requests
           │
    ┌──────▼──────────────────┐
    │   Backend Python        │
    │   FastAPI               │
    │   (localhost:8000)      │
    └──────┬──────────┬───────┘
           │          │
      ┌────▼──┐  ┌───▼───────┐
      │Supabase  │ OpenRouter │
      │(Database)│  (AI Vision)
      └─────────┘  └───────────┘
```

## Fluxo de Denúncia

```
1. Usuário seleciona imagem no frontend
   ↓
2. Frontend envia para: POST /api/analyze (backend)
   ↓
3. Backend chama: OpenRouter API (visão computacional)
   ↓
4. Resultado retorna ao frontend
   ↓
5. Se confirmado, usuário submete:
   POST /api/reports (backend)
   ↓
6. Backend valida + faz upload para Supabase Storage
   ↓
7. Backend insere registro em Supabase DB
   ↓
8. Denúncia aparece no mapa público
```

## Principais Mudanças

### ❌ Removidos (Next.js)
- `app/api/analyze/route.ts`
- `app/api/reports/route.ts`
- `lib/openrouter.ts` (lógica de análise)

### ✅ Adicionados (Python)
- `backend/` (pasta inteira)
- `MIGRATION_GUIDE.md`
- `INTEGRATION_EXAMPLE.md`
- `COMMANDS.md`

### 📝 Modificação no Frontend
- Atualizar imports para usar `lib/api.ts` (novo)
- Atualizar chamadas de fetch para `process.env.NEXT_PUBLIC_API_URL`
- Adicionar `NEXT_PUBLIC_API_URL=http://localhost:8000` em `.env.local`

## Banco de Dados (Supabase - Não muda)

A estrutura do BD permanece igual:

```sql
CREATE TABLE reports (
  id UUID PRIMARY KEY,
  created_at TIMESTAMP,
  user_id UUID,
  image_url TEXT,
  latitude FLOAT,
  longitude FLOAT,
  address TEXT,
  has_waste BOOLEAN,
  confidence FLOAT,
  waste_types TEXT[],
  severity TEXT,
  description TEXT,
  status TEXT
);

CREATE STORAGE BUCKET report-images;
```

## Checklist de Migração

- [x] Criar estrutura backend Python
- [x] Implementar modelos Pydantic
- [x] Implementar serviços (Supabase, OpenRouter)
- [x] Implementar rotas FastAPI
- [x] CORS configurado
- [x] Documentação Swagger/ReDoc
- [ ] Atualizar frontend para usar novo backend
- [ ] Testar integração end-to-end
- [ ] Deploy backend (ex: Railway, Render, Vercel)
- [ ] Atualizar variáveis de ambiente em produção

## Variáveis de Ambiente

### Backend (`backend/.env`)
```
NEXT_PUBLIC_SUPABASE_URL=...
NEXT_PUBLIC_SUPABASE_ANON_KEY=...
SUPABASE_SERVICE_ROLE_KEY=...
OPENROUTER_API_KEY=...
APP_ENV=development
BACKEND_PORT=8000
```

### Frontend (`.env.local`)
```
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_SUPABASE_URL=...
NEXT_PUBLIC_SUPABASE_ANON_KEY=...
```

## Próximas Etapas

1. ✅ Executar `cd backend && bash setup.sh`
2. ✅ Executar `python main.py` no backend
3. ✅ Atualizar frontend conforme `MIGRATION_GUIDE.md`
4. ✅ Testar endpoints em http://localhost:8000/docs
5. ✅ Deploy do backend em plataforma (Railway, Render, etc)
6. ✅ Atualizar `NEXT_PUBLIC_API_URL` apontando para backend em produção
