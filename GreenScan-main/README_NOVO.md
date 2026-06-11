# GreenScan — Sistema de Detecção de Descartes Irregulares

## 🌍 Visão Geral

**GreenScan** é uma plataforma colaborativa para monitorar e denunciar descartes irregulares de resíduos sólidos usando análise de imagem com IA.

### ✨ Features

- 📸 **Análise de Imagem**: IA detecta presença de lixo automaticamente
- 🗺️ **Mapa Colaborativo**: Visualize denúncias no mapa em tempo real
- 📍 **Geolocalização**: Denúncias com latitude/longitude precisas
- 🤖 **IA Inteligente**: Modelo de visão da OpenRouter classifica tipos de resíduos
- 💾 **Storage Seguro**: Imagens armazenadas no Supabase
- 🔐 **Autenticação**: Supabase Auth (opcional)

---

## 🏗️ Arquitetura

### Stack Atual

```
Frontend                  Backend                     Infraestrutura
─────────────────────────────────────────────────────────────────
  React                     FastAPI                    Supabase
  Next.js 15       ←→        Python 3.11      ←→      PostgreSQL
  TypeScript                 Pydantic                  Storage
  Tailwind CSS              AsyncIO
  Leaflet Maps
```

### Fluxo de Dados

```
┌─────────────────────────────┐
│  Usuário no Frontend        │
│  - Seleciona imagem         │
│  - Obtém localização        │
│  - Visualiza mapa           │
└──────────┬──────────────────┘
           │
           │ POST /api/analyze
           │ (image_base64, mime_type)
           │
           ▼
┌──────────────────────────────┐
│  Backend FastAPI             │
│  - Valida imagem             │
│  - Envia para OpenRouter      │
│  - Recebe resultado análise   │
│  - Faz upload para Supabase   │
│  - Insere no BD              │
└──────────┬────────┬──────────┘
           │        │
      ┌────▼─┐  ┌──▼───────────┐
      │      │  │              │
      │      │  │              │
   Supabase  │  │  OpenRouter   │
   Storage   │  │  AI Vision    │
   Database  │  │              │
      │      │  │              │
      └──────┴──┴───────────────┘
           │
           │ Dados persistidos
           │
           ▼
┌──────────────────────────────┐
│  Frontend                     │
│  GET /api/reports             │
│  - Renderiza pins no mapa     │
│  - Mostra denúncias públicas  │
└──────────────────────────────┘
```

---

## 🚀 Quick Start

### Pré-requisitos

- **Node.js** 18+
- **Python** 3.9+
- **Git**
- **Supabase** (conta e projeto criados)
- **OpenRouter API Key** (gratuita)

### 1️⃣ Setup Inicial

```bash
# Clone o repositório
git clone <seu-repo>
cd GreenScan-main

# Setup Backend (Python)
cd backend
bash setup.sh  # macOS/Linux
# ou
setup.bat      # Windows

# Preencher .env do backend
cp .env.example .env
# Edite backend/.env com suas credenciais
```

### 2️⃣ Configurar Variáveis de Ambiente

**`backend/.env`**
```env
NEXT_PUBLIC_SUPABASE_URL=https://seu-projeto.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=sua-anon-key
SUPABASE_SERVICE_ROLE_KEY=sua-service-role-key
OPENROUTER_API_KEY=sua-api-key
NEXT_PUBLIC_APP_URL=http://localhost:3000
APP_ENV=development
BACKEND_PORT=8000
```

**`.env.local` (Frontend)**
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_SUPABASE_URL=https://seu-projeto.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=sua-anon-key
```

### 3️⃣ Executar Local

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate    # Windows
python main.py
# Backend: http://localhost:8000
```

**Terminal 2 - Frontend:**
```bash
npm install
npm run dev
# Frontend: http://localhost:3000
```

---

## 📁 Estrutura do Projeto

```
GreenScan-main/
├── backend/                    # Python FastAPI Backend
│   ├── main.py                # App principal
│   ├── requirements.txt
│   ├── models/schemas.py       # Tipos Pydantic
│   ├── services/               # Serviços
│   │   ├── openrouter_service.py
│   │   ├── supabase_client.py
│   │   └── image_processor.py
│   └── routes/                 # Endpoints FastAPI
│       ├── analyze.py
│       └── reports.py
│
├── app/                        # Next.js Frontend
│   ├── layout.tsx
│   ├── page.tsx
│   ├── dashboard/
│   └── report/
│
├── components/                 # React Components
│   ├── ReportForm.tsx
│   ├── Map.tsx
│   └── ...
│
├── lib/                        # Utilities
│   ├── types.ts
│   ├── api.ts                 # HTTP Client para backend
│   └── supabase.ts
│
├── MIGRATION_GUIDE.md          # Guia: Frontend → Backend
├── INTEGRATION_EXAMPLE.md      # Exemplos de código
├── PROJECT_STRUCTURE.md        # Estrutura detalhada
└── COMMANDS.md                 # Comandos úteis
```

---

## 🔌 API Endpoints

### Health Check
```http
GET /health
```

### Análise de Imagem
```http
POST /api/analyze
Content-Type: application/json

{
  "image_base64": "...",
  "mime_type": "image/jpeg"
}

Response: AnalysisResult
{
  "has_waste": true,
  "confidence": 0.95,
  "waste_types": ["lixo doméstico"],
  "severity": "high",
  "description": "..."
}
```

### Listar Denúncias
```http
GET /api/reports
Response: WasteReport[]
```

