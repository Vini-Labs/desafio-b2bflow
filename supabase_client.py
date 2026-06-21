import os
import logging
from supabase import create_client, Client
from dotenv import load_dotenv
load_dotenv()

logger = logging.getLogger(__name__)

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")


def get_supabase_client() -> Client:
    if not SUPABASE_URL or not SUPABASE_KEY:
        raise ValueError("SUPABASE_URL e SUPABASE_KEY precisam estar definidos no .env")
    return create_client(SUPABASE_URL, SUPABASE_KEY)


def buscar_contatos(limite: int = 3) -> list[dict]:
    """Busca até `limite` contatos na tabela `contatos`. Retorna lista de dicts com nome e telefone."""
    client = get_supabase_client()

    try:
        response = client.table("contatos").select("nome, telefone").limit(limite).execute()
    except Exception as e:
        logger.error(f"Erro ao buscar contatos no Supabase: {e}")
        raise

    contatos = response.data

    if not contatos:
        logger.warning("Nenhum contato encontrado na tabela 'contatos'.")
    else:
        logger.info(f"{len(contatos)} contato(s) encontrado(s).")

    return contatos