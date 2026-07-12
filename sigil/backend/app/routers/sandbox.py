from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.services.sandbox_engine import run_rule

router = APIRouter()

@router.post("/{rule_id}")
def execute_sandbox(rule_id: int, db: Session = Depends(get_db)):
    try:
        run = run_rule(db, rule_id)
        return run
    except Exception as e:
        raise HTTPException(400, str(e))
