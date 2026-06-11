"""
Exemplo de integração do Backend Python com o Frontend Next.js
Este arquivo mostra como atualizar os componentes React para usar o novo backend.
"""

# ============================================================
# 1. Criar serviço de API (lib/api.ts)
# ============================================================

"""
// lib/api.ts
import { AnalysisResult, CreateReportResponse, WasteReport } from './types';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:3000';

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
    throw new Error(error.detail || 'Erro na análise');
  }

  return response.json();
}

export async function createReport(payload: {
  image_file: string;
  mime_type: string;
  latitude: number;
  longitude: number;
  address?: string;
  user_id?: string;
}): Promise<CreateReportResponse> {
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

export async function getReports(): Promise<WasteReport[]> {
  const response = await fetch(`${API_URL}/api/reports`);

  if (!response.ok) {
    throw new Error('Erro ao buscar denúncias');
  }

  return response.json();
}
"""

# ============================================================
# 2. Atualizar componente ReportForm.tsx
# ============================================================

"""
// components/ReportForm.tsx
'use client';

import { useState, useRef } from 'react';
import { analyzeImage, createReport } from '@/lib/api';

export default function ReportForm() {
  const [selectedImage, setSelectedImage] = useState<File | null>(null);
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [analysisResult, setAnalysisResult] = useState(null);
  const [latitude, setLatitude] = useState<number | null>(null);
  const [longitude, setLongitude] = useState<number | null>(null);
  const fileInputRef = useRef<HTMLInputElement>(null);

  // Obter localização do usuário
  const getLocation = () => {
    navigator.geolocation.getCurrentPosition((position) => {
      setLatitude(position.coords.latitude);
      setLongitude(position.coords.longitude);
    });
  };

  // Analisar imagem
  const handleAnalyze = async () => {
    if (!selectedImage) return;

    setIsAnalyzing(true);
    try {
      const reader = new FileReader();
      reader.onload = async (e) => {
        const base64 = (e.target?.result as string).split(',')[1];
        const result = await analyzeImage(base64, selectedImage.type);
        setAnalysisResult(result);
      };
      reader.readAsDataURL(selectedImage);
    } catch (error) {
      alert('Erro na análise: ' + error.message);
    } finally {
      setIsAnalyzing(false);
    }
  };

  // Submeter denúncia
  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    if (!selectedImage || !latitude || !longitude || !analysisResult) {
      alert('Preencha todos os campos');
      return;
    }

    try {
      const reader = new FileReader();
      reader.onload = async (e) => {
        const base64 = (e.target?.result as string).split(',')[1];

        const response = await createReport({
          image_file: base64,
          mime_type: selectedImage.type,
          latitude,
          longitude,
          address: '', // Adicione endereço se necessário
        });

        if (response.accepted) {
          alert('Denúncia criada com sucesso!');
          setSelectedImage(null);
          setAnalysisResult(null);
          if (fileInputRef.current) fileInputRef.current.value = '';
        } else {
          alert('Denúncia rejeitada: ' + response.reason);
        }
      };
      reader.readAsDataURL(selectedImage);
    } catch (error) {
      alert('Erro ao criar denúncia: ' + error.message);
    }
  };

  return (
    <form onSubmit={handleSubmit} className=\"space-y-4\">
      <div>
        <label className=\"block text-sm font-medium mb-2\">Imagem</label>
        <input
          ref={fileInputRef}
          type=\"file\"
          accept=\"image/*\"
          onChange={(e) => setSelectedImage(e.target.files?.[0] || null)}
          className=\"block w-full\"
        />
      </div>

      {selectedImage && !analysisResult && (
        <button
          type=\"button\"
          onClick={handleAnalyze}
          disabled={isAnalyzing}
          className=\"px-4 py-2 bg-blue-500 text-white rounded disabled:opacity-50\"
        >
          {isAnalyzing ? 'Analisando...' : 'Analisar Imagem'}
        </button>
      )}

      {analysisResult && (
        <div className=\"p-4 bg-green-50 border border-green-200 rounded\">
          <p className=\"font-semibold\">Resultado: {analysisResult.has_waste ? '✅ Lixo detectado' : '❌ Nenhum lixo'}</p>
          <p>Confiança: {(analysisResult.confidence * 100).toFixed(0)}%</p>
          <p>Severidade: {analysisResult.severity}</p>
          <p>Descrição: {analysisResult.description}</p>
        </div>
      )}

      <div>
        <label className=\"block text-sm font-medium mb-2\">Localização</label>
        <button
          type=\"button\"
          onClick={getLocation}
          className=\"px-4 py-2 bg-gray-500 text-white rounded\"
        >
          Obter Localização
        </button>
        {latitude && longitude && (
          <p className=\"mt-2 text-sm text-gray-600\">
            Lat: {latitude.toFixed(4)}, Long: {longitude.toFixed(4)}
          </p>
        )}
      </div>

      <button
        type=\"submit\"
        disabled={!analysisResult || !latitude || !longitude}
        className=\"w-full px-4 py-2 bg-green-500 text-white rounded disabled:opacity-50\"
      >
        Submeter Denúncia
      </button>
    </form>
  );
}
"""

# ============================================================
# 3. Atualizar componente Map.tsx para buscar denúncias
# ============================================================

"""
// components/Map.tsx
'use client';

import { useEffect, useState } from 'react';
import { MapContainer, TileLayer, Marker, Popup } from 'react-leaflet';
import { getReports } from '@/lib/api';
import { WasteReport } from '@/lib/types';

export default function Map() {
  const [reports, setReports] = useState<WasteReport[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchReports = async () => {
      try {
        const data = await getReports();
        setReports(data);
      } catch (error) {
        console.error('Erro ao buscar denúncias:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchReports();
  }, []);

  if (loading) return <div>Carregando...</div>;

  return (
    <MapContainer center={[-23.5505, -46.6333]} zoom={13} style={{ height: '500px', width: '100%' }}>
      <TileLayer url=\"https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png\" />
      {reports.map((report) => (
        <Marker key={report.id} position={[report.latitude, report.longitude]}>
          <Popup>
            <div>
              <img src={report.image_url} alt=\"Denúncia\" style={{ width: '200px', marginBottom: '8px' }} />
              <p className=\"font-semibold\">{report.description}</p>
              <p className=\"text-sm\">Severidade: {report.severity}</p>
              <p className=\"text-sm\">Confiança: {(report.confidence * 100).toFixed(0)}%</p>
            </div>
          </Popup>
        </Marker>
      ))}
    </MapContainer>
  );
}
"""

# ============================================================
# 4. Adicionar variável de ambiente
# ============================================================

"""
// .env.local
NEXT_PUBLIC_API_URL=http://localhost:8000
"""

# ============================================================
# 5. Hooks customizados (opcional)
# ============================================================

"""
// hooks/useApi.ts
import { useState, useCallback } from 'react';

export function useApi<T>(fn: () => Promise<T>) {
  const [data, setData] = useState<T | null>(null);
  const [error, setError] = useState<Error | null>(null);
  const [loading, setLoading] = useState(false);

  const execute = useCallback(async () => {
    try {
      setLoading(true);
      const result = await fn();
      setData(result);
      setError(null);
    } catch (err) {
      setError(err instanceof Error ? err : new Error(String(err)));
    } finally {
      setLoading(false);
    }
  }, [fn]);

  return { data, error, loading, execute };
}

// Uso:
// const { data: reports, loading, error, execute } = useApi(() => getReports());
// useEffect(() => execute(), [execute]);
"""
