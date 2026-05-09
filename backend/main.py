from uuid import uuid4
from loguru import logger

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from backend.src.routers import users, chat


logger.add(
    "backend/logs/info/info.log",
    format="Log: [{extra[log_id]}:{time} - {level} - {message}]",
    level="INFO",
    enqueue=True,
)

logger.add(
    "backend/logs/error/error.log",
    format="Log: [{extra[log_id]}:{time} - {level} - {message}]",
    level="ERROR",
    enqueue=True,
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    with logger.contextualize(log_id="system"):
        logger.info("App is enable")
        yield
        logger.info("App is disable")


app = FastAPI(
    lifespan=lifespan,
    title="API для чата",
    version="0.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)

app.include_router(users.router)
app.include_router(chat.router)

@app.middleware("http")
async def log_middleware(request: Request, call_next):
    log_id = str(uuid4())
    with logger.contextualize(log_id=log_id):
        try:
            response = await call_next(request)
            if response.status_code in [401, 402, 403, 404]:
                logger.error(f"Request to {request.url.path} failed")
            else:
                logger.info('Successfully accessed ' + request.url.path)
        except Exception as ex:
            logger.error(f"Request to {request.url.path} failed: {ex}")
            response = JSONResponse(content={"success": False}, status_code=500)
        return response


@app.get("/")
async def root() -> dict:
    return {
        "message": "App is enable",
        "success": True
    }