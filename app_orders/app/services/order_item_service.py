from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.order import Order
from app.models.order_item import OrderItem


# ➕ ADD ITEM
def add_item(db: Session, order_id, data):
    # 🔍 1. проверяем заказ
    order = db.query(Order).filter(
        Order.id == order_id,
        Order.deleted == False
    ).first()

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )
        
    # 🔍 ищем существующий товар в заказе
    existing_item = db.query(OrderItem).filter(
        OrderItem.order_id == order_id,
        OrderItem.product_id == data.product_id,
        OrderItem.deleted == False
    ).first()

    if existing_item:
        # 🔥 обновляем количество и цену
        existing_item.quantity += data.quantity
        existing_item.price = data.price  # или можно не обновлять цену — зависит от логики

        db.commit()
        db.refresh(existing_item)
        return existing_item

    # ➕ создаём новый
    item = OrderItem(
        order_id=order_id,
        product_id=data.product_id,
        quantity=data.quantity,
        price=data.price
    )

    db.add(item)
    db.commit()
    db.refresh(item)

    return item


# ❌ REMOVE ITEM
def remove_item(db: Session, order_id, product_id):
    item = db.query(OrderItem).filter(
        OrderItem.order_id == order_id,
        OrderItem.product_id == product_id,
        OrderItem.deleted == False
    ).first()

    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    item.deleted = True

    db.commit()
    return {"message": "Item removed"}