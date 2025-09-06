import websocket
import threading
import time

WEBSOCKET_URL = "ws://websocket:8000/ws"

def on_message(ws, message):
    print(f"[WebSocket Listener] Получено сообщение: {message}")

def on_error(ws, error):
    print(f"[WebSocket Listener] Ошибка: {error}")

def on_close(ws, close_status_code, close_msg):
    print(f"[WebSocket Listener] Соединение закрыто")

def on_open(ws):
    print("[WebSocket Listener] Подключено к WebSocket")

def run():
    while True:
        try:
            ws = websocket.WebSocketApp(
                WEBSOCKET_URL,
                on_open=on_open,
                on_message=on_message,
                on_error=on_error,
                on_close=on_close
            )
            ws.run_forever()
        except Exception as e:
            print(f"[WebSocket Listener] Ошибка соединения: {e}")
        time.sleep(5)  # Пауза перед переподключением

if __name__ == "__main__":
    run()

