"""
Rotas GET + POST /api/reports
GET  → Lista reports confirmados (mapa público)
POST → Cria nova denúncia: upload → análise → persistência
"""

import logging
import base64
from datetime import datetime
from typing import List

from fastapi import APIRouter, HTTPException, Response

from models.schemas import (
    CreateReportPayload,
    CreateReportResponse,
    WasteReport,
    AnalysisResult,
)
from services.supabase_client import get_supabase_admin
from services.openrouter_service import OpenRouterService
from services.image_processor import (
    validate_mime_type,
    decode_base64_image,
    get_image_extension,
)

logger = logging.getLogger(__name__)
router = APIRouter()

# Limiar mínimo de confiança para aceitar uma denúncia
CONFIDENCE_THRESHOLD = 0.65


@router.get("/reports", response_model=List[WasteReport])
async def get_reports(response: Response):
    """
    Busca todos os reports públicos confirmados para o mapa
    
    Returns:
        Lista de WasteReport confirmados
    """
    try:
        supabase = get_supabase_admin()
        
        response_data = (
            supabase.table("reports")
            .select("*")
            .eq("has_waste", True)
            .eq("status", "confirmed")
            .order("created_at", desc=True)
            .execute()
        )

        reports = response_data.data or []
        
        # Configura cache (ISR 60s com revalidação de 300s)
        response.headers["Cache-Control"] = "s-maxage=60, stale-while-revalidate=300"
        
        return [WasteReport(**report) for report in reports]

    except Exception as e:
        logger.error(f"[GET /api/reports] Erro: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Falha ao buscar denúncias.",
        )


@router.post("/reports", response_model=CreateReportResponse, status_code=201)
async def create_report(payload: CreateReportPayload):
    """
    Fluxo completo: upload → análise → inserção no BD
    
    Body:
        - image_file: string em base64
        - mime_type: tipo MIME
        - latitude: float
        - longitude: float
        - address: string opcional
        - user_id: string opcional
    
    Returns:
        CreateReportResponse com status da denúncia
    """
    try:
        supabase = get_supabase_admin()

        # Validação dos campos obrigatórios
        if (
            not payload.image_file
            or not payload.mime_type
            or payload.latitude is None
            or payload.longitude is None
        ):
            raise HTTPException(
                status_code=400,
                detail="Campos image_file, mime_type, latitude e longitude são obrigatórios.",
            )

        # Validação do MIME type
        if not validate_mime_type(payload.mime_type):
            raise HTTPException(
                status_code=400,
                detail="Tipo de imagem não suportado. Use JPEG, PNG ou WebP.",
            )

        # ── 1. Upload da imagem para o Supabase Storage ──────────
        try:
            image_bytes = decode_base64_image(payload.image_file)
        except ValueError as e:
            raise HTTPException(status_code=400, detail=str(e))

        extension = get_image_extension(payload.mime_type)
        import random
        import time
        file_name = f"{int(time.time())}-{random.randint(100000, 999999)}.{extension}"
        storage_path = f"public/{file_name}"

        try:
            supabase.storage.from_("report-images").upload(
                storage_path,
                image_bytes,
                file_options={"content-type": payload.mime_type},
            )
        except Exception as e:
            logger.error(f"[POST /api/reports] Erro no upload: {str(e)}")
            raise HTTPException(
                status_code=500,
                detail="Falha ao fazer upload da imagem.",
            )

        # Gera URL pública da imagem
        url_response = supabase.storage.from_("report-images").get_public_url(
            storage_path
        )
        image_url = url_response

        # ── 2. Análise da imagem com o modelo de visão ───────────
        try:
            service = OpenRouterService()
            analysis = await service.analyze_image(payload.image_file, payload.mime_type)
        except Exception as e:
            logger.error(f"[POST /api/reports] Erro na análise: {str(e)}")
            raise HTTPException(
                status_code=500,
                detail="Falha ao analisar a imagem.",
            )

        # ── 3. Validação do resultado: rejeita se sem descarte ───
        if not analysis.has_waste or analysis.confidence < CONFIDENCE_THRESHOLD:
            return CreateReportResponse(
                accepted=False,
                reason=f"Nenhum descarte irregular detectado na imagem. "
                       f"(Confiança: {int(analysis.confidence * 100)}%)",
            )

        # ── 4. Inserção no banco de dados como confirmado ────────
        insert_payload = {
            "user_id": payload.user_id or None,
            "image_url": image_url,
            "latitude": payload.latitude,
            "longitude": payload.longitude,
            "address": payload.address or None,
            "has_waste": analysis.has_waste,
            "confidence": analysis.confidence,
            "waste_types": analysis.waste_types,
            "severity": analysis.severity,
            "description": analysis.description,
            "status": "confirmed",
        }

        try:
            insert_response = (
                supabase.table("reports")
                .insert(insert_payload)
                .execute()
            )
            
            report_data = insert_response.data[0] if insert_response.data else None
            
            if not report_data:
                raise ValueError("Nenhum dado retornado da inserção")
            
            report = WasteReport(**report_data)

        except Exception as e:
            logger.error(f"[POST /api/reports] Erro na inserção: {str(e)}")
            raise HTTPException(
                status_code=500,
                detail="Falha ao salvar a denúncia.",
            )

        return CreateReportResponse(accepted=True, report=report)

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"[POST /api/reports] Erro geral: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Erro interno. Tente novamente.",
        )