### Criar Denúncia
```http
POST /api/reports
Content-Type: application/json

{
  "image_file": "...",
  "mime_type": "image/jpeg",
  "latitude": -23.5505,
  "longitude": -46.6333,
  "address": "Rua X, São Paulo"
}

Response: CreateReportResponse
{
  "accepted": true,
  "report": { ... }
}
```

**Documentação Interativa:**
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

---

## 🔄 Integração Frontend

Veja [MIGRATION_GUIDE.md](./MIGRATION_GUIDE.md) para atualizar componentes React.

**Exemplo:**
```typescript
import { createReport } from '@/lib/api';

const response = await createReport({
  image_file: base64,
  mime_type: 'image/jpeg',
  latitude: -23.5505,
  longitude: -46.6333
});

if (response.accepted) {
  console.log('Denúncia criada:', response.report);
}
```

---

## 🗄️ Banco de Dados

**Supabase PostgreSQL**

```sql
CREATE TABLE reports (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  created_at TIMESTAMP DEFAULT now(),
  user_id UUID,
  image_url TEXT NOT NULL,
  latitude FLOAT NOT NULL,
  longitude FLOAT NOT NULL,
  address TEXT,
  has_waste BOOLEAN NOT NULL,
  confidence FLOAT,
  waste_types TEXT[] DEFAULT ARRAY[]::TEXT[],
  severity TEXT,
  description TEXT,
  status TEXT DEFAULT 'confirmed'
);

-- Bucket para armazenar imagens
-- Bucket: report-images (público)
```

---

## 📊 Validações

| Campo | Validação |
|-------|-----------|
| image_base64 | Obrigatório |
| mime_type | `image/jpeg`, `image/png`, `image/webp` |
| confidence | Min. 0.65 (65%) para aceitar |
| latitude/longitude | Obrigatórios |
| image_url | Gerado automaticamente |

---

## 🐳 Docker (Opcional)

```bash
cd backend
docker-compose up -d
# Backend: http://localhost:8000
```

---

## 📚 Documentação

- **[MIGRATION_GUIDE.md](./MIGRATION_GUIDE.md)** - Como integrar backend no frontend
- **[INTEGRATION_EXAMPLE.md](./INTEGRATION_EXAMPLE.md)** - Exemplos de código React
- **[PROJECT_STRUCTURE.md](./PROJECT_STRUCTURE.md)** - Arquitetura detalhada
- **[COMMANDS.md](./COMMANDS.md)** - Comandos úteis
- **[backend/README.md](./backend/README.md)** - Documentação backend

---

## 🐛 Troubleshooting

### CORS Error
```
CrossOriginError: http://localhost:3000 is not allowed
```
**Solução:** Verifique `allowed_origins` em `backend/main.py`

### Erro: OPENROUTER_API_KEY
```
ValueError: OPENROUTER_API_KEY não configurada
```
**Solução:** Preencha `OPENROUTER_API_KEY` em `backend/.env`

### Erro: Supabase
```
ValueError: NEXT_PUBLIC_SUPABASE_URL e SUPABASE_SERVICE_ROLE_KEY são obrigatórias
```
**Solução:** Verifique credenciais no `backend/.env`

### Imagem muito grande
```
413 Payload Too Large
```
**Solução:** Comprima a imagem antes de enviar (Supabase suporta até ~50MB)

---

## 🚀 Deploy

### Backend (Python)

**Railway.app** (recomendado)
1. Connect GitHub repo
2. Selecione `backend/` como root directory
3. Configure variáveis em Production
4. Deploy automático

**Render.com**
1. Deploy via GitHub
2. Configure `start` como `uvicorn main:app --host 0.0.0.0`

### Frontend (Next.js)

**Vercel** (recomendado)
1. Connect GitHub
2. Configure `NEXT_PUBLIC_API_URL` para backend em produção
3. Deploy automático

---

## 📊 Métricas

- **Tempo de análise**: ~3-5 segundos (OpenRouter)
- **Taxa de confiança mínima**: 65%
- **Tipos de lixo suportados**: Múltiplos (detectado pela IA)
- **Severidades**: low, medium, high

---

## 🤝 Contribuindo

1. Fork o repositório
2. Crie uma branch (`git checkout -b feature/sua-feature`)
3. Commit suas mudanças (`git commit -am 'Adiciona feature'`)
4. Push para a branch (`git push origin feature/sua-feature`)
5. Abra um Pull Request

---

## 📝 Licença

Este projeto está sob licença MIT. Veja [LICENSE](./LICENSE) para detalhes.

---

## 👥 Autores

- **Seu Nome** - Backend Python
- **Seu Nome** - Frontend React

---

## 💬 Suporte

Para dúvidas ou issues:
- Abra uma issue no GitHub
- Entre em contato via email

---

## 🎯 Roadmap

- [ ] Autenticação OAuth (Google, GitHub)
- [ ] Dashboard de administrador
- [ ] Notificações em tempo real
- [ ] Export de dados (CSV, PDF)
- [ ] Mobile app (React Native)
- [ ] Integração com órgãos públicos
- [ ] Gamificação (pontos, badges)

---

**Desenvolvido com ❤️ para um Brasil mais limpo**

```
 _____ ____  ______ ______ _   ________    ______  _   __
|  __ \|  _ \|  ____|  ____| \ | / ____/ \  |  ____| \ | /
| |  | | |_) | |__  | |__  |  \| | |  / _ \ | |__    \|/
| |  | |  _ <|  __| |  __| | . ` | | / ___ \|  __|    ║
| |__| | |_) | |____| |____| |\  \ |_/ / _ \_\ |____   ║
 \_____/____/|______|______|_| \_\____/\_/ \_|______| /|\
```
