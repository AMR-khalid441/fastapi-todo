from sqlalchemy.orm import Session
from . import models, schemas
from typing import List, Optional

def create_todo(db: Session, todo_in: schemas.TodoCreate) -> models.Todo:
    todo = models.Todo(title=todo_in.title, description=todo_in.description)
    db.add(todo)
    db.commit()
    db.refresh(todo)   # refresh gets DB defaults/IDs back into the object
    return todo

def get_todo(db: Session, todo_id: int) -> Optional[models.Todo]:
    return db.query(models.Todo).filter(models.Todo.id == todo_id).first()

def get_todos(db: Session, skip: int = 0, limit: int = 100) -> List[models.Todo]:
    return db.query(models.Todo).offset(skip).limit(limit).all()

def update_todo(db: Session, todo_id: int, todo_in: schemas.TodoUpdate) -> Optional[models.Todo]:
    todo = get_todo(db, todo_id)
    if not todo:
        return None
    data = todo_in.dict(exclude_unset=True)
    for field, value in data.items():
        setattr(todo, field, value)
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return todo

def delete_todo(db: Session, todo_id: int) -> bool:
    todo = get_todo(db, todo_id)
    if not todo:
        return False
    db.delete(todo)
    db.commit()
    return True

