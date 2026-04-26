from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import SessionLocal
from app.services import product_service
from app.schemas.product import ProductCreate, ProductUpdate, ProductResponse

router = APIRouter(prefix="/products", tags=["Products"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/get_all")
def get_all(db: Session = Depends(get_db)):
    return product_service.get_all_products(db)

@router.get("/{product_id}/get_by_id")
def get_by_id(product_id: str, db: Session = Depends(get_db)):
    return product_service.get_product(db, product_id)

@router.post("/create", response_model=ProductResponse)
def create_product(data: ProductCreate, db: Session = Depends(get_db)):
    product = product_service.create_product(db, data)
    return product

@router.put("/{product_id}/update")
def update(product_id: str, data: ProductUpdate, db: Session = Depends(get_db)):
    return product_service.update_product(db, product_id, data)

@router.delete("/{product_id}/soft_delete")
def soft_delete(product_id: str, db: Session = Depends(get_db)):
    product_service.soft_delete_product(db, product_id)
    return {"message": "Product soft deleted"}

@router.delete("/{product_id}/delete")
def delete(product_id: str, db: Session = Depends(get_db)):
    product_service.delete_product(db, product_id)
    return {"message": "Product deleted"}