from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.db.database import get_db
from app.models import models
from app.services.llm_service import validate_rule_action

router = APIRouter()

class VerifyRequest(BaseModel):
    action: str 
    edited_rule_logic: str = None

@router.get("/pending")
def get_pending_obligations(db: Session = Depends(get_db)):
    return db.query(models.Obligation).filter(models.Obligation.status == models.ObligationStatus.pending).all()

@router.post("/{obligation_id}")
def verify_obligation(obligation_id: int, req: VerifyRequest, db: Session = Depends(get_db)):
    obs = db.query(models.Obligation).filter(models.Obligation.id == obligation_id).first()
    if not obs:
        raise HTTPException(404, "Obligation not found")
        
    if req.action == "reject":
        obs.status = models.ObligationStatus.rejected
        db.commit()
        return {"status": "rejected"}
        
    rule_logic = obs.ai_drafted_rule
    if req.action == "edit" and req.edited_rule_logic:
        if not validate_rule_action(req.edited_rule_logic):
            raise HTTPException(400, "Invalid action, must be 'flag'")
        rule_logic = req.edited_rule_logic
        obs.status = models.ObligationStatus.edited
    else:
        obs.status = models.ObligationStatus.accepted
        
    rule = models.Rule(
        obligation_id=obs.id,
        rule_logic=rule_logic
    )
    db.add(rule)
    db.commit()
    db.refresh(rule)
    return {"message": "Verified", "rule_id": rule.id}
