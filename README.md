Проект включает:

* 🤖 Telegram-бот
* 🔌 WebSocket-сервер
* 🧪 WebSocket-клиент (слушатель)
* 🧪 Сервис для связи с chat gpt
* 🧪 API-заглушку, возвращающую тестовый ответ

Все сервисы запускаются через `docker-compose`.

---

## 📁 Структура

```
telegram_ws_bot/
├── bot/            # Telegram-бот
├── websocket/      # WebSocket-сервер (FastAPI)
├── ws_listener/    # WebSocket-клиент-слушатель
├── mockapi/        # Заглушка API (FastAPI)
├── guide/          # Сервис для связи с chat gpt
├── docker-compose.yml
├── .gitignore
└── README.md
```

---

## 🚀 Быстрый старт

### 1. Настрой переменные окружения

В файле `bot/.env` укажи:

```env
TELEGRAM_TOKEN=your_telegram_bot_token
API_URL=http://mockapi:7000
WEBSOCKET_URL=ws://websocket:8000/ws
```

Можно использовать 
```bash
cp ./bot/.env_example ./bot/.env
```
и поменять только TELEGRAM_TOKEN.

> Бот отправляет сообщение в `API_URL` и результат в `WEBSOCKET_URL`.

---

### 2. Запуск

```bash
docker-compose up --build
```

---

## 🔧 Сервисы

### 🤖 `bot/`

* Telegram-бот на `python-telegram-bot`
* Принимает сообщения → отправляет на API → пересылает ответ в WebSocket

### 🔌 `websocket/`

* WebSocket-сервер на `FastAPI`
* Принимает сообщения от бота и выводит их в консоль

### 🧪 `ws_listener/`

* Тестовый WebSocket-клиент
* Подключается к `websocket/` и отображает все входящие сообщения

### 🧪 `mockapi/`

* API-заглушка на `FastAPI`
* Возвращает фейковый `answer` на POST-запрос

---

## 🧪 Тест

Можно протестировать заглушку напрямую:

```bash
curl -X POST http://localhost:7000 \
  -H "Content-Type: application/json" \
  -d '{"text": "привет", "service": "guide", "source": "тг", "chat_id": "123"}'
```

---

## 📦 Требования

* Docker
* Docker Compose

---

## 🔒 Безопасность

Не загружай `.env` в репозиторий — он исключён через `.gitignore`.

