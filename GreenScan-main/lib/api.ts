/**
 * Cliente centralizado de API
 * Abstrai todas as chamadas para o backend Python (FastAPI)
 * 
 * Configuração:
 * - Define base URL do backend via NEXT_PUBLIC_API_URL
 * - Fallback para http://localhost:8000 em development
 */

import { CreateReportPayload, CreateReportResponse, AnalysisResult, WasteReport } from './types';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

/**
 * Analisa uma imagem para detecção de resíduos
 */
export async function analyzeImage(
  imageBase64: string,
  mimeType: string
): Promise<AnalysisResult> {
  const response = await fetch(`${API_URL}/api/analyze`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      image_base64: imageBase64,
      mime_type: mimeType,
    }),
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || 'Erro ao analisar imagem');
  }

  return response.json();
}

/**
 * Cria uma denúncia com imagem, localização e análise
 */
export async function createReport(
  payload: CreateReportPayload
): Promise<CreateReportResponse> {
  const response = await fetch(`${API_URL}/api/reports`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || 'Erro ao criar denúncia');
  }

  return response.json();
}

/**
 * Busca todas as denúncias confirmadas (para o mapa)
 */
export async function getReports(): Promise<WasteReport[]> {
  const response = await fetch(`${API_URL}/api/reports`, {
    cache: 'no-store',
  });

  if (!response.ok) {
    throw new Error('Erro ao buscar denúncias');
  }

  const data = await response.json();
  return Array.isArray(data) ? data : [];
}

/**
 * Health check do backend
 */
export async function healthCheck(): Promise<boolean> {
  try {
    const response = await fetch(`${API_URL}/health`);
    return response.ok;
  } catch {
    return false;
  }
}

export const apiClient = {
  analyzeImage,
  createReport,
  getReports,
  healthCheck,
};
