from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.models import models

router = APIRouter()

@router.post("/{rule_id}")
def deploy_rule(rule_id: int, db: Session = Depends(get_db)):
    rule = db.query(models.Rule).filter(models.Rule.id == rule_id).first()
    if not rule:
        raise HTTPException(404, "Rule not found")
        
    if rule.status != models.RuleStatus.signed:
        raise HTTPException(400, "Rule must be signed before deployment")
        
    sig = db.query(models.Signature).filter(
        models.Signature.rule_id == rule.id,
        models.Signature.rule_version_signed == rule.rule_version
    ).first()
    
    if not sig:
        raise HTTPException(400, "No valid signature for current rule version")
        
    rule.status = models.RuleStatus.deployed
    db.commit()
    return {"message": "Rule deployed to production (flag-only)"}
