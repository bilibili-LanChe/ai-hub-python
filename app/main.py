"""
ai-hub Python AI 服务入口。
"""
import os
from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI
from app.routers import chat, image, health

app = FastAPI(
    title="AI Hub - Model Gateway",
    description="内部 AI 模型调用服务，供 Java Web 服务调用",
    version="1.0.0",
    # 生产环境关闭 docs
    docs_url="/docs" if os.getenv("ENV", "dev") == "dev" else None,
    redoc_url=None,
)

app.include_router(health.router)
app.include_router(chat.router,  prefix="/v1")
app.include_router(image.router, prefix="/v1")
