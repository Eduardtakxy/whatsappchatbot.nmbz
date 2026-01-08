from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict

from auth_utils import create_access_token

router = APIRouter(prefix="/auth", tags=["auth"])


class LoginRequest(BaseModel):
    phone: str
    pin: str


class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


# In-memory OTP store for stub (DO NOT USE in production)
_otp_store: Dict[str, str] = {}


@router.post("/login", response_model=LoginResponse)
async def login(req: LoginRequest):
    # TODO: validate PIN against core customer store and issue JWT
    # For scaffold: accept any PIN and return a signed JWT with `sub` set to phone
    token = create_access_token({"sub": req.phone})
    return {"access_token": token}


class OTPRequest(BaseModel):
    phone: str


@router.post("/otp/send")
async def send_otp(req: OTPRequest):
    # TODO: integrate with SMS gateway
    _otp_store[req.phone] = "123456"
    return {"status": "sent"}


class OTPVerify(BaseModel):
    phone: str
    otp: str


@router.post("/otp/verify")
async def verify_otp(req: OTPVerify):
    expected = _otp_store.get(req.phone)
    if not expected or req.otp != expected:
        raise HTTPException(status_code=400, detail="Invalid OTP")
    return {"status": "verified"}
