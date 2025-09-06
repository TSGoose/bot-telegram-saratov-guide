import websocket
import json

WEBSOCKET_URL = "ws://localhost:8765/ws"

def on_message(ws, message):
    try:
        data = json.loads(message)
        print(f"\n📩 [Сообщение от {data['chat_id']}]")
        print(f"Вопрос: {data['user_message']}")
        print(f"Ответ:  {data['bot_answer']}\n")
    except Exception:
        print("[CLIENT] Нераспознанное сообщение:", message)

def on_error(ws, error):
    print(f"[CLIENT] Ошибка: {error}")

def on_close(ws, close_status_code, close_msg):
    print("[CLIENT] Соединение закрыто")

def on_open(ws):
    print("[CLIENT] Соединение установлено")
    ws.send(json.dumps({
        "chat_id": "external-user",
        "user_message": "Привет снаружи",
        "bot_answer": "Вот и я!"
    }))

if __name__ == "__main__":
    ws = websocket.WebSocketApp(
        WEBSOCKET_URL,
        on_open=on_open,
        on_message=on_message,
        on_error=on_error,
        on_close=on_close
    )
    ws.run_forever()

