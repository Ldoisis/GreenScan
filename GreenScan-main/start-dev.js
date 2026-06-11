#!/usr/bin/env node

/**
 * GreenScan — Script para Iniciar Backend + Frontend Juntos
 * Compatível com Windows, Mac e Linux
 */

const { spawn } = require('child_process');
const path = require('path');
const fs = require('fs');

const PROJECT_ROOT = __dirname;
const BACKEND_DIR = path.join(PROJECT_ROOT, 'backend');

// Cores para terminal
const colors = {
  reset: '\x1b[0m',
  blue: '\x1b[34m',
  green: '\x1b[32m',
  yellow: '\x1b[33m',
  red: '\x1b[31m',
};

const log = {
  info: (msg) => console.log(`${colors.blue}ℹ ${msg}${colors.reset}`),
  success: (msg) => console.log(`${colors.green}✅ ${msg}${colors.reset}`),
  warn: (msg) => console.log(`${colors.yellow}⚠️  ${msg}${colors.reset}`),
  error: (msg) => console.log(`${colors.red}❌ ${msg}${colors.reset}`),
};

let backendProcess = null;
let frontendProcess = null;

// Cleanup ao Ctrl+C
process.on('SIGINT', () => {
  console.log('\n');
  log.warn('Encerrando serviços...');
  
  if (backendProcess) backendProcess.kill();
  if (frontendProcess) frontendProcess.kill();
  
  setTimeout(() => {
    log.success('Serviços encerrados');
    process.exit(0);
  }, 500);
});

async function startBackend() {
  return new Promise((resolve, reject) => {
    log.info('Iniciando Backend (http://localhost:8000)...');
    
    const isWindows = process.platform === 'win32';
    const venvPath = path.join(BACKEND_DIR, 'venv');
    
    // Verificar se venv existe
    if (!fs.existsSync(venvPath)) {
      log.warn('venv não encontrado. Criando...');
      
      const pythonCreateVenv = spawn('python', ['-m', 'venv', venvPath], {
        cwd: BACKEND_DIR,
        stdio: 'inherit',
      });
      
      pythonCreateVenv.on('close', (code) => {
        if (code !== 0) {
          reject(new Error('Falha ao criar venv'));
        } else {
          startBackendProcess(resolve, reject);
        }
      });
    } else {
      startBackendProcess(resolve, reject);
    }
  });
}

function startBackendProcess(resolve, reject) {
  const isWindows = process.platform === 'win32';
  const pythonCmd = isWindows
    ? path.join(BACKEND_DIR, 'venv', 'Scripts', 'python.exe')
    : 'python3';
  
  backendProcess = spawn(pythonCmd, ['main.py'], {
    cwd: BACKEND_DIR,
    stdio: 'pipe',
  });
  
  backendProcess.stdout.on('data', (data) => {
    console.log(`${colors.blue}[Backend]${colors.reset} ${data.toString().trim()}`);
  });
  
  backendProcess.stderr.on('data', (data) => {
    console.log(`${colors.blue}[Backend]${colors.reset} ${data.toString().trim()}`);
  });
  
  backendProcess.on('error', (err) => {
    reject(err);
  });
  
  // Aguardar 2s para backend iniciar
  setTimeout(() => {
    log.success('Backend iniciado (PID: ' + backendProcess.pid + ')');
    log.info('Docs: http://localhost:8000/docs');
    resolve();
  }, 2000);
}

async function startFrontend() {
  return new Promise((resolve) => {
    log.info('Iniciando Frontend (http://localhost:3000)...');
    
    frontendProcess = spawn('npm', ['run', 'dev'], {
      cwd: PROJECT_ROOT,
      stdio: 'inherit',
    });
    
    setTimeout(() => {
      log.success('Frontend iniciado');
      log.info('App: http://localhost:3000');
      resolve();
    }, 3000);
  });
}

async function main() {
  console.log(`
${colors.blue}╔════════════════════════════════════════════════════════╗${colors.reset}
${colors.blue}║   🚀 GreenScan — Iniciando Backend + Frontend         ║${colors.reset}
${colors.blue}╚════════════════════════════════════════════════════════╝${colors.reset}
  `);
  
  try {
    await startBackend();
    await startFrontend();
    
    console.log(`
${colors.green}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${colors.reset}
${colors.green}🎉 Ambos os serviços estão rodando!${colors.reset}
${colors.green}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${colors.reset}

Pressione Ctrl+C para parar todos os serviços
    `);
  } catch (error) {
    log.error('Falha ao iniciar: ' + error.message);
    process.exit(1);
  }
}

main();
