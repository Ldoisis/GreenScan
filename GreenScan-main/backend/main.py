"""
GreenScan Backend — FastAPI Application
Versão Python dos endpoints Next.js
"""

import os
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

from routes import api_router

# Carrega variáveis de ambiente
load_dotenv()

# Configuração de logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Gerencia o ciclo de vida da aplicação"""
    logger.info("🚀 GreenScan Backend iniciado")
    yield
    logger.info("🛑 GreenScan Backend encerrado")


# Criar aplicação FastAPI
app = FastAPI(
    title="GreenScan API",
    description="Backend para sistema de detecção de descartes irregulares",
    version="1.0.0",
    lifespan=lifespan,
)

# Configurar CORS
allowed_origins = [
    "http://localhost:3000",
    "http://localhost:8000",
    os.getenv("NEXT_PUBLIC_APP_URL", "http://localhost:3000"),
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir rotas
app.include_router(api_router)


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "ok", "service": "GreenScan Backend"}


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "name": "GreenScan API",
        "version": "1.0.0",
        "status": "running",
        "docs": "/docs",
        "redoc": "/redoc",
    }


if __name__ == "__main__":
    import uvicorn

    port = int(os.getenv("BACKEND_PORT", 8000))
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=port,
        reload=os.getenv("APP_ENV") == "development",
        log_level="info",
    )
