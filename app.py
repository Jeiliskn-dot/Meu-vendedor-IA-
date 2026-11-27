
import os
from flask import Flask, request

app = Flask(__name__)

VERIFY_TOKEN = os.environ.get("VERIFY_TOKEN", "")

@app.route("/", methods=["GET"])
def home():
    return "Nosso Vendedor IA está preparado!"

@app.route("/webhook", methods=["GET"])
def verify():
    mode = request.args.get("hub.mode")
    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")

    if mode == "subscribe" and token == VERIFY_TOKEN:
        return challenge, 200

    return "Verificação recusada", 403

@app.route("/webhook", methods=["POST"])
def receive():
    data = request.get_json(silent=True) or {}
    print("Mensagem recebida:", data)
    return "OK", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
