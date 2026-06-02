from fastapi import FastAPI
from fastapi import Depends
from sqlalchemy.orm import Session
import auth

from database import SessionLocal, engine, Base
import models
import crud
import schemas

Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def home():
    return {"message": "Welcome to the Task Manager API!"}

@app.post("/tasks/")
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db)):
   return crud.create_task(db=db, task=task)

@app.get("/tasks/")
def get_tasks(db: Session = Depends(get_db)):
    return crud.get_tasks(db=db)

@app.get("/tasks/{task_id}")
def get_task(task_id: int, db: Session = Depends(get_db)):
    return crud.get_task(db=db, task_id=task_id)

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    return crud.delete_task(db=db, task_id=task_id)

@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: schemas.TaskCreate, db: Session = Depends(get_db)):
    return crud.update_task(db=db, task_id=task_id, task=task)

@app.post("/register/")
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    hashed_password = auth.hash_password(user.password)
    return crud.create_user(db, username=user.username, email=user.email, password=hashed_password)
   