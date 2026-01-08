from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional

from auth_utils import get_current_user

router = APIRouter(prefix="/transfer", tags=["transfer"])

class TransferRequest(BaseModel):
    from_account: str
    to_account: str
    amount: float
    currency: Optional[str] = "ZWD"
    narrative: Optional[str] = None

class TransferResponse(BaseModel):
    transaction_id: str
    status: str

@router.post("/internal", response_model=TransferResponse)
async def internal_transfer(req: TransferRequest, current_user: dict = Depends(get_current_user)):
    # TODO: enforce selfie + OTP verification, validate accounts, call core banking
    # Placeholder response - authenticated
    return {"transaction_id": "TXN-0001", "status": "pending_verification"}

@router.post("/rtgs", response_model=TransferResponse)
async def rtgs_transfer(req: TransferRequest, current_user: dict = Depends(get_current_user)):
    # TODO: RTGS flow, beneficiary bank/branch selection, submission to RTGS gateway
    return {"transaction_id": "RTGS-0001", "status": "submitted"}
