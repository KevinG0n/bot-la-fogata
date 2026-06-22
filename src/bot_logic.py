import json
import os
import string
from src.config import logger

# Rutas dinámicas para evitar fallos de sistema operativo
DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
MENU_FILE = os.path.join(DATA_DIR, 'menu.json')

HORARIOS = "⏰ *Lunes a Viernes:* 1:00 PM – 10:00 PM\n*Sábado y Domingo:* 12:00 PM – 11:00 PM"
UBICACION = "📍 *Av. Insurgentes Sur 1234*, Col. Del Valle, CDMX"
TELEFONO = "📞 *55 1234 5678*"

def cargar_menu():
    """Carga el archivo JSON del menú manejando excepciones de archivo."""
    try:
        with open(MENU_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError) as e:
        logger.error(f"Error al cargar base de datos del menú: {e}")
        return {}

MENU = cargar_menu()

def limpiar_texto(texto):
    """Normaliza el texto del usuario quitando puntuación y pasándolo a minúsculas."""
    texto = texto.lower().strip()
    return texto.translate(str.maketrans('', '', string.punctuation))

def detectar_intencion(texto):
    """Mapea el texto del usuario a intenciones de negocio concretas con prioridades correctas."""
    texto_limpio = limpiar_texto(texto)

    # Listas de palabras clave optimizadas
    keywords = {
        # Agregamos las categorías del JSON para que muestre el menú si el usuario las teclea
        "menu": ["menú", "menu", "carta", "platillos", "comida", "comer", "ver menú", "entradas", "platos fuertes", "postres", "bebidas"],
        "horario": ["hora", "horario", "abren", "cierran", "cuando", "cuándo", "abierto"],
        "ubicacion": ["donde", "dónde", "ubicacion", "ubicación", "dirección", "direccion", "lugar"],
        "contacto": ["teléfono", "telefono", "contacto", "llamar", "whatsapp", "número", "numero"],
        "pedido": ["pedir", "ordenar", "quiero", "me das", "dame", "llevar", "para llevar"]
    }

    # PRIORIDAD 1: Si el usuario tiene la intención explícita de PEDIR, esta regla manda
    if any(p in texto_limpio for p in keywords["pedido"]):
        return "pedido"

    # PRIORIDAD 2: Buscar coincidencias con los nombres específicos de los platillos
    for categoria, platillos in MENU.items():
        for nombre in platillos.keys():
            if limpiar_texto(nombre) in texto_limpio:
                return f"buscar_platillo:{nombre}"

    # PRIORIDAD 3: Buscar el resto de las intenciones generales por palabras clave
    for intencion, palabras in keywords.items():
        if any(p in texto_limpio for p in palabras):
            return intencion

    # Fallback global
    return "fuera_de_contexto"
def generar_respuesta(texto):
    """Genera plantillas de respuestas formateadas en Markdown basadas en la intención."""
    intencion = detectar_intencion(texto)

    if intencion.startswith("buscar_platillo:"):
        nombre_p = intencion.split(":")[1]
        for cat, platillos in MENU.items():
            if nombre_p in platillos:
                datos = platillos[nombre_p]
                return (f"🍴 *{nombre_p}*\n\n"
                        f"📝 {datos['descripcion']}\n"
                        f"💰 Precio: ${datos['precio']} MXN\n"
                        f"⚠️ Alérgenos: {datos['alergenos']}\n\n"
                        f"¿Te lo anoto? Escribe *pedir* + el nombre del platillo 😊")

    respuestas = {
        "menu": "🍽️ *Menú de La Fogata* 🔥\n\n" + "\n".join(
            f"*{cat.replace('_', ' ').title()}:*\n" + "\n".join(f"  • {n} — ${d['precio']} MXN" for n, d in pts.items())
            for cat, pts in MENU.items()
        ) + "\n\nEscríbeme el nombre de cualquier platillo para saber más 👇",
        
        "horario": f"⏰ *Horarios de La Fogata*\n\n{HORARIOS}\n\n¡Te esperamos! 🔥",
        
        "ubicacion": f"📍 *¿Dónde estamos?*\n\n{UBICACION}\n\nEstamos en el corazón de Del Valle, a 2 cuadras del metro Insurgentes 🚇",
        
        "contacto": f"📞 *Contáctanos*\n\nTeléfono: {TELEFONO}\nWhatsApp: {TELEFONO}\n\nHorario de atención:\n{HORARIOS}",
        
        "pedido": f"🛒 *¿Quieres hacer un pedido?*\n\nPara ordenar llámanos al 📞 {TELEFONO}\no escríbenos por WhatsApp al mismo número.\n\nTambién puedes venir directamente a:\n{UBICACION}\n\n¡Con gusto te atendemos! 🔥",
        
        # EL FILTRO SOLICITADO: Bloquea preguntas sin sentido de forma elegante
        "fuera_de_contexto": ("Disculpa, no cuento con esa información en este momento. 😅\n\n"
                              "Como asistente de *La Fogata*, puedo ayudarte con temas del restaurante. Prueba consultando:\n"
                              "• Nuestro *Menú* o un platillo específico.\n"
                              "• Nuestros *Horarios* y *Ubicación*.\n"
                              "• Cómo realizar un *Pedido*.")
    }

    return respuestas.get(intencion, respuestas["fuera_de_contexto"])