from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional

from selfie_provider import default_provider

router = APIRouter(prefix="/selfie", tags=["selfie"])


class SelfieUpload(BaseModel):
    # For scaffold, accept a base64-encoded image or an image URL
    image_b64: Optional[str] = None
    image_url: Optional[str] = None


class SelfieResponse(BaseModel):
    verified: bool
    confidence: float


@router.post("/verify", response_model=SelfieResponse)
async def verify_selfie(payload: SelfieUpload, provider=Depends(lambda: default_provider)):
    # Use the configured provider (stub by default)
    if not payload.image_b64 and not payload.image_url:
        raise HTTPException(status_code=400, detail="No image provided")
    result = provider.verify(image_b64=payload.image_b64, image_url=payload.image_url)
    return {"verified": result.get("verified", False), "confidence": result.get("confidence", 0.0)}
