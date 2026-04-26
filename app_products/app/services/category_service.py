from sqlalchemy.orm import Session
from fastapi import HTTPException
from datetime import datetime

from app.models.category import Category
from app.models.product import Product
from app.models.product_category import ProductCategory


def get_all_categories(db: Session):
    return db.query(Category).filter(Category.deleted == False).all()


def get_category_products(db: Session, category_id):
    category = db.query(Category).filter(
        Category.id == category_id,
        Category.deleted == False
    ).first()

    if not category:
        raise HTTPException(404, "Category not found")

    links = db.query(ProductCategory).filter(
        ProductCategory.category_id == category_id
    ).all()

    product_ids = [l.product_id for l in links]

    return db.query(Product).filter(
        Product.id.in_(product_ids),
        Product.deleted == False
    ).all()


def create_category(db: Session, data):
    category = Category(**data.dict())
    db.add(category)
    db.commit()
    db.refresh(category)
    return category


def update_category(db: Session, category_id, data):
    category = db.query(Category).filter(
        Category.id == category_id,
        Category.deleted == False
    ).first()

    if not category:
        raise HTTPException(404, "Category not found")

    for key, value in data.dict().items():
        setattr(category, key, value)

    category.updated_at = datetime.utcnow()

    db.commit()
    db.refresh(category)

    return category


def soft_delete_category(db: Session, category_id):
    category = db.query(Category).filter(
        Category.id == category_id,
        Category.deleted == False
    ).first()

    if not category:
        raise HTTPException(404, "Category not found")

    category.deleted = True
    db.commit()


def delete_category(db: Session, category_id):
    category = db.query(Category).filter(Category.id == category_id).first()

    if not category:
        raise HTTPException(404, "Category not found")

    db.delete(category)
    db.commit()


def add_product_to_category(db: Session, category_id, product_id):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(404, "Product not found")

    category = db.query(Category).filter(Category.id == category_id).first()
    if not category:
        raise HTTPException(404, "Category not found")

    link = ProductCategory(
        category_id=category_id,
        product_id=product_id
    )

    db.add(link)
    db.commit()