# ⚡ Como Iniciar Backend + Frontend Juntos

## 🎯 3 Formas de Iniciar o Projeto

### **OPÇÃO 1: Mais Fácil (Recomendado)** ✨

```bash
npm run dev:all
```

Isso inicia ambos os serviços automaticamente!

- Backend: http://localhost:8000
- Frontend: http://localhost:3000
- Docs: http://localhost:8000/docs

Pressione `Ctrl+C` para parar tudo.

---

### **OPÇÃO 2: Script Bash (Linux/Mac)**

```bash
bash start-dev.sh
```

Faz a mesma coisa que a opção 1, mas usando bash.

---

### **OPÇÃO 3: Manualmente (2 Terminais)**

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate  # Linux/Mac
# ou: venv\Scripts\activate  # Windows
python main.py
```

**Terminal 2 - Frontend:**
```bash
npm run dev
```

---

## 🆚 Comparação das Opções

| Opção | Comando | Sistema | Facilidade |
|-------|---------|---------|-----------|
| 1 | `npm run dev:all` | Windows/Mac/Linux | ⭐⭐⭐⭐⭐ |
| 2 | `bash start-dev.sh` | Mac/Linux | ⭐⭐⭐⭐ |
| 3 | 2 Terminais | Todos | ⭐⭐ |

---

## 📝 Explicação de Cada Script

### `npm run dev:all`
- Roda `node start-dev.js`
- Funciona em Windows, Mac e Linux
- Inicia backend em background
- Inicia frontend em foreground
- Limpa tudo ao pressionar Ctrl+C

### `bash start-dev.sh`
- Script bash puro
- Apenas para Mac/Linux
- Semelhante ao Node script

### `npm run dev:frontend`
- Apenas o Next.js
- Para quando backend já está rodando

### `npm run dev:backend`
- Apenas o Backend FastAPI
- Para quando frontend já está rodando

---

## ✅ O que Vai Acontecer

Quando você executar `npm run dev:all`:

```
╔════════════════════════════════════════════════════════╗
║   🚀 GreenScan — Iniciando Backend + Frontend         ║
╚════════════════════════════════════════════════════════╝

ℹ Iniciando Backend (http://localhost:8000)...
✅ Backend iniciado (PID: 12345)
   Docs: http://localhost:8000/docs

ℹ Iniciando Frontend (http://localhost:3000)...
✅ Frontend iniciado
   App: http://localhost:3000

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🎉 Ambos os serviços estão rodando!
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Pressione Ctrl+C para parar todos os serviços

▲ Next.js 15.3.1
- Local:        http://localhost:3000
```

---

## 🐛 Se Tiver Problema

### "Comando não encontrado: npm"
```bash
npm install -g npm@latest
# ou
node --version  # verificar se Node está instalado
```

### "venv not found"
```bash
cd backend
python -m venv venv
pip install -r requirements.txt
```

### "Backend não inicia"
```bash
cd backend
source venv/bin/activate
python main.py
# Ver mensagem de erro
```

### "Port 8000 already in use"
```bash
# Encontrar processo na porta 8000
lsof -i :8000  # Linux/Mac
netstat -ano | findstr :8000  # Windows

# Matar processo
kill -9 <PID>  # Linux/Mac
taskkill /PID <PID> /F  # Windows
```

### "Port 3000 already in use"
```bash
# Mesmo processo acima, mas porta 3000
```

---

## 💡 Dicas

✅ **Sempre execute de dentro da pasta raiz:**
```bash
cd /home/infor26/Documentos/PH3Ano/GreenScan/GreenScan-main
npm run dev:all
```

✅ **Se modificar requirements.txt, reinstale:**
```bash
cd backend
source venv/bin/activate
pip install -r requirements.txt
```

✅ **Para ver logs do backend:**
```bash
tail -f /tmp/greenscan-backend.log
```

✅ **Abrir dois browsers:**
- Backend docs: http://localhost:8000/docs
- Frontend app: http://localhost:3000

---

## 🎉 Pronto!

Agora é só rodar:

```bash
npm run dev:all
```

E começar a desenvolver! 🚀

---

**Última atualização:** 2 de junho de 2026
