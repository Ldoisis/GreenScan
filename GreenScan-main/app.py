"""
GreenScan — Aplicação Flask Completa (Frontend + API)
Servidor único que roda tudo em Python puro
"""

import os
import json
import base64
import logging
from datetime import datetime
from io import BytesIO
from pathlib import Path

from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
from dotenv import load_dotenv
from PIL import Image
import requests

# Carrega variáveis de ambiente (.env.local ou .env)
if Path('.env.local').exists():
    load_dotenv('.env.local')
elif Path('.env').exists():
    load_dotenv('.env')

# Configuração de logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

# Criar aplicação Flask
app = Flask(__name__, 
            template_folder='templates',
            static_folder='static',
            static_url_path='/static')

# Configurações
app.config['MAX_CONTENT_LENGTH'] = 10 * 1024 * 1024  # 10MB max
app.config['UPLOAD_FOLDER'] = '/tmp/greenscan_uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Variáveis de ambiente
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
SUPABASE_URL = os.getenv("NEXT_PUBLIC_SUPABASE_URL")
SUPABASE_KEY = os.getenv("NEXT_PUBLIC_SUPABASE_ANON_KEY")
SUPABASE_SERVICE_KEY = os.getenv("SUPABASE_SERVICE_ROLE_KEY")
APP_URL = os.getenv("NEXT_PUBLIC_APP_URL", "http://localhost:5000")
CONFIDENCE_THRESHOLD = 0.65

# ============================================================
# ROTAS DE FRONTEND (HTML)
# ============================================================

@app.route('/')
def index():
    """Página inicial - Mapa + Formulário"""
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    """Dashboard pessoal"""
    return render_template('dashboard.html')

@app.route('/report')
def report_page():
    """Página de reportagem"""
    return render_template('report.html')

# ============================================================
# ROTAS DE API
# ============================================================

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "ok",
        "service": "GreenScan",
        "timestamp": datetime.utcnow().isoformat()
    })

@app.route('/api/analyze', methods=['POST'])
def analyze_image():
    """
    Analisa uma imagem e detecta resíduos
    
    Body JSON:
        - image_base64: string em base64
        - mime_type: tipo MIME (image/jpeg, image/png, image/webp)
    """
    try:
        data = request.get_json()
        
        if not data or 'image_base64' not in data or 'mime_type' not in data:
            return jsonify({
                "error": "Campos obrigatórios: image_base64, mime_type"
            }), 400
        
        image_base64 = data['image_base64']
        mime_type = data['mime_type']
        
        # Validar MIME type
        if mime_type not in ['image/jpeg', 'image/png', 'image/webp']:
            return jsonify({
                "error": "Tipo MIME não suportado. Use JPEG, PNG ou WebP."
            }), 400
        
        # Chamar OpenRouter para análise
        analysis_result = _analyze_with_openrouter(image_base64, mime_type)
        
        return jsonify(analysis_result)
    
    except Exception as e:
        logger.error(f"Erro ao analisar imagem: {str(e)}")
        return jsonify({
            "error": f"Falha ao analisar imagem: {str(e)}"
        }), 500

@app.route('/api/reports', methods=['GET'])
def get_reports():
    """
    Busca todas as denúncias confirmadas (para o mapa)
    """
    try:
        # Requisição ao Supabase
        headers = {
            'apikey': SUPABASE_KEY,
            'Authorization': f'Bearer {SUPABASE_KEY}',
        }
        
        response = requests.get(
            f"{SUPABASE_URL}/rest/v1/reports?"
            "select=*&has_waste=eq.true&status=eq.confirmed&order=created_at.desc",
            headers=headers,
            timeout=10
        )
        
        if response.status_code != 200:
            logger.error(f"Erro ao buscar reports: {response.text}")
            return jsonify([])
        
        reports = response.json()
        return jsonify(reports)
    
    except Exception as e:
        logger.error(f"Erro ao buscar denúncias: {str(e)}")
        return jsonify([])

@app.route('/api/reports', methods=['POST'])
def create_report():
    """
    Cria uma nova denúncia: upload → análise → persistência
    
    Body JSON:
        - image_file: string em base64
        - mime_type: tipo MIME
        - latitude: float
        - longitude: float
        - address: string opcional
        - user_id: string opcional
    """
    try:
        data = request.get_json()
        
        # Validação dos campos obrigatórios
        required_fields = ['image_file', 'mime_type', 'latitude', 'longitude']
        if not all(field in data for field in required_fields):
            return jsonify({
                "accepted": False,
                "reason": f"Campos obrigatórios: {', '.join(required_fields)}"
            }), 400
        
        image_base64 = data['image_file']
        mime_type = data['mime_type']
        latitude = float(data['latitude'])
        longitude = float(data['longitude'])
        address = data.get('address', '')
        user_id = data.get('user_id')
        
        # Analisar imagem
        logger.info("Analisando imagem com OpenRouter...")
        analysis = _analyze_with_openrouter(image_base64, mime_type)
        
        # Verificar confiança
        if not analysis.get('has_waste', False) or analysis.get('confidence', 0) < CONFIDENCE_THRESHOLD:
            return jsonify({
                "accepted": False,
                "reason": "Nenhum descarte irregular detectado na imagem."
            }), 200
        
        # Fazer upload da imagem no Supabase Storage
        image_url = _upload_image_to_supabase(image_base64, mime_type)
        
        # Criar denúncia no banco de dados
        report = {
            "image_url": image_url,
            "latitude": latitude,
            "longitude": longitude,
            "address": address,
            "has_waste": analysis['has_waste'],
            "confidence": analysis['confidence'],
            "waste_types": analysis['waste_types'],
            "severity": analysis['severity'],
            "description": analysis['description'],
            "status": "confirmed",
            "user_id": user_id,
            "created_at": datetime.utcnow().isoformat()
        }
        
        # Inserir no Supabase
        response = _insert_report_to_supabase(report)
        
        if response:
            logger.info(f"Denúncia criada: {response.get('id')}")
            return jsonify({
                "accepted": True,
                "report": response
            }), 201
        else:
            return jsonify({
                "accepted": False,
                "reason": "Erro ao salvar denúncia no banco de dados."
            }), 500
    
    except Exception as e:
        logger.error(f"Erro ao criar denúncia: {str(e)}")
        return jsonify({
            "accepted": False,
            "reason": f"Erro: {str(e)}"
        }), 500

