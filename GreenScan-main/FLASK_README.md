# 🚀 GreenScan — Servidor Flask Completo

**Projeto 100% Python com Flask** — Frontend + Backend em um servidor único!

---

## ⚡ Como Rodar

### Linux/Mac
```bash
bash start.sh
```

### Windows
```bash
start.bat
```

### Manual (qualquer sistema)
```bash
pip install -r requirements.txt
python3 run.py
```

---

## 🎯 Pronto!

Acesse: **http://localhost:5000**

- ✅ Frontend (Mapa + Formulário)
- ✅ Backend (API)
- ✅ Tudo integrado em Python puro
- ✅ Um servidor único, sem complicações

---

## 📁 Estrutura

```
GreenScan/
├── app.py                 ← Servidor Flask
├── requirements.txt       ← Dependências
├── run.py                ← Script de inicialização
├── start.sh              ← Script Linux/Mac
├── start.bat             ← Script Windows
├── .env.local            ← Configuração
├── templates/
│   ├── index.html        ← Home (Mapa)
│   ├── dashboard.html    ← Dashboard
│   └── report.html       ← Página de denúncia
└── static/
    ├── css/style.css     ← Estilos
    └── js/app.js         ← Lógica Frontend
```

---

## 🔧 Configuração

Editar `.env.local` com suas credenciais:
- `NEXT_PUBLIC_SUPABASE_URL`
- `NEXT_PUBLIC_SUPABASE_ANON_KEY`
- `SUPABASE_SERVICE_ROLE_KEY`
- `OPENROUTER_API_KEY`

---

## 📝 Features

✅ Mapa interativo com Leaflet  
✅ Upload de imagens com drag & drop  
✅ Análise de IA com OpenRouter  
✅ Geolocalização automática  
✅ Reverse geocoding com OpenStreetMap  
✅ Integração com Supabase  
✅ Dashboard de denúncias  
✅ UI/UX profissional com Tailwind  

---

## 🔗 Endpoints

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/` | Home (mapa) |
| GET | `/dashboard` | Dashboard |
| GET | `/report` | Página de denúncia |
| GET | `/api/health` | Health check |
| POST | `/api/analyze` | Analisar imagem |
| GET | `/api/reports` | Listar denúncias |
| POST | `/api/reports` | Criar denúncia |

---

## 🐛 Troubleshooting

### "ModuleNotFoundError: No module named 'flask'"
```bash
pip install -r requirements.txt
```

### "Port 5000 already in use"
```bash
# Linux/Mac
lsof -i :5000
kill -9 <PID>

# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

### "Erro ao conectar com OpenRouter"
- Verificar se `OPENROUTER_API_KEY` está configurada em `.env.local`
- Verificar chave em https://openrouter.ai/keys

---

## 📊 Fluxo de Uso

1. Acesse http://localhost:5000
2. Clique em "+ Reportar"
3. Selecione uma imagem
4. Marque a localização (GPS ou mapa)
5. Envie
6. IA analisa a imagem
7. Se confirmado, aparece no mapa

---

## 🎉 Pronto!

Seu projeto GreenScan em Python puro está rodando!

```bash
# Execute
bash start.sh

# Acesse
http://localhost:5000
```

---

**Data:** 2 de junho de 2026  
**Status:** ✅ 100% Funcional
