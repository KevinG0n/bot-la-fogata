from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ContextTypes
from telegram.error import TelegramError
from src.config import logger
from src.bot_logic import generar_respuesta

def teclado_principal():
    botones = [
        ["🍽️ Ver Menú", "⏰ Horarios"],
        ["📍 Ubicación", "📞 Contacto"],
        ["🛒 Pedidos"]
    ]
    return ReplyKeyboardMarkup(botones, resize_keyboard=True)

async def handle_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Maneja el comando inicial /start."""
    nombre = update.effective_user.first_name
    await update.message.reply_text(
        f"¡Hola {nombre}! 👋 Bienvenido a *La Fogata* 🔥\n\n"
        "El sabor de México en cada platillo.\n\n"
        "Usa los botones de abajo o escríbeme lo que necesitas 👇",
        parse_mode="Markdown",
        reply_markup=teclado_principal()
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Captura los mensajes de texto del usuario y responde controlando excepciones."""
    texto_usuario = update.message.text
    
    # Mapeo estricto para limpiar los emojis de tus botones antes de procesar
    mapeo_botones = {
        "🍽️ Ver Menú": "menú",
        "⏰ Horarios": "horarios",
        "📍 Ubicación": "ubicación",
        "📞 Contacto": "contacto",
        "🛒 Pedidos": "pedido"
    }
    
    texto_a_procesar = mapeo_botones.get(texto_usuario, texto_usuario)

    try:
        respuesta = generar_respuesta(texto_a_procesar)
        await update.message.reply_text(
            respuesta, 
            parse_mode="Markdown", 
            reply_markup=teclado_principal()
        )
    except TelegramError as e:
        logger.error(f"Error de red/comunicación con Telegram: {e}")