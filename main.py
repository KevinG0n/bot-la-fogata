import sys
from telegram.ext import Application, CommandHandler, MessageHandler, filters
from src.config import get_config, logger
from src.handlers import handle_start, handle_message

# Corrección de encoding para consolas de Windows
if sys.platform.startswith('win'):
    sys.stdout.reconfigure(encoding='utf-8')

def main():
    """Punto de entrada principal para arrancar el bot de automatización."""
    config = get_config()
    if not config:
        logger.critical("No se pudo iniciar el bot debido a configuraciones faltantes.")
        return

    # Inicializar la aplicación con la arquitectura asíncrona de la v20
    app = Application.builder().token(config["TOKEN"]).build()

    # Registro de rutas de eventos (Handlers)
    app.add_handler(CommandHandler("start", handle_start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("==================================================")
    print("🚀 SISTEMA DE AUTOMATIZACIÓN COMERCIAL INICIADO")
    print("🔥 Bot 'La Fogata' ejecutándose en tiempo real...")
    print("==================================================")
    
    # Iniciar polling continuo
    app.run_polling()

if __name__ == "__main__":
    main()