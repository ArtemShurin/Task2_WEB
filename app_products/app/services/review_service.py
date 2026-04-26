from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.review import Review
from datetime import datetime

def get_all_reviews(db: Session):
    return db.query(Review).filter(Review.deleted == False).all()

def create_review(db: Session, data):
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

    for key, value in data.dict(exclude_unset=True).items():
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