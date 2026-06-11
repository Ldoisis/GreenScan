"""
Rota POST /api/analyze
Recebe imagem em base64 → chama OpenRouter → retorna AnalysisResult
"""

import logging
from fastapi import APIRouter, HTTPException

from models.schemas import AnalyzeImageRequest, AnalysisResult
from services.openrouter_service import OpenRouterService
from services.image_processor import validate_mime_type

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/analyze", response_model=AnalysisResult)
async def analyze_image(request: AnalyzeImageRequest):
    """
    Analisa uma imagem e detecta presença de resíduos irregulares
    
    Body:
        - image_base64: string em base64
        - mime_type: tipo MIME (image/jpeg, image/png, image/webp)
    
    Returns:
        AnalysisResult com detecção de resíduos
    """
    try:
        # Validação do MIME type
        if not validate_mime_type(request.mime_type):
            raise HTTPException(
                status_code=400,
                detail="Tipo de imagem não suportado. Use JPEG, PNG ou WebP.",
            )

        # Chama serviço OpenRouter
        service = OpenRouterService()
        result = await service.analyze_image(request.image_base64, request.mime_type)

        return result

    except ValueError as e:
        logger.error(f"[POST /api/analyze] Erro de validação: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"[POST /api/analyze] Erro: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Falha ao analisar a imagem. Tente novamente.",
        )
