# GreenScan Backend — Python/FastAPI

Backend em Python que substitui as rotas Next.js originais. Usa **FastAPI** com integração **Supabase** e **OpenRouter**.

## Estrutura

```
backend/
├── main.py                 # App FastAPI principal
├── requirements.txt        # Dependências Python
├── .env.example           # Exemplo de variáveis de ambiente
├── models/
│   ├── schemas.py         # Modelos Pydantic (tipos)
│   └── __init__.py
├── services/
│   ├── supabase_client.py # Cliente Supabase
│   ├── openrouter_service.py  # Análise via OpenRouter
│   ├── image_processor.py # Validação/processamento de imagens
│   └── __init__.py
└── routes/
    ├── analyze.py         # POST /api/analyze
    ├── reports.py         # GET, POST /api/reports
    └── __init__.py
```

## Setup

### 1. Instalar dependências

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configurar variáveis de ambiente

```bash
cp .env.example .env
# Editar .env com suas credenciais:
# - NEXT_PUBLIC_SUPABASE_URL
# - NEXT_PUBLIC_SUPABASE_ANON_KEY
# - SUPABASE_SERVICE_ROLE_KEY
# - OPENROUTER_API_KEY
```

### 3. Executar servidor

```bash
python main.py
# Ou com uvicorn diretamente:
uvicorn main:app --reload --port 8000
```

Servidor estará em: `http://localhost:8000`

## Endpoints

### Health Check
- **GET** `/health` — Status do servidor

### Análise de Imagem
- **POST** `/api/analyze`
  - **Body:** `{ image_base64: string, mime_type: string }`
  - **Response:** `AnalysisResult`

### Denúncias
- **GET** `/api/reports` — Lista denúncias confirmadas (público)
- **POST** `/api/reports` — Cria nova denúncia
  - **Body:** `CreateReportPayload`
  - **Response:** `CreateReportResponse`

## Documentação Interativa

- **Swagger UI:** `http://localhost:8000/docs`
- **ReDoc:** `http://localhost:8000/redoc`

## Tipos (Pydantic Models)

### AnalysisResult
```python
{
  "has_waste": bool,
  "confidence": float,  # 0.0-1.0
  "waste_types": list[str],
  "severity": "low" | "medium" | "high" | null,
  "description": str
}
```

### WasteReport
```python
{
  "id": str,
  "created_at": datetime,
  "user_id": str | null,
  "image_url": str,
  "latitude": float,
  "longitude": float,
  "address": str | null,
  "has_waste": bool,
  "confidence": float,
  "waste_types": list[str],
  "severity": "low" | "medium" | "high" | null,
  "description": str,
  "status": "pending" | "confirmed" | "rejected"
}
```

### CreateReportPayload
```python
{
  "image_file": str,        # base64
  "mime_type": str,          # image/jpeg, image/png, image/webp
  "latitude": float,
  "longitude": float,
  "address": str | null,
  "user_id": str | null
}
```

### CreateReportResponse
```python
{
  "accepted": bool,
  "reason": str | null,
  "report": WasteReport | null
}
```

## Migração do Frontend Next.js

### Antes (Next.js):
```typescript
const response = await fetch('/api/reports', {
  method: 'POST',
  body: JSON.stringify(payload)
});
```

### Depois (Python Backend):
```typescript
const response = await fetch('http://localhost:8000/api/reports', {
  method: 'POST',
  body: JSON.stringify(payload)
});
```

**Atualize o `.env.local` do Next.js:**
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

**No frontend, use:**
```typescript
const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:3000';

await fetch(`${apiUrl}/api/reports`, {
  method: 'POST',
  body: JSON.stringify(payload)
});
```

## Validações

- ✅ MIME types aceitos: `image/jpeg`, `image/png`, `image/webp`
- ✅ Confiança mínima: `0.65` (65%)
- ✅ Campos obrigatórios no POST /reports: `image_file`, `mime_type`, `latitude`, `longitude`
- ✅ Limite de tamanho de imagem: Supabase Storage padrão (~50MB)

## Logs

Logs aparecem no terminal com formato:
```
2026-06-01 12:34:56,789 - services.openrouter_service - INFO - Iniciando análise...
```

## Docker (Opcional)

```bash
docker-compose up -d
# Backend rodará em http://localhost:8000
```

## Troubleshooting

### Erro: "OPENROUTER_API_KEY não configurada"
- Verifique `.env` e certifique-se que a chave está preenchida

### Erro: "Variáveis Supabase não encontradas"
- Verifique `NEXT_PUBLIC_SUPABASE_URL` e `SUPABASE_SERVICE_ROLE_KEY` no `.env`

### CORS error no frontend
- O backend está configurado com CORS para `localhost:3000`
- Se usar outro host, adicione em `main.py` na lista `allowed_origins`

## Performance

- Cache de 60s (ISR) nos GET /reports
- Modelo OpenRouter: `nvidia/nemotron-nano-12b-v2-vl:free` (rápido e gratuito)
- Async/await em todas as rotas
