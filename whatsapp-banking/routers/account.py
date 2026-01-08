from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, EmailStr
from typing import Optional

from database import get_db, init_db
from models import User, Account
from sqlalchemy.orm import Session
import uuid

router = APIRouter(prefix="/account", tags=["account"])


class AccountCreate(BaseModel):
    first_name: str
    last_name: str
    id_number: str
    phone: str
    email: Optional[EmailStr]


class AccountResponse(BaseModel):
    account_id: str
    status: str


@router.post("/open", response_model=AccountResponse)
async def open_account(payload: AccountCreate, db: Session = Depends(get_db)):
    # Ensure tables exist (dev convenience)
    init_db()

    # Create or get user
    user = db.query(User).filter(User.phone == payload.phone).first()
    if not user:
        user = User(phone=payload.phone)
        db.add(user)
        db.commit()
        db.refresh(user)

    # Create account record
    acct_id = "ACCT" + uuid.uuid4().hex[:10].upper()
    account = Account(account_id=acct_id, owner_id=user.id, balance=0.0)
    db.add(account)
    db.commit()
    db.refresh(account)

    return {"account_id": acct_id, "status": "pending_verification"}


@router.get("/{account_id}")
async def get_account(account_id: str, db: Session = Depends(get_db)):
    acct = db.query(Account).filter(Account.account_id == account_id).first()
    if not acct:
        raise HTTPException(status_code=404, detail="Account not found")
    return {"account_id": acct.account_id, "owner": acct.owner.phone, "balance": acct.balance}
