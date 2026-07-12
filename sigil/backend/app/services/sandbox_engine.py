import json
from sqlalchemy.orm import Session
from app.models import models
from datetime import datetime

def run_rule(db: Session, rule_id: int):
    rule = db.query(models.Rule).filter(models.Rule.id == rule_id).first()
    if not rule:
        raise ValueError("Rule not found")
    
    try:
        logic = json.loads(rule.rule_logic)
    except:
        raise ValueError("Invalid rule logic JSON")
    
    condition = logic.get("condition", "")
    
    accounts = db.query(models.Account).all()
    evaluated = len(accounts)
    flagged = []
    
    now = datetime.utcnow()
    
    for acc in accounts:
        is_flagged = False
        if "opt_in_cycle" in condition:
            days_since = (now - acc.last_settlement_date).days
            if days_since > acc.opt_in_cycle:
                if "dispute_flag == false" in condition:
                    if not acc.dispute_flag:
                        is_flagged = True
                else:
                    is_flagged = True
        
        if is_flagged:
            flagged.append(acc.id)
            
    run = models.SandboxRun(
        rule_id=rule.id,
        accounts_evaluated=evaluated,
        accounts_flagged=len(flagged),
        sample_flagged_ids=json.dumps(flagged[:10]),
        diff_summary="Executed condition: " + condition
    )
    db.add(run)
    db.commit()
    db.refresh(run)
    return run
