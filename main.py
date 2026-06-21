import logging
from supabase_client import buscar_contatos
from zapi_client import enviar_mensagem

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

logger = logging.getLogger(__name__)


def main():
    logger.info("Iniciando envio de mensagens...")

    try:
        contatos = buscar_contatos(limite=3)
    except Exception as e:
        logger.error(f"Não foi possível buscar os contatos: {e}")
        return

    if not contatos:
        logger.warning("Nenhum contato para enviar mensagem. Encerrando.")
        return

    sucesso = 0
    falha = 0

    for contato in contatos:
        nome = contato.get("nome")
        telefone = contato.get("telefone")

        if not nome or not telefone:
            logger.warning(f"Contato com dados incompletos, pulando: {contato}")
            falha += 1
            continue

        mensagem = f"Olá, {nome} tudo bem com você?"
        enviado = enviar_mensagem(telefone, mensagem)

        sucesso += 1 if enviado else 0
        falha += 0 if enviado else 1

    logger.info(f"Concluído. {sucesso} mensagem(ns) enviada(s), {falha} falha(s).")


if __name__ == "__main__":
    main()