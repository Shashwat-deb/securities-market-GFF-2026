from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.db.database import get_db
from app.services.audit_chain import sign_rule

router = APIRouter()

class SignRequest(BaseModel):
    officer_id: int

@router.post("/{rule_id}")
def sign(rule_id: int, req: SignRequest, db: Session = Depends(get_db)):
    try:
        sig = sign_rule(db, rule_id, req.officer_id)
        return sig
    except Exception as e:
        raise HTTPException(400, str(e))
