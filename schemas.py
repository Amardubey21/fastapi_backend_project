from pydantic import BaseModel

class TaskCreate(BaseModel):
    title: str
    description: str
    status: str = "pending"
   
class TaskResponse(TaskCreate):
    id: int

    model_config = {
        "from_attributes": True
    }

class UserCreate(BaseModel):
    username: str
    email: str
    password: str

class UserLogin(BaseModel):
    email: str
    password: str