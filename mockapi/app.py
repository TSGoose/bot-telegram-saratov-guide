from fastapi import FastAPI, Request
from pydantic import BaseModel
import uvicorn

app = FastAPI()

class Message(BaseModel):
    text: str
    service: str
    source: str
    chat_id: str

@app.post("/")
async def respond(message: Message):
    print(f"Получено сообщение от чата {message.chat_id}: {message.text}")
    return {
        "answer": f"Тестовый ответ на: '{message.text}'"
    }

if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=7000)

