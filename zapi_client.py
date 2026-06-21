import os
import logging
import requests
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)

ZAPI_INSTANCE_ID = os.getenv("ZAPI_INSTANCE_ID")
ZAPI_TOKEN = os.getenv("ZAPI_TOKEN")
ZAPI_CLIENT_TOKEN = os.getenv("ZAPI_CLIENT_TOKEN")

ZAPI_BASE_URL = "https://api.z-api.io"


def enviar_mensagem(telefone: str, mensagem: str) -> bool:
    """Envia mensagem de texto via Z-API. Retorna True se aceito pela API, False se falhou."""
    if not ZAPI_INSTANCE_ID or not ZAPI_TOKEN or not ZAPI_CLIENT_TOKEN:
        raise ValueError("ZAPI_INSTANCE_ID, ZAPI_TOKEN e ZAPI_CLIENT_TOKEN precisam estar definidos no .env")

    url = f"{ZAPI_BASE_URL}/instances/{ZAPI_INSTANCE_ID}/token/{ZAPI_TOKEN}/send-text"
    payload = {
        "phone": telefone,
        "message": mensagem
    }
    headers = {
        "Client-Token": ZAPI_CLIENT_TOKEN
    }

    try:
        response = requests.post(url, json=payload, headers=headers, timeout=10)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        detalhe = response.text if "response" in locals() else str(e)
        logger.error(f"Erro ao enviar mensagem para {telefone}: {detalhe}")
        return False

    logger.info(f"Mensagem enviada com sucesso para {telefone}.")
    return True