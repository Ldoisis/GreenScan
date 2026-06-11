"""
Cliente Supabase configurado para o backend Python
Equivalente a lib/supabase.ts
"""

import os
from supabase import create_client, Client


def get_supabase_admin() -> Client:
    """
    Retorna cliente admin do Supabase (server-side)
    Usa service role key, ignora RLS
    """
    supabase_url = os.getenv("NEXT_PUBLIC_SUPABASE_URL")
    service_role_key = os.getenv("SUPABASE_SERVICE_ROLE_KEY")
    
    if not supabase_url or not service_role_key:
        raise ValueError(
            "Variáveis NEXT_PUBLIC_SUPABASE_URL e SUPABASE_SERVICE_ROLE_KEY são obrigatórias."
        )
    
    return create_client(supabase_url, service_role_key)


def get_supabase_public() -> Client:
    """
    Retorna cliente público do Supabase (browser)
    Usa anon key, respeita RLS
    """
    supabase_url = os.getenv("NEXT_PUBLIC_SUPABASE_URL")
    anon_key = os.getenv("NEXT_PUBLIC_SUPABASE_ANON_KEY")
    
    if not supabase_url or not anon_key:
        raise ValueError(
            "Variáveis NEXT_PUBLIC_SUPABASE_URL e NEXT_PUBLIC_SUPABASE_ANON_KEY são obrigatórias."
        )
    
    return create_client(supabase_url, anon_key)
