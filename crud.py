from sqlalchemy.orm import Session

from models import Task
from schemas import TaskCreate 
from models import User

def create_task(db: Session, task: TaskCreate):
    db_task = Task(title=task.title, description=task.description, status=task.status)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task 

def get_tasks(db: Session):
    return db.query(Task).all()

def get_task(db: Session, task_id: int):
    return db.query(Task).filter(Task.id == task_id).first()

def delete_task(db: Session, task_id: int):
    task = db.query(Task).filter(Task.id == task_id).first()
    if task:
        db.delete(task)
        db.commit()
    return task

def update_task(db: Session, task_id: int, task: TaskCreate):
    db_task = db.query(Task).filter(Task.id == task_id).first()
    if db_task:
        db_task.title = task.title  # type: ignore[assignment]
        db_task.description = task.description  # type: ignore[assignment]
        db_task.status = task.status  # type: ignore[assignment]
        db.commit()
        db.refresh(db_task)
    return db_task

def create_user(db,username, email, password):
    db_user = User(username=username, email=email, password=password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
def get_user_by_email(db, email):
    return db.query(User).filter(User.email == email).first()