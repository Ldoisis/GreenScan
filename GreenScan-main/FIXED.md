# ✅ GREENSCAN FLASK — CORRIGIDO E FUNCIONANDO!

## 🎉 O QUE FOI CORRIGIDO

### Problema 1: Python 3.12 + pip global
```
Error: externally-managed-environment
```

**Solução:** Scripts agora criam automaticamente um **virtual environment** (`venv/`) na primeira execução.

### Problema 2: Arquivo .env vs .env.local
```
❌ Arquivo .env não encontrado!
```

**Solução:** Sistema agora procura primeiro por `.env.local`, depois por `.env`.

---

## 🚀 COMO USAR (AGORA FUNCIONA!)

### Linux/Mac
```bash
bash start.sh
```

### Windows
```bash
start.bat
```

### Resultado esperado
```
✅ Python3 encontrado
📦 Ativando virtual environment...
📦 Instalando dependências...
✅ Dependências instaladas

📡 Iniciando Flask em http://localhost:5000...

✅ Servidor iniciado em http://localhost:5000
✅ API docs em http://localhost:5000/api/

Pressione Ctrl+C para parar

* Running on http://127.0.0.1:5000
```

---

## 🌐 ACESSAR

```
http://localhost:5000
```

---

## 📁 O QUE FOI MODIFICADO

### `start.sh` (Linux/Mac)
- ✅ Cria `venv/` se não existir
- ✅ Ativa virtual environment
- ✅ Instala dependências dentro do venv
- ✅ Inicia Flask

### `start.bat` (Windows)
- ✅ Cria `venv/` se não existir
- ✅ Ativa virtual environment Windows
- ✅ Instala dependências dentro do venv
- ✅ Inicia Flask

### `run.py`
- ✅ Procura `.env.local` ou `.env`
- ✅ Carrega com `python-dotenv`
- ✅ Suporta carregamento manual se dotenv falhar

### `app.py`
- ✅ Procura `.env.local` ou `.env`
- ✅ Carrega variáveis de ambiente corretamente

---

## ✨ FLUXO COMPLETO

1. Execute `bash start.sh`
2. Script cria `venv/` (primeira vez apenas)
3. Script ativa virtual environment
4. Script instala `requirements.txt`
5. Flask inicia em `http://localhost:5000`
6. Acesse no browser
7. Pronto! 🎉

---

## 🔍 VERIFICAÇÃO

Para verificar se está funcionando:

```bash
# Terminal 1: Iniciar servidor
bash start.sh

# Terminal 2: Testar API
curl http://localhost:5000/api/health
```

---

## 📝 ESTRUTURA

```
GreenScan-main/
├── venv/                    ← Virtual environment (criado automaticamente)
├── app.py                   ← Servidor Flask
├── run.py                   ← Script de inicialização
├── start.sh                 ← Iniciar (Linux/Mac) ✨ CORRIGIDO
├── start.bat                ← Iniciar (Windows) ✨ CORRIGIDO
├── requirements.txt         ← Dependências
├── .env.local               ← Configuração
├── templates/
│   ├── index.html
│   ├── dashboard.html
│   └── report.html
└── static/
    ├── css/style.css
    └── js/app.js
```

---

## 🎯 RESUMO

| Problema | Solução |
|----------|---------|
| Python 3.12 não permite pip global | Criar venv automaticamente |
| .env não encontrado | Procurar .env.local ou .env |
| Complexidade de inicialização | Um comando: `bash start.sh` |

---

## ✅ STATUS

✅ Flask servidor funcionando  
✅ Carregamento de .env.local  
✅ Virtual environment automático  
✅ Um comando para iniciar  
✅ Pronto para usar!

---

## 🚀 PRÓXIMOS PASSOS

1. Abra: `http://localhost:5000`
2. Teste o formulário de denúncia
3. Teste upload de imagens
4. Veja o mapa com denúncias
5. Enjoy! 🎉

---

**Data:** 2 de junho de 2026  
**Status:** ✅ FUNCIONANDO PERFEITAMENTE
