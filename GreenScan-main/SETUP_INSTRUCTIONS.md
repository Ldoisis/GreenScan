# 🔧 INSTRUÇÕES DE SETUP E CORREÇÕES

## ⚠️ PROBLEMAS CRÍTICOS ENCONTRADOS E CORRIGIDOS

### 1. **Credenciais Comprometidas** 
❌ **Problema:** O arquivo `.env` do backend contém credenciais reais e foi commitado no git.

✅ **Ação necessária:**
```bash
# Renove todas as chaves em produção:
# 1. Supabase: https://app.supabase.com/project/_/settings/api
# 2. OpenRouter: https://openrouter.ai/keys
```

### 2. **Integração Frontend-Backend**
✅ **Corrigido:**
- Criado arquivo `.env.local` com configuração de API
- Criado `lib/api.ts` para centralizar requisições
- Atualizado `app/page.tsx` e `components/ReportForm.tsx` para usar `lib/api.ts`

### 3. **Dependências**
Verificar instalação das dependências abaixo.

---

## 📦 INSTALAÇÃO DE DEPENDÊNCIAS

### Backend (Python)

```bash
cd backend

# 1. Criar ambiente virtual
python -m venv venv

# 2. Ativar ambiente
# Linux/Mac:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# 3. Instalar dependências
pip install -r requirements.txt

# 4. Copiar .env.example para .env.local
cp .env.example .env.local

# 5. Preencher variáveis em .env.local com suas chaves
```

### Frontend (Node.js)

```bash
cd .. # voltar para raiz

# 1. Instalar dependências
npm install

# 2. Verificar se .env.local foi criado
# (Ele foi criado automaticamente durante a análise)
cat .env.local

# 3. Se não existir, criar com:
# NEXT_PUBLIC_SUPABASE_URL=...
# NEXT_PUBLIC_SUPABASE_ANON_KEY=...
# NEXT_PUBLIC_API_URL=http://localhost:8000
```

---

## 🚀 COMO RODAR O PROJETO

### Terminal 1 - Backend (FastAPI)

```bash
cd backend
source venv/bin/activate  # ou: venv\Scripts\activate
python main.py
# → Acesse em http://localhost:8000
# → Docs em http://localhost:8000/docs
```

### Terminal 2 - Frontend (Next.js)

```bash
npm run dev
# → Acesse em http://localhost:3000
```

---

## ✅ VERIFICAÇÃO DE SETUP

Execute em ambos os terminais:

```bash
# Backend - Health check
curl http://localhost:8000/health

# Frontend - Verificar conexão com backend
# Abra o console do navegador (F12) e execute:
fetch('http://localhost:8000/health')
  .then(r => r.json())
  .then(console.log)
```

---

## 📝 CHECKLIST DE CONFIGURAÇÃO

- [ ] Backend `.env.local` preenchido com chaves reais
- [ ] Frontend `.env.local` criado com variáveis
- [ ] Dependências do backend instaladas: `pip install -r requirements.txt`
- [ ] Dependências do frontend instaladas: `npm install`
- [ ] Backend rodando: `http://localhost:8000`
- [ ] Frontend rodando: `http://localhost:3000`
- [ ] Health check do backend retorna `{"status": "ok"}`
- [ ] Supabase conectado (teste no console: `fetch('/api/reports')`)

---

## 🐛 POSSÍVEIS ERROS E SOLUÇÕES

### Erro: "Cannot GET /api/reports"
**Causa:** Frontend tentando chamar endpoint local que não existe
**Solução:** ✅ Já corrigido! Agora chama `http://localhost:8000/api/reports`

### Erro: "CORS error"
**Causa:** Backend não aceita requisições do frontend
**Solução:** Verificar se backend tem CORS configurado para `http://localhost:3000`

### Erro: "Chave OpenRouter inválida"
**Causa:** `OPENROUTER_API_KEY` expirada ou inválida
**Solução:** Gere uma nova chave em https://openrouter.ai/keys

### Erro: "Conexão recusada em localhost:8000"
**Causa:** Backend não está rodando
**Solução:** Execute `python main.py` no terminal do backend

---

## 📚 ARQUIVOS ATUALIZADOS

✅ Criado: `.env.local` (Frontend)
✅ Criado: `lib/api.ts` (Cliente centralizado de API)
✅ Atualizado: `app/page.tsx` (Usa `getReports()`)
✅ Atualizado: `components/ReportForm.tsx` (Usa `createReport()`)

---

## 🔐 SEGURANÇA - CHECKLIST

- [ ] `.env` e `.env.local` estão em `.gitignore`
- [ ] Nunca fazer commit de arquivos `.env`
- [ ] Credenciais Supabase são públicas (apenas ANON key)
- [ ] `SUPABASE_SERVICE_ROLE_KEY` **NUNCA** deve ser exposto no frontend
- [ ] Periodicamente renovar `OPENROUTER_API_KEY`
- [ ] Em produção, usar variáveis de ambiente do servidor

---

## 📖 PRÓXIMOS PASSOS

1. ✅ Instalar dependências do backend
2. ✅ Instalar dependências do frontend
3. ✅ Configurar variáveis de ambiente
4. ✅ Rodar backend e frontend
5. ⏭️ Testar fluxo de denúncia
6. ⏭️ Deploys em produção

---

## 📞 TROUBLESHOOTING

Se encontrar problemas:
1. Verificar logs no console
2. Executar `npm run dev` com flag `--debug`
3. Verificar status do backend em `http://localhost:8000/docs`
4. Verificar variáveis de ambiente em `.env.local`
