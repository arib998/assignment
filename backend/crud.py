from sqlalchemy.orm import Session
import models, schemas
from typing import List, Optional
from datetime import date

def get_items(db: Session) -> List[models.Item]:
    return db.query(models.Item).order_by(models.Item.order).all()

def get_item(db: Session, item_id: int) -> Optional[models.Item]:
    return db.get(models.Item, item_id)

def create_item(db: Session, item: schemas.ItemCreate) -> models.Item:
    db_item = models.Item(
        name=item.name,
        quantity=item.quantity,
        date=item.date,
    )
    last = db.query(models.Item).order_by(models.Item.order.desc()).first()
    db_item.order = (last.order + 1) if last else 0
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

def update_item(db: Session, item_id: int, item: schemas.ItemUpdate) -> Optional[models.Item]:
    db_item = get_item(db, item_id)
    if not db_item:
        return None
    update_data = item.dict(exclude_unset=True)
    db.query(models.Item).filter(models.Item.id == item_id).update(update_data)
    db.commit()
    
    # Return the updated item
    return db_item

def delete_item(db: Session, item_id: int) -> bool:
    db_item = get_item(db, item_id)
    if not db_item:
        return False
    db.delete(db_item)
    db.commit()
    return True

def reorder_items(db: Session, id_list: List[int]) -> None:
    for idx, item_id in enumerate(id_list):
        db_item = db.get(models.Item, item_id)
        if db_item:
            db_item.order = idx
    db.commit()
