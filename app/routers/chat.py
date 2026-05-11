"""
对话路由 —— 支持普通响应和流式 SSE。
"""
import json
from typing import AsyncIterator

from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse

from app.core.auth import verify_internal_key
from app.core.router import llm_router
from app.models.schemas import ChatRequest

router = APIRouter(prefix="/chat", tags=["chat"])


def _build_params(req: ChatRequest) -> dict:
    params = {
        "model":    req.model,
        "messages": [m.model_dump() for m in req.messages],
        "stream":   req.stream,
        **req.extra_params,
    }
    if req.temperature is not None:
        params["temperature"] = req.temperature
    if req.max_tokens is not None:
        params["max_tokens"] = req.max_tokens
    if req.top_p is not None:
        params["top_p"] = req.top_p
    return params


async def _stream_generator(req: ChatRequest) -> AsyncIterator[str]:
    """将 LiteLLM 流式块转换为 SSE 格式。"""
    params = _build_params(req)
    async for chunk in await llm_router.acompletion(**params):
        delta = chunk.choices[0].delta
        if delta.content:
            data = json.dumps({"content": delta.content}, ensure_ascii=False)
            yield f"data: {data}\n\n"
    yield "data: [DONE]\n\n"


@router.post("/completions", dependencies=[Depends(verify_internal_key)])
async def chat_completions(req: ChatRequest):
    if req.stream:
        return StreamingResponse(
            _stream_generator(req),
            media_type="text/event-stream",
            headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
        )

    params = _build_params(req)
    response = await llm_router.acompletion(**params)
    return {
        "id":      response.id,
        "model":   response.model,
        "choices": [
            {
                "index":   c.index,
                "message": {"role": c.message.role, "content": c.message.content},
                "finish_reason": c.finish_reason,
            }
            for c in response.choices
        ],
        "usage": response.usage.model_dump() if response.usage else None,
    }
