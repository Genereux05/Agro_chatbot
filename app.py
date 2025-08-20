from flask import Flask, request
import requests
from twilio.twiml.messaging_response import MessagingResponse
import os

app = Flask(__name__)

# Clés API (mettre en variables d’environnement après)
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

@app.route("/whatsapp", methods=["POST"])
def whatsapp_webhook():
    # Message reçu depuis WhatsApp
    incoming_msg = request.values.get("Body", "").strip()
    
    # Préparer la requête à Groq (LLaMA)
    groq_url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": "llama3-70b-8192",  # ou ton modèle disponible
        "messages": [
            {"role": "system", "content": "Tu es RichinnovBot un expert agronome spécialisé en jardinage. Donne des conseils pratiques et simples et si l'utilisateur veux en savoir plus qu'il contacte le 0143391008 ou le tchiakpegenereux05@gmail.com"},
            {"role": "user", "content": incoming_msg}
        ],
        "temperature": 0.7
    }

    response = requests.post(groq_url, headers=headers, json=payload)
    data = response.json()
    
    # Extraire la réponse du modèle
    ai_reply = data["choices"][0]["message"]["content"]

    # Envoyer la réponse à WhatsApp via Twilio
    resp = MessagingResponse()
    resp.message(ai_reply)
    return str(resp)

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
