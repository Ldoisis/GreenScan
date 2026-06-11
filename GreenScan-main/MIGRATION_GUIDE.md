# ============================================================
# Guia: Como usar o Backend Python no Frontend Next.js
# ============================================================

## 1. Variável de Ambiente

Adicione ao seu `.env.local` do Next.js (raiz do projeto):

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## 2. Atualizar Chamadas de API

### Exemplo 1: Análise de Imagem

**ANTES (Next.js):**
```typescript
const response = await fetch('/api/analyze', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    image_base64: imageBase64,
    mime_type: mimeType
  })
});
```

**DEPOIS (Backend Python):**
```typescript
const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:3000';

const response = await fetch(`${apiUrl}/api/analyze`, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    image_base64: imageBase64,
    mime_type: mimeType
  })
});
```

### Exemplo 2: Criar Denúncia

**ANTES (Next.js):**
```typescript
const response = await fetch('/api/reports', {
  method: 'POST',
  body: JSON.stringify({
    image_file: imageBase64,
    mime_type: mimeType,
    latitude: lat,
    longitude: lng,
    address: address
  })
});
```

**DEPOIS (Backend Python):**
```typescript
const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:3000';

const response = await fetch(`${apiUrl}/api/reports`, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    image_file: imageBase64,
    mime_type: mimeType,
    latitude: lat,
    longitude: lng,
    address: address
  })
});
```

### Exemplo 3: Buscar Denúncias

**ANTES (Next.js):**
```typescript
const response = await fetch('/api/reports');
const reports = await response.json();
```

**DEPOIS (Backend Python):**
```typescript
const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:3000';

const response = await fetch(`${apiUrl}/api/reports`);
const reports = await response.json();
```

## 3. Serviço de API Reutilizável

Crie um arquivo `lib/api.ts` no Next.js:

```typescript
const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:3000';

export const apiClient = {
  async analyzeImage(imageBase64: string, mimeType: string) {
    const response = await fetch(`${API_URL}/api/analyze`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ image_base64: imageBase64, mime_type: mimeType })
    });

    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.detail || 'Erro na análise');
    }

    return response.json();
  },

  async createReport(payload: CreateReportPayload) {
    const response = await fetch(`${API_URL}/api/reports`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    });

    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.detail || 'Erro ao criar denúncia');
    }

    return response.json();
  },

  async getReports() {
    const response = await fetch(`${API_URL}/api/reports`);

    if (!response.ok) {
      throw new Error('Erro ao buscar denúncias');
    }

    return response.json();
  }
};
```

Depois use assim:

```typescript
import { apiClient } from '@/lib/api';

// Análise
const analysis = await apiClient.analyzeImage(base64, 'image/jpeg');

// Criar denúncia
const report = await apiClient.createReport(payload);

// Listar denúncias
const reports = await apiClient.getReports();
```

## 4. Execução Local

**Terminal 1 — Backend Python:**
```bash
cd backend
source venv/bin/activate  # Windows: venv\Scripts\activate
python main.py
# Backend em http://localhost:8000
```

**Terminal 2 — Frontend Next.js:**
```bash
npm run dev
# Frontend em http://localhost:3000
```

## 5. Tratamento de Erros

Os erros retornam no formato:

```json
{
  "detail": "Mensagem de erro descritiva"
}
```

**Exemplo com try/catch:**

```typescript
try {
  const report = await apiClient.createReport(payload);
} catch (error) {
  console.error('Erro:', error.message);
  // Mostrar mensagem ao usuário
}
```

## 6. Documentação da API

Acesse a documentação interativa em:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 7. Variáveis de Ambiente Completas

**`.env.local` (Next.js - raiz do projeto):**
```env
# API Backend
NEXT_PUBLIC_API_URL=http://localhost:8000

# Supabase (pode manter como está)
NEXT_PUBLIC_SUPABASE_URL=...
NEXT_PUBLIC_SUPABASE_ANON_KEY=...
```

**`backend/.env` (Backend Python):**
```env
NEXT_PUBLIC_SUPABASE_URL=...
NEXT_PUBLIC_SUPABASE_ANON_KEY=...
SUPABASE_SERVICE_ROLE_KEY=...
OPENROUTER_API_KEY=...
```

## 8. CORS - Se tiver problemas

O backend já está configurado com CORS para:
- http://localhost:3000
- http://localhost:8000

Se precisar adicionar mais origins, edite `backend/main.py`:

```python
allowed_origins = [
    "http://localhost:3000",
    "http://localhost:8000",
    "https://seu-dominio.com",  # Adicione aqui
]
```

## Resumo Rápido

| O que | Antes (Next.js) | Depois (Python) |
|--------|---|---|
| Análise | `/api/analyze` | `http://localhost:8000/api/analyze` |
| Denúncias GET | `/api/reports` | `http://localhost:8000/api/reports` |
| Denúncias POST | `/api/reports` | `http://localhost:8000/api/reports` |
| Docs | N/A | `http://localhost:8000/docs` |

💡 **Dica**: Use a variável `NEXT_PUBLIC_API_URL` para facilitar deploy. Em produção, pode apontar para o backend Python hosteado.
