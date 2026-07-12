import hashlib
from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.models import models

router = APIRouter()

@router.post("/")
async def upload_circular(file: UploadFile = File(...), db: Session = Depends(get_db)):
    content = await file.read()
    file_hash = hashlib.sha256(content).hexdigest()
    
    existing = db.query(models.Circular).filter(models.Circular.sha256_hash == file_hash).first()
    if existing:
        return {"message": "Circular already ingested", "circular_id": existing.id}
        
    text_content = content.decode('utf-8', errors='ignore')
    
    circular = models.Circular(
        filename=file.filename,
        sha256_hash=file_hash,
        raw_text=text_content
    )
    db.add(circular)
    db.commit()
    db.refresh(circular)
    return {"message": "Circular ingested successfully", "circular_id": circular.id}
