from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.medicine import Medicine
from app.schemas.medicine import MedicineCreate, MedicineResponse
from app.database import get_db

router = APIRouter(prefix="/medicines", tags=["Medicines"])

@router.post("/", response_model=MedicineResponse)
def create_med(req: MedicineCreate, db: Session = Depends(get_db)):
    med = Medicine(**req.dict())
    db.add(med)
    db.commit()
    db.refresh(med)
    return med

@router.get("/", response_model=list[MedicineResponse])
def get_all_meds(db: Session = Depends(get_db)):
    return db.query(Medicine).all()

@router.get("/low-stock")
def low_stock(db: Session = Depends(get_db)):
    return db.query(Medicine).filter(Medicine.quantity < 10).all()

@router.get("/expired")
def expired(db: Session = Depends(get_db)):
    from datetime import date
    return db.query(Medicine).filter(Medicine.expiry_date < date.today()).all()
