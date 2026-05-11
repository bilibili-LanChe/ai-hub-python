"""
请求 / 响应 Schema —— 对齐 OpenAI 格式，Java 服务直接透传即可。
"""
from typing import Literal, Any
from pydantic import BaseModel, Field


class Message(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: str


class ChatRequest(BaseModel):
    model: str = Field(..., description="模型名，如 gpt-4o / deepseek-chat / doubao-pro")
    messages: list[Message]
    stream: bool = False
    temperature: float | None = None
    max_tokens: int | None = None
    top_p: float | None = None
    extra_params: dict[str, Any] = Field(default_factory=dict, description="透传给模型的额外参数")


class ImageRequest(BaseModel):
    model: str = Field(default="dall-e-3")
    prompt: str
    n: int = 1
    size: Literal["256x256", "512x512", "1024x1024", "1792x1024", "1024x1792"] = "1024x1024"
    quality: Literal["standard", "hd"] = "standard"
    response_format: Literal["url", "b64_json"] = "url"


class ImageResponse(BaseModel):
    created: int
    data: list[dict[str, Any]]
