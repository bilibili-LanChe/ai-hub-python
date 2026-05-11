"""
图像生成路由。
"""
import litellm
from fastapi import APIRouter, Depends

from app.core.auth import verify_internal_key
from app.models.schemas import ImageRequest, ImageResponse

router = APIRouter(prefix="/images", tags=["images"])


@router.post("/generations", response_model=ImageResponse, dependencies=[Depends(verify_internal_key)])
async def generate_image(req: ImageRequest):
    response = await litellm.aimage_generation(
        model=req.model,
        prompt=req.prompt,
        n=req.n,
        size=req.size,
        quality=req.quality,
        response_format=req.response_format,
    )
    return {"created": response.created, "data": [d.model_dump() for d in response.data]}
