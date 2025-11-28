from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.medicine import Medicine
from app.database import get_db

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])

@router.get("/stats")
def dashboard(db: Session = Depends(get_db)):
    total_meds = db.query(Medicine).count()
    low_stock = db.query(Medicine).filter(Medicine.quantity < 10).count()
    expired = db.query(Medicine).filter(Medicine.quantity == 0).count()

    return {
        "total_medicines": total_meds,
        "low_stock_items": low_stock,
        "expired_items": expired
    }
