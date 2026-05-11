"""
健康检查 —— Java 服务启动时探活用。
"""
from fastapi import APIRouter
from config.providers import MODEL_LIST

router = APIRouter(tags=["health"])


@router.get("/health")
async def health():
    return {
        "status": "ok",
        "available_models": list({m["model_name"] for m in MODEL_LIST}),
    }
