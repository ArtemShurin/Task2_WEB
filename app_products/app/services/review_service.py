from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.review import Review
from datetime import datetime
from fastapi import HTTPException
from app.models.product import Product

def get_all_reviews(db: Session):
    return db.query(Review).filter(Review.deleted == False).all()

def create_review(db: Session, data):
    
    product = db.query(Product).filter(
        Product.id == data.product_id,
        Product.deleted == False
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )
    existing = db.query(Review).filter(
        Review.name == data.name,
        Review.deleted == False
    ).first()

    if existing:
        raise HTTPException(status_code=409, detail="Review name already exists")
    
    review = Review(**data.dict())

    db.add(review)
    db.commit()
    db.refresh(review)

    return review

def update_review(db: Session, review_id, data):
    review = db.query(Review).filter(
        Review.id == review_id,
        Review.deleted == False
    ).first()

    if not review:
        raise HTTPException(status_code=404, detail="Review not found")

    # 🔥 проверяем только имя (если меняется)
    if data.name is not None and data.name != review.name:
        existing = db.query(Review).filter(
            Review.name == data.name,
            Review.deleted == False,
            Review.id != review.id
        ).first()

        if existing:
            raise HTTPException(409, "Review name already exists")

    # обновление только переданных полей
    update_data = data.dict(exclude_unset=True)

    for key, value in update_data.items():
        setattr(review, key, value)

    review.updated_at = datetime.utcnow()

    db.commit()
    db.refresh(review)

    return review

def soft_delete_review(db: Session, review_id):
    review = db.query(Review).filter(
        Review.id == review_id,
        Review.deleted == False
    ).first()

    if not review:
        raise HTTPException(status_code=404, detail="Review not found")

    review.deleted = True
    db.commit()

def delete_review(db: Session, review_id):
    review = db.query(Review).filter(Review.id == review_id).first()

    if not review:
        raise HTTPException(status_code=404, detail="Review not found")

    db.delete(review)
    db.commit()