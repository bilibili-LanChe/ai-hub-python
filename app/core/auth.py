"""
内部鉴权 —— Java 服务调用时在 Header 带 X-Internal-Key。
"""
import os
from fastapi import Header, HTTPException, status

INTERNAL_API_KEY = os.getenv("INTERNAL_API_KEY", "change-me-internal-key")


async def verify_internal_key(x_internal_key: str = Header(..., alias="X-Internal-Key")):
    if x_internal_key != INTERNAL_API_KEY:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid internal key")
