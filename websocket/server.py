from fastapi import FastAPI, WebSocket, WebSocketDisconnect
import json

app = FastAPI()

# Множество подключённых клиентов
clients = set()

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    clients.add(websocket)
    print("[SERVER] Клиент подключен. Всего:", len(clients))

    try:
        while True:
            # Получаем текстовое сообщение от клиента
            data = await websocket.receive_text()
            print("[SERVER] Получено сообщение:", data)

            # Рассылаем его всем клиентам
            disconnected = set()
            for client in clients:
                try:
                    await client.send_text(data)
                except Exception:
                    disconnected.add(client)

            # Удаляем отвалившиеся соединения
            clients.difference_update(disconnected)

    except WebSocketDisconnect:
        print("[SERVER] Клиент отключился")
    except Exception as e:
        print("[SERVER] Ошибка:", e)
    finally:
        if websocket in clients:
            clients.remove(websocket)
            print("[SERVER] Клиент удалён. Осталось:", len(clients))

