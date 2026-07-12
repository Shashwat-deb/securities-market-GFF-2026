import hashlib
from sqlalchemy.orm import Session
from app.models import models
from datetime import datetime

def sign_rule(db: Session, rule_id: int, officer_id: int):
    rule = db.query(models.Rule).filter(models.Rule.id == rule_id).first()
    if not rule:
        raise ValueError("Rule not found")
    
    last_sig = db.query(models.Signature).order_by(models.Signature.id.desc()).first()
    prev_hash = last_sig.this_log_hash if last_sig else "GENESIS"
    
    timestamp = datetime.utcnow().isoformat()
    raw = f"{prev_hash}{officer_id}{rule.id}{rule.rule_version}{timestamp}"
    this_hash = hashlib.sha256(raw.encode('utf-8')).hexdigest()
    
    sig = models.Signature(
        rule_id=rule.id,
        officer_id=officer_id,
        rule_version_signed=rule.rule_version,
        previous_log_hash=prev_hash,
        this_log_hash=this_hash,
        signed_at=datetime.utcnow()
    )
    db.add(sig)
    
    rule.status = models.RuleStatus.signed
    
    db.commit()
    db.refresh(sig)
    return sig
