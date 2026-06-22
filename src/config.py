import os
import logging
from dotenv import load_dotenv

# Configuración del sistema de registros (Logging) industrial
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger("FogataBot")

# Cargar el archivo .env
load_dotenv()

def get_config():
    """Lee y valida de forma segura las variables de entorno."""
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        logger.error("ERROR CRÍTICO: Falta la variable TELEGRAM_BOT_TOKEN en el archivo .env")
        return None
    return {"TOKEN": token}