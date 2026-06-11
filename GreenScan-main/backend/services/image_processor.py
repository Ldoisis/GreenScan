"""
Processamento e validação de imagens
"""

import base64
import io
from PIL import Image
from typing import Tuple


ALLOWED_MIME_TYPES = {"image/jpeg", "image/png", "image/webp"}


def validate_mime_type(mime_type: str) -> bool:
    """Valida se o tipo MIME é aceito"""
    return mime_type in ALLOWED_MIME_TYPES


def decode_base64_image(image_base64: str) -> bytes:
    """Decodifica uma string base64 para bytes"""
    try:
        return base64.b64decode(image_base64)
    except Exception as e:
        raise ValueError(f"Erro ao decodificar imagem base64: {str(e)}")


def get_image_extension(mime_type: str) -> str:
    """Retorna extensão de arquivo a partir do MIME type"""
    mime_to_ext = {
        "image/jpeg": "jpg",
        "image/png": "png",
        "image/webp": "webp",
    }
    return mime_to_ext.get(mime_type, "jpg")


def validate_image_data(image_bytes: bytes) -> bool:
    """Valida se os bytes representam uma imagem válida"""
    try:
        img = Image.open(io.BytesIO(image_bytes))
        img.verify()
        return True
    except Exception:
        return False


def get_image_size(image_bytes: bytes) -> Tuple[int, int]:
    """Retorna dimensões (width, height) de uma imagem"""
    try:
        img = Image.open(io.BytesIO(image_bytes))
        return img.size
    except Exception:
        return (0, 0)