# ============================================================
# FUNÇÕES AUXILIARES
# ============================================================

def _analyze_with_openrouter(image_base64: str, mime_type: str) -> dict:
    """Analisa uma imagem com OpenRouter Vision API"""
    
    if not OPENROUTER_API_KEY:
        raise ValueError("OPENROUTER_API_KEY não configurada")
    
    system_prompt = """Você é um modelo especializado em análise de imagens ambientais para o sistema GreenScan.

Seu papel é analisar imagens enviadas por usuários e determinar com precisão se há resíduos sólidos descartados de forma inadequada.

Entenda como descarte inadequado:
- Lixo jogado em vias públicas, calçadas, terrenos baldios
- Acúmulo de resíduos fora de lixeiras
- Entulho, móveis descartados irregularmente
- Sacolas de lixo fora de locais apropriados

Responda SEMPRE com um objeto JSON válido APENAS, sem texto:
{
  "has_waste": true,
  "confidence": 0.95,
  "waste_types": ["lixo doméstico"],
  "severity": "high",
  "description": "Descrição em português"
}"""
    
    try:
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                "Content-Type": "application/json",
                "HTTP-Referer": APP_URL,
                "X-Title": "GreenScan",
            },
            json={
                "model": "nvidia/nemotron-nano-12b-v2-vl:free",
                "messages": [
                    {"role": "system", "content": system_prompt},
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
                                "text": "Analise esta imagem e retorne APENAS o JSON.",
                            },
                        ],
                    },
                ],
            },
            timeout=60
        )
        
        if not response.ok:
            logger.error(f"OpenRouter error: {response.text}")
            raise ValueError(f"OpenRouter API error {response.status_code}")
        
        data = response.json()
        content = data.get("choices", [{}])[0].get("message", {}).get("content", "")
        
        if not content:
            raise ValueError("Resposta vazia da OpenRouter API")
        
        # Limpar markdown fences
        clean = content.replace("```json\n", "").replace("\n```", "").strip()
        
        try:
            result = json.loads(clean)
        except json.JSONDecodeError as e:
            logger.error(f"Erro ao fazer parse JSON: {clean}")
            raise ValueError(f"Erro ao fazer parse JSON: {str(e)}")
        
        return {
            "has_waste": result.get("has_waste", False),
            "confidence": result.get("confidence", 0.0),
            "waste_types": result.get("waste_types", []),
            "severity": result.get("severity"),
            "description": result.get("description", ""),
        }
    
    except Exception as e:
        logger.error(f"Erro na análise com OpenRouter: {str(e)}")
        raise

def _upload_image_to_supabase(image_base64: str, mime_type: str) -> str:
    """Faz upload de imagem no Supabase Storage"""
    
    try:
        # Decodificar base64
        image_data = base64.b64decode(image_base64)
        
        # Gerar nome do arquivo
        timestamp = datetime.utcnow().isoformat().replace(':', '-')
        ext = mime_type.split('/')[-1].split(';')[0]
        filename = f"reports/{timestamp}.{ext}"
        
        # Upload no Supabase Storage
        headers = {
            'apikey': SUPABASE_KEY,
            'Authorization': f'Bearer {SUPABASE_KEY}',
            'Content-Type': mime_type,
        }
        
        response = requests.post(
            f"{SUPABASE_URL}/storage/v1/object/reports/{filename}",
            headers=headers,
            data=image_data,
            timeout=30
        )
        
        if response.status_code not in [200, 201]:
            logger.error(f"Erro ao fazer upload: {response.text}")
            raise ValueError(f"Upload error: {response.status_code}")
        
        # Retornar URL pública
        image_url = f"{SUPABASE_URL}/storage/v1/object/public/reports/{filename}"
        return image_url
    
    except Exception as e:
        logger.error(f"Erro ao fazer upload de imagem: {str(e)}")
        raise

def _insert_report_to_supabase(report: dict) -> dict:
    """Insere denúncia no banco de dados Supabase"""
    
    try:
        headers = {
            'apikey': SUPABASE_SERVICE_KEY,
            'Authorization': f'Bearer {SUPABASE_SERVICE_KEY}',
            'Content-Type': 'application/json',
            'Prefer': 'return=representation',
        }
        
        response = requests.post(
            f"{SUPABASE_URL}/rest/v1/reports",
            headers=headers,
            json=report,
            timeout=10
        )
        
        if response.status_code not in [200, 201]:
            logger.error(f"Erro ao inserir report: {response.text}")
            return None
        
        return response.json()[0] if response.json() else report
    
    except Exception as e:
        logger.error(f"Erro ao inserir denúncia: {str(e)}")
        return None

# ============================================================
# ERROR HANDLERS
# ============================================================

@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "Internal server error"}), 500

# ============================================================
# MAIN
# ============================================================

if __name__ == '__main__':
    port = int(os.getenv("FLASK_PORT", 5000))
    debug = os.getenv("FLASK_ENV") == "development"
    
    logger.info(f"🚀 GreenScan iniciando em http://localhost:{port}")
    app.run(
        host='0.0.0.0',
        port=port,
        debug=debug
    )
