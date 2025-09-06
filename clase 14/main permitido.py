from fastapi import FastAPI, Request
import requests
import json
from typing import Dict, Any

app = FastAPI()

# Configuración del bot
BOT_TOKEN = "MI-TOKEN"  # Obtenido de @BotFather
WEBHOOK_URL = "https://tu-dominio.com/webhook"  # Tu URL pública

# URL base de la API de Telegram
BOT_TOKEN = "MI-TOKEN"
TELEGRAM_API_URL = f"https://api.telegram.org/bot{BOT_TOKEN}"

def send_message(chat_id: int, text: str):
    """Envía un mensaje a través de la API de Telegram"""
    url = f"{https://web.telegram.org/k/#@BotMother_prueba_bot}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": text,
        "parse_mode": "HTML"
    }
    response = requests.post(url, json=payload)
    return response.json()

def process_message(message: Dict[str, Any]):
    """Procesa los mensajes recibidos"""
    chat_id = message["chat"]["id"]
    user_text = message.get("text", "")
    
    # Lógica de tu bot aquí
    if user_text.lower() == "/start":
        response_text = "¡Hola! Soy tu bot. ¿En qué puedo ayudarte?"
    elif user_text.lower() == "/help":
        response_text = """
Comandos disponibles:
/start - Iniciar el bot
/help - Ver esta ayuda
/info - Información del bot
        """
    elif user_text.lower() == "/info":
        response_text = "Bot creado con Python y FastAPI 🤖"
    else:
        response_text = f"Recibí tu mensaje: '{user_text}'"
    
    send_message(chat_id, response_text)

@app.post("/webhook")
async def webhook(request: Request):
    """Endpoint que recibe los mensajes de Telegram"""
    try:
        data = await request.json()
        
        # Si hay un mensaje de texto
        if "message" in data:
            message = data["message"]
            process_message(message)
        
        return {"status": "ok"}
    
    except Exception as e:
        print(f"Error procesando webhook: {e}")
        return {"status": "error"}

@app.get("/")
async def root():
    """Endpoint para verificar que el servidor está funcionando"""
    return {"message": "Bot de Telegram funcionando correctamente"}

@app.get("/set-webhook")
async def set_webhook():
    """Configura el webhook en Telegram"""
    url = f"{TELEGRAM_API_URL}/setWebhook"
    payload = {"url": WEBHOOK_URL}
    response = requests.post(url, json=payload)
    return response.json()

@app.get("/webhook-info")
async def webhook_info():
    """Obtiene información del webhook actual"""
    url = f"{TELEGRAM_API_URL}/getWebhookInfo"
    response = requests.get(url)
    return response.json()

if __name__ == "__main__":
    import uvicorn
    # Para desarrollo local (usar ngrok o similar para webhook)
    uvicorn.run(app, host="0.0.0.0", port=8000)