"""
Serviço OpenRouter — Análise de imagens com visão computacional
Equivalente a lib/openrouter.ts
"""

import os
import json
import logging
from typing import Optional

import httpx

from models.schemas import AnalysisResult

logger = logging.getLogger(__name__)

OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "nvidia/nemotron-nano-12b-v2-vl:free"

SYSTEM_PROMPT = """Você é um modelo especializado em análise de imagens ambientais para o sistema GreenScan, uma plataforma de monitoramento de descarte irregular de resíduos sólidos.

Seu papel é analisar imagens enviadas por usuários e determinar com precisão se há resíduos sólidos descartados de forma inadequada no ambiente visível na foto.

Entenda como descarte inadequado:
- Lixo jogado em vias públicas, calçadas, terrenos baldios ou áreas verdes
- Acúmulo de resíduos fora de lixeiras ou contêineres oficiais
- Entulho, móveis ou objetos volumosos descartados irregularmente
- Sacolas de lixo fora de locais apropriados de coleta

Não considere como descarte inadequado:
- Lixeiras, contêineres ou bags de entulho devidamente posicionados
- Áreas de triagem ou reciclagem sinalizadas
- Imagens sem evidência clara de resíduos

Responda SEMPRE e APENAS com um objeto JSON válido, sem texto antes ou depois:
{
  "has_waste": true,
  "confidence": 0.95,
  "waste_types": ["lixo doméstico", "entulho"],
  "severity": "high",
  "description": "Descrição objetiva em português do que foi identificado na imagem"
}

Campos obrigatórios:
- has_waste: boolean
- confidence: número entre 0.0 e 1.0
- waste_types: array de strings (vazio se não houver lixo)
- severity: "low", "medium", "high" ou null
- description: string em português"""


class OpenRouterService:
    """Serviço para análise de imagens via OpenRouter API"""

    def __init__(self, api_key: Optional[str] = None, app_url: Optional[str] = None):
        self.api_key = api_key or os.getenv("OPENROUTER_API_KEY")
        self.app_url = app_url or os.getenv("NEXT_PUBLIC_APP_URL", "http://localhost:3000")

        if not self.api_key:
            raise ValueError("OPENROUTER_API_KEY não configurada no ambiente.")

    async def analyze_image(self, image_base64: str, mime_type: str) -> AnalysisResult:
        """
        Analisa uma imagem e retorna resultado da detecção de resíduos
        
        Args:
            image_base64: Imagem codificada em base64
            mime_type: Tipo MIME da imagem (image/jpeg, image/png, image/webp)
            
        Returns:
            AnalysisResult com detecção de resíduos
            
        Raises:
            ValueError: Se a resposta da API for inválida
            httpx.HTTPError: Se houver erro na requisição HTTP
        """
        async with httpx.AsyncClient() as client:
            response = await client.post(
                OPENROUTER_API_URL,
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json",
                    "HTTP-Referer": self.app_url,
                    "X-Title": "GreenScan",
                },
                json={
                    "model": MODEL,
                    "messages": [
                        {"role": "system", "content": SYSTEM_PROMPT},
                        {
                            "role": "user",
                            "content": [
                                {
                                    "type": "image_url",
                                    "image_url": {
                                        "url": f"data:{mime_type};base64,{image_base64}",
                                    },
                                },
                                {
                                    "type": "text",
                                    "text": "Analise esta imagem e retorne APENAS o JSON conforme instruído.",
                                },
                            ],
                        },
                    ],
                },
                timeout=60.0,
            )

            if not response.is_success:
                error_text = response.text
                logger.error(f"OpenRouter API error {response.status_code}: {error_text}")
                raise ValueError(f"OpenRouter API error {response.status_code}: {error_text}")

            data = response.json()
            content = data.get("choices", [{}])[0].get("message", {}).get("content")

            if not content:
                raise ValueError("Resposta vazia da OpenRouter API.")

            # Remove possíveis markdown fences (```json ... ```)
            clean = content.replace("```json\n", "").replace("\n```", "").strip()

            try:
                parsed = json.loads(clean)
            except json.JSONDecodeError as e:
                logger.error(f"Erro ao fazer parse da resposta JSON: {clean}")
                raise ValueError(f"Erro ao fazer parse da resposta JSON: {str(e)}")

            # Validação básica
            if not isinstance(parsed, dict):
                raise ValueError("Resposta não é um objeto JSON válido.")

            # Cria objeto AnalysisResult
            return AnalysisResult(
                has_waste=parsed.get("has_waste", False),
                confidence=parsed.get("confidence", 0.0),
                waste_types=parsed.get("waste_types", []),
                severity=parsed.get("severity"),
                description=parsed.get("description", ""),
            )
