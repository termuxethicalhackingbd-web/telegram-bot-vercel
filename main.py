import os
from fastapi import FastAPI, Request
import requests
from dotenv import load_dotenv

load_dotenv()  # local dev only
BOT_TOKEN = os.getenv("BOT_TOKEN")
TELEGRAM_API_URL = f"https://api.telegram.org/bot{BOT_TOKEN}"

app = FastAPI()

def create_buttons(buttons):
    return {"inline_keyboard": [[{"text": text, "callback_data": callback}] for text, callback in buttons]}

@app.post("/")
async def webhook(req: Request):
    data = await req.json()

    if "message" in data:
        chat_id = data["message"]["chat"]["id"]
        text = data["message"].get("text", "")

        if text == "/start":
            msg = "Welcome! I am your Telegram bot."
            buttons = create_buttons([("Help", "help"), ("About", "about")])
            requests.post(f"{TELEGRAM_API_URL}/sendMessage", json={"chat_id": chat_id, "text": msg, "reply_markup": buttons})
        elif text == "/help":
            requests.post(f"{TELEGRAM_API_URL}/sendMessage", json={"chat_id": chat_id, "text": "Send any message to echo. Use /start for buttons."})
        elif text == "/about":
            requests.post(f"{TELEGRAM_API_URL}/sendMessage", json={"chat_id": chat_id, "text": "Bot built with FastAPI + Vercel."})
        else:
            requests.post(f"{TELEGRAM_API_URL}/sendMessage", json={"chat_id": chat_id, "text": f"Echo: {text}"})

    if "callback_query" in data:
        chat_id = data["callback_query"]["message"]["chat"]["id"]
        callback_data = data["callback_query"]["data"]
        if callback_data == "help":
            msg = "This is the help section."
        elif callback_data == "about":
            msg = "Advanced Telegram bot built with FastAPI + Vercel."
        else:
            msg = "Unknown action."
        requests.post(f"{TELEGRAM_API_URL}/sendMessage", json={"chat_id": chat_id, "text": msg})

    return {"ok": True}

@app.get("/")
async def root():
    return {"message": "Bot is running!"}