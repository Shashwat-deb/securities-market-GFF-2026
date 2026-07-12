from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.models import models
from app.services.translation_service import translate_text

router = APIRouter()

@router.get("/translate/{obligation_id}")
def get_translated_notice(obligation_id: int, target_lang: str = "hi", db: Session = Depends(get_db)):
    obs = db.query(models.Obligation).filter(models.Obligation.id == obligation_id).first()
    if not obs:
        raise HTTPException(404, "Obligation not found")
        
    translated = translate_text(obs.ai_plain_english_draft, target_lang)
    
    return {
        "original": obs.ai_plain_english_draft,
        "translated": translated,
        "lang": target_lang,
        "isl_template_match": "template_kyc_update_01.mp4" if "kyc" in obs.ai_plain_english_draft.lower() else "template_overdue_settlement_01.mp4"
    }
