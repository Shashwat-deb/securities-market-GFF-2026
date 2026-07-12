import enum
from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey, Enum, Text, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.database import Base

class CircularStatus(str, enum.Enum):
    ingested = "ingested"
    processed = "processed"

class ObligationStatus(str, enum.Enum):
    pending = "pending"
    accepted = "accepted"
    edited = "edited"
    rejected = "rejected"

class RuleStatus(str, enum.Enum):
    draft = "draft"
    sandboxed = "sandboxed"
    signed = "signed"
    deployed = "deployed"

class Circular(Base):
    __tablename__ = "circulars"
    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, index=True)
    uploaded_at = Column(DateTime, default=datetime.utcnow)
    sha256_hash = Column(String, unique=True, index=True)
    raw_text = Column(Text)
    status = Column(Enum(CircularStatus), default=CircularStatus.ingested)

class Obligation(Base):
    __tablename__ = "obligations"
    id = Column(Integer, primary_key=True, index=True)
    circular_id = Column(Integer, ForeignKey("circulars.id"))
    clause_reference = Column(String)
    source_text = Column(Text)
    ai_plain_english_draft = Column(Text)
    ai_confidence = Column(Float)
    ai_drafted_rule = Column(Text) # JSON string
    status = Column(Enum(ObligationStatus), default=ObligationStatus.pending)
    
class Rule(Base):
    __tablename__ = "rules"
    id = Column(Integer, primary_key=True, index=True)
    obligation_id = Column(Integer, ForeignKey("obligations.id"))
    rule_version = Column(Integer, default=1)
    rule_logic = Column(Text) # JSON string
    status = Column(Enum(RuleStatus), default=RuleStatus.draft)

class SandboxRun(Base):
    __tablename__ = "sandbox_runs"
    id = Column(Integer, primary_key=True, index=True)
    rule_id = Column(Integer, ForeignKey("rules.id"))
    run_at = Column(DateTime, default=datetime.utcnow)
    accounts_evaluated = Column(Integer)
    accounts_flagged = Column(Integer)
    sample_flagged_ids = Column(Text) # JSON list
    diff_summary = Column(Text)

class Signature(Base):
    __tablename__ = "signatures"
    id = Column(Integer, primary_key=True, index=True)
    rule_id = Column(Integer, ForeignKey("rules.id"))
    officer_id = Column(Integer, ForeignKey("officers.id"))
    signed_at = Column(DateTime, default=datetime.utcnow)
    rule_version_signed = Column(Integer)
    previous_log_hash = Column(String)
    this_log_hash = Column(String, unique=True, index=True)

class Officer(Base):
    __tablename__ = "officers"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    role = Column(String)
    email = Column(String, unique=True, index=True)

class Account(Base):
    __tablename__ = "accounts"
    id = Column(Integer, primary_key=True, index=True)
    client_name = Column(String)
    balance = Column(Float)
    last_settlement_date = Column(DateTime)
    opt_in_cycle = Column(Integer) # 30 or 90
    dispute_flag = Column(Boolean, default=False)
