from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.product import Product
from datetime import datetime

def get_all_products(db: Session):
    return db.query(Product).filter(Product.deleted == False).all()

def get_product(db: Session, product_id):
    product = db.query(Product).filter(
        Product.id == product_id,
        Product.deleted == False
    ).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    return product

def create_product(db: Session, data):
    product = Product(**data.dict())

    db.add(product)
    db.commit()
    db.refresh(product)

    return product

def update_product(db: Session, product_id, data):
    product = get_product(db, product_id)

    for key, value in data.dict().items():
        setattr(product, key, value)

    product.updated_at = datetime.utcnow()

    db.commit()
    db.refresh(product)

    return product

def soft_delete_product(db: Session, product_id):
    product = get_product(db, product_id)
    product.deleted = True
    db.commit()

def delete_product(db: Session, product_id):
    product = get_product(db, product_id)
    db.delete(product)
    db.commit()