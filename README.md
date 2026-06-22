# Asistente Virtual Automatizado para PyMEs — "La Fogata"

Este proyecto es un MVP (Producto Mínimo Viable) de un chatbot conversacional premium para el sector restaurantero, desarrollado en Python. A diferencia de los desarrollos lineales convencionales, este sistema aplica principios de arquitectura modular y control de excepciones robusto, garantizando alta disponibilidad y tolerancia a fallos de red.

## Problema que Resuelve
Los negocios gastronómicos pierden hasta un 40% de conversión digital debido a tiempos de espera lentos en preguntas frecuentes (menú, horarios, ubicación) y errores manuales en la toma de pedidos. Este bot automatiza el 100% de la atención inicial de manera inmediata y corporativa, filtrando además consultas fuera de contexto.

## Características Técnicas de Grado de Producción

*   **Arquitectura Modular (IT/OT Ready):** Separación estricta de responsabilidades. Lógica de negocio, configuración de variables de entorno y controladores de eventos encapsulados en módulos independientes (`src/`).
*   **Base de Datos Desacoplada:** El menú y las reglas de negocio se gestionan dinámicamente mediante un archivo estructurado en JSON (`data/menu.json`), permitiendo actualizaciones en caliente sin alterar el código fuente.
*   **Seguridad y Gestión de Secretos:** Integración con `python-dotenv` para mitigar la fuga de credenciales críticas (Tokens de API) en repositorios públicos.
*   **Procesamiento de Lenguaje y Control de Intenciones:** Algoritmo de lógica difusa con limpieza sintáctica nativa (`string.punctuation`) que prioriza flujos de conversión (Pedidos) y maneja elegantemente entradas erráticas o sin sentido (*Fallback Global*).
*   **Manejo Avanzado de Excepciones:** Encapsulamiento de peticiones asíncronas HTTP con bloques `try-except` detallados para capturar fallos de comunicación con la API de Telegram y registrar métricas mediante `logging` industrial.

## Tecnologías Utilizadas
*   **Lenguaje:** Python 3.10+
*   **Framework Principal:** `python-telegram-bot` (Versión asíncrona v20.x)
*   **Entorno Seguro:** `python-dotenv`
*   **Logs y Auditoría:** Module `logging` nativo

## Instalación y Despliegue Local

1. Clonar el repositorio:
```bash
   git clone [https://github.com/TU_USUARIO/bot_la_fogata.git](https://github.com/TU_USUARIO/bot_la_fogata.git)
   cd bot_la_fogata