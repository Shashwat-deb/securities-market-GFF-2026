import random
from datetime import datetime, timedelta
from app.db.database import engine, Base, SessionLocal
from app.models import models
from sqlalchemy import text

def init_db():
    Base.metadata.create_all(bind=engine)
    
    with engine.connect() as con:
        con.execute(text("""
        CREATE TRIGGER IF NOT EXISTS prevent_signatures_update 
        BEFORE UPDATE ON signatures 
        BEGIN SELECT RAISE(ABORT, 'update not allowed'); END;
        """))
        con.execute(text("""
        CREATE TRIGGER IF NOT EXISTS prevent_signatures_delete 
        BEFORE DELETE ON signatures 
        BEGIN SELECT RAISE(ABORT, 'delete not allowed'); END;
        """))
        con.commit()

def seed():
    db = SessionLocal()
    if db.query(models.Officer).count() == 0:
        officer = models.Officer(name="Compliance Officer A", role="Compliance Officer", email="officera@sigil.com")
        db.add(officer)
    
    if db.query(models.Account).count() == 0:
        accounts = []
        now = datetime.utcnow()
        for i in range(3400):
            opt_in = random.choice([30, 90])
            if i < 142:
                last_settlement = now - timedelta(days=opt_in + random.randint(1, 30))
            else:
                last_settlement = now - timedelta(days=random.randint(0, opt_in - 1))
            
            dispute = random.random() < 0.05
            accounts.append(
                models.Account(
                    client_name=f"Client {i}",
                    balance=round(random.uniform(100, 100000), 2),
                    last_settlement_date=last_settlement,
                    opt_in_cycle=opt_in,
                    dispute_flag=dispute
                )
            )
        db.bulk_save_objects(accounts)
    db.commit()
    db.close()

if __name__ == "__main__":
    init_db()
    seed()
    print("Database seeded.")
