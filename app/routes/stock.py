from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.medicine import Medicine
from app.models.stock import StockHistory
from app.schemas.stock import StockInSchema, StockOutSchema, StockHistoryResponse
from app.database import get_db

router = APIRouter(prefix="/stock", tags=["Stock"])

@router.post("/in")
def stock_in(request: StockInSchema, db: Session = Depends(get_db)):
    med = db.query(Medicine).filter(Medicine.id == request.medicine_id).first()
    if not med:
        raise HTTPException(404, "Medicine not found")

    med.quantity += request.quantity
    
    history = StockHistory(
        medicine_id=request.medicine_id,
        change_type="IN",
        quantity=request.quantity
    )

    db.add(history)
    db.commit()
    db.refresh(history)

    return {
        "message": "Stock added successfully",
        "medicine_id": med.id,
        "new_quantity": med.quantity
    }


@router.post("/out")
def stock_out(request: StockOutSchema, db: Session = Depends(get_db)):
    med = db.query(Medicine).filter(Medicine.id == request.medicine_id).first()
    if not med:
        raise HTTPException(404, "Medicine not found")

    if med.quantity < request.quantity:
        raise HTTPException(400, "Insufficient stock")

    med.quantity -= request.quantity

    history = StockHistory(
        medicine_id=request.medicine_id,
        change_type="OUT",
        quantity=request.quantity
    )

    db.add(history)
    db.commit()
    db.refresh(history)

    return {
        "message": "Stock deducted successfully",
        "medicine_id": med.id,
        "remaining_quantity": med.quantity
    }


@router.get("/history", response_model=list[StockHistoryResponse])
def get_history(db: Session = Depends(get_db)):
    return db.query(StockHistory).all()
