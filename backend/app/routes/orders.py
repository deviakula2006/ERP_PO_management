from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import crud, schemas, database

router = APIRouter(prefix="/orders", tags=["orders"])

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=List[schemas.PO])
def read_orders(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_orders(db, skip=skip, limit=limit)

@router.get("/{po_id}", response_model=schemas.PO)
def read_order(po_id: int, db: Session = Depends(get_db)):
    db_order = crud.get_order(db, po_id)
    if db_order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return db_order

@router.post("/", response_model=schemas.PO)
def create_order(order: schemas.POCreate, db: Session = Depends(get_db)):
    return crud.create_order(db, order)

@router.delete("/{po_id}")
def delete_order(po_id: int, db: Session = Depends(get_db)):
    db_order = crud.get_order(db, po_id)
    if not db_order:
        raise HTTPException(status_code=404, detail="Order not found")
        
    if db_order.status.lower() != "pending":
        raise HTTPException(status_code=400, detail="Only orders with 'Pending' status can be deleted")
        
    success = crud.delete_order(db, po_id)
    if not success:
        raise HTTPException(status_code=500, detail="Failed to delete the order")
        
    return {"detail": "Purchase Order deleted successfully"}
