#!/usr/bin/env python3
"""
GreenScan — Script de Inicialização
Inicia o servidor Flask em um comando único
"""

import os
import sys
from pathlib import Path

def main():
    print("\n")
    print("╔════════════════════════════════════════════════════════╗")
    print("║   🚀 GreenScan — Iniciando Servidor Flask             ║")
    print("╚════════════════════════════════════════════════════════╝")
    print("\n")
    
    # Carregar variáveis de ambiente
    print("📦 Carregando configuração...")
    env_file = None
    if Path('.env.local').exists():
        env_file = '.env.local'
    elif Path('.env').exists():
        env_file = '.env'
    
    if not env_file:
        print("❌ Arquivo .env.local ou .env não encontrado!")
        print("   Crie um .env.local com suas credenciais")
        sys.exit(1)
    
    # Carregar com python-dotenv
    try:
        from dotenv import load_dotenv
        load_dotenv(env_file)
        print(f"✅ Configuração carregada de {env_file}")
    except ImportError:
        print("⚠️  python-dotenv não instalado, carregando variáveis manualmente...")
        with open(env_file) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    os.environ[key.strip()] = value.strip().strip('"\'')
    
    # Verificar dependências
    print("📦 Verificando dependências...")
    try:
        import flask
        import supabase
        print("✅ Flask instalado")
        print("✅ Supabase instalado")
    except ImportError as e:
        print(f"❌ Dependência faltando: {e}")
        print("   Execute: pip install -r requirements.txt")
        sys.exit(1)
    
    # Iniciar Flask
    print("\n📡 Iniciando servidor Flask...")
    port = os.getenv("FLASK_PORT", "5000")
    
    try:
        print(f"\n✅ Servidor iniciado em http://localhost:{port}")
        print(f"✅ API docs em http://localhost:{port}/api/")
        print("\nPressione Ctrl+C para parar\n")
        
        from app import app
        app.run(
            host='0.0.0.0',
            port=int(port),
            debug=os.getenv("FLASK_ENV") == "development",
            use_reloader=False
        )
    
    except KeyboardInterrupt:
        print("\n\n🛑 Servidor encerrado")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Erro ao iniciar: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
