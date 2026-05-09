from loguru import logger
from typing import Dict
from fastapi import WebSocket


class ConnectionManager:
    def __init__(self, redis_instance):
        self.active_connections: Dict[WebSocket, str] = {}
        self.redis = redis_instance

    async def connect(self, websocket: WebSocket, username: str):
        await websocket.accept()
        self.active_connections[websocket] = username

        history = await self.redis.lrange("chat_history", 0, 49)

        for msg in reversed(history):
            await websocket.send_text(msg)

        logger.bind(log_id="system").info(
            f"Новое подключение: {username}. Всего в чате: {len(self.active_connections)}"
        )

    def disconnect(self, websocket: WebSocket):
        username = self.active_connections.pop(websocket, "Неизвестный")
        logger.bind(log_id="system").info(f"Пользователь {username} покинул чат.")

    async def broadcast(self, message: str, sender: WebSocket = None):
        sender_name = self.active_connections.get(sender, "Система")
        full_message = f"{sender_name}: {message}"

        await self.redis.lpush("chat_history", full_message)
        await self.redis.ltrim("chat_history", 0, 49)

        for connection in list(self.active_connections.keys()):
            try:
                await connection.send_text(full_message)
            except Exception as e:
                logger.error(f"Ошибка отправки: {e}")
