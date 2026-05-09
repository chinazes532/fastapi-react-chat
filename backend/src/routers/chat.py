from typing import Annotated

from fastapi import APIRouter, WebSocket, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from redis import asyncio as aioredis

from backend.src.auth import get_current_user
from backend.src.db.database import get_db
from starlette.websockets import WebSocketDisconnect
from backend.src.utils.socket_conntection import ConnectionManager

from backend.config import config

router = APIRouter()
redis_client = aioredis.from_url(config.redis.redis_url, decode_responses=True)
manager = ConnectionManager(redis_client)


@router.websocket("/ws/{token}")
async def websocket_endpoint(
        websocket: WebSocket,
        token: str,
        db: Annotated[AsyncSession, Depends(get_db)]
):
    try:
        user = await get_current_user(token, db)
    except Exception:
        await websocket.close(code=1008)
        return

    await manager.connect(websocket, user.username)
    await manager.broadcast(f"присоединился к чату!")

    try:
        while True:
            data = await websocket.receive_text()
            await manager.broadcast(data, sender=websocket)
    except WebSocketDisconnect:
        manager.disconnect(websocket)
        await manager.broadcast(f"покинул чат")