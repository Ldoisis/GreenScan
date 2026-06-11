# GREENSCAN — VERSÃO FLASK COMPLETA ✅

**Seu projeto foi convertido para Python/Flask puro. Um servidor único. Tudo funcional.**

---

## 🚀 COMECE AGORA

### 1️⃣ Linux/Mac
```bash
cd /home/infor26/Documentos/PH3Ano/GreenScan/GreenScan-main
bash start.sh
```

### 2️⃣ Windows
```bash
cd /home/infor26/Documentos/PH3Ano/GreenScan/GreenScan-main
start.bat
```

### 3️⃣ Abra o Browser
```
http://localhost:5000
```

**Pronto! Seu projeto está rodando! 🎉**

---

## 📁 ARQUIVOS PRINCIPAIS

```
app.py                ← Servidor Flask (Frontend + API em um)
requirements.txt      ← Dependências Python
run.py               ← Script de inicialização
start.sh             ← Iniciar (Linux/Mac)
start.bat            ← Iniciar (Windows)
templates/           ← Páginas HTML
static/              ← CSS e JavaScript
.env.local           ← Configuração (já está pronta)
```

---

## ✨ O QUE FOI FEITO

✅ **Frontend** movido para Flask (HTML + CSS + JS)  
✅ **Backend API** em Flask (/api/reports, /api/analyze)  
✅ **Integração Supabase** para banco de dados  
✅ **OpenRouter IA** para análise de imagens  
✅ **Mapa interativo** com Leaflet  
✅ **Um servidor único** rodando tudo  
✅ **Sem Node.js necessário** — Python puro!

---

## 🎯 FLUXO

1. Acessa http://localhost:5000
2. Vê o mapa com denúncias
3. Clica "+ Reportar"
4. Seleciona imagem
5. Marca localização
6. Envia
7. IA analisa
8. Denúncia aparece no mapa

---

## 🔧 SE NÃO FUNCIONAR

### "ModuleNotFoundError: No module named 'flask'"
```bash
pip install -r requirements.txt
```

### "Port 5000 already in use" (porta ocupada)
```bash
# Encontrar processo
lsof -i :5000

# Matar
kill -9 <numero>
```

### "Erro ao conectar OpenRouter"
- Verificar `.env.local` tem a chave `OPENROUTER_API_KEY`

---

## 📖 DOCUMENTAÇÃO COMPLETA

- [FLASK_README.md](./FLASK_README.md) — Guia detalhado
- [FLASK_COMPLETE.md](./FLASK_COMPLETE.md) — Explicação técnica

---

## ✅ VERIFICAÇÃO FINAL

Tudo foi criado com sucesso:
- ✅ app.py (Servidor Flask)
- ✅ templates/ (HTML)
- ✅ static/ (CSS + JS)
- ✅ requirements.txt (Dependências)
- ✅ Scripts de inicialização
- ✅ .env.local (Configurado)

---

## 🎉 RESUMO

**Antes:** 2 servidores (Next.js + FastAPI), complicado  
**Depois:** 1 servidor (Flask), simples e funcional  

**Para iniciar:**
```bash
bash start.sh
# e acessar http://localhost:5000
```

**Tudo pronto! O projeto está 100% funcional!** 🚀
