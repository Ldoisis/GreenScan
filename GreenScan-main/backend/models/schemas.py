"""
Modelos Pydantic para validação de dados
Equivalentes aos tipos TypeScript definidos em lib/types.ts
"""

from datetime import datetime
from typing import List, Optional, Literal
from pydantic import BaseModel, Field


class AnalysisResult(BaseModel):
    """Resultado da análise de imagem pela IA"""
    has_waste: bool
    confidence: float = Field(..., ge=0.0, le=1.0)
    waste_types: List[str]
    severity: Optional[Literal["low", "medium", "high"]] = None
    description: str


class WasteReport(BaseModel):
    """Representa uma denúncia de descarte irregular no banco de dados"""
    id: str
    created_at: datetime
    user_id: Optional[str] = None
    image_url: str
    latitude: float
    longitude: float
    address: Optional[str] = None
    has_waste: bool
    confidence: float
    waste_types: List[str]
    severity: Optional[Literal["low", "medium", "high"]] = None
    description: str
    status: Literal["pending", "confirmed", "rejected"]

    class Config:
        from_attributes = True


class CreateReportPayload(BaseModel):
    """Payload enviado ao endpoint de criação de denúncia"""
    image_file: str  # base64
    mime_type: str
    latitude: float
    longitude: float
    address: Optional[str] = None
    user_id: Optional[str] = None


class CreateReportResponse(BaseModel):
    """Resposta da API ao criar uma denúncia"""
    accepted: bool
    reason: Optional[str] = None
    report: Optional[WasteReport] = None


class AnalyzeImageRequest(BaseModel):
    """Request para análise de imagem"""
    image_base64: str
    mime_type: str
