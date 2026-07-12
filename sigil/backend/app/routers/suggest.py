from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.models import models
from app.services.llm_service import generate_mock_obligations, validate_rule_action
import json

router = APIRouter()

@router.post("/{circular_id}")
def run_suggest(circular_id: int, db: Session = Depends(get_db)):
    circular = db.query(models.Circular).filter(models.Circular.id == circular_id).first()
    if not circular:
        raise HTTPException(status_code=404, detail="Circular not found")
        
    obligations_data = generate_mock_obligations(circular.raw_text)
    
    created_obligations = []
    for item in obligations_data:
        rule_logic_str = json.dumps(item["proposed_rule"])
        
        if not validate_rule_action(rule_logic_str):
            continue
            
        obs = models.Obligation(
            circular_id=circular.id,
            clause_reference=item["clause_reference"],
            source_text=item["source_text"],
            ai_plain_english_draft=item["plain_english_draft"],
            ai_confidence=item["confidence"],
            ai_drafted_rule=rule_logic_str
        )
        db.add(obs)
        created_obligations.append(obs)
        
    circular.status = models.CircularStatus.processed
    db.commit()
    return {"message": "Suggestions generated", "count": len(created_obligations)}
