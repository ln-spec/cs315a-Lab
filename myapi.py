from fastapi import FastAPI, Path, Query
from typing import Optional
from pydantic import BaseModel

app = FastAPI()

users = {
  1: {"name": "John Doe", "age": 30, "email": "john@example.com"}
}

class User(BaseModel):
  name: str
  age: int
  email: str

class UpdateUser(BaseModel):
  name: Optional[str] = None
  age: Optional[int] = None
  email: Optional[str] = None

@app.get("/")
async def root():
   return {"message": "Up and running"}

@app.get("/users/{user_id}")
async def read_user(user_id: int = Path(..., title="The ID of the user to get", gt=0, lt=100)):
   if user_id not in users:
      return {"error": "User not found"}
   return users[user_id]
  
@app.post("/users/{user_id}")
async def create_user(user_id: int, user: User):
   if user_id in users:
      return {"error": "User already exists"}
   users[user_id] = user.dict()
   return {"user": user, "message": "User created successfully"}

@app.put("/users/{user_id}")
async def update_user(user_id: int, user_update: UpdateUser):
   if user_id not in users:
      return {"error": "User not found"}

   current_user = users[user_id]

   if user_update.name is not None:
      current_user["name"] = user_update.name

   if user_update.age is not None:
      current_user["age"] = user_update.age

   if user_update.email is not None:
      current_user["email"] = user_update.email

   return {"user": current_user, "message": "User updated successfully"}

@app. delete("/users/{user_id}")
async def delete_user(user_id: int):
   if user_id not in users:
      return {"error": "User not found"}
   deleted_user = users.pop(user_id)
   return {"user": deleted_user, "message": "User deleted successfully"}

@app.get("/users/search/")
async def search_by_name(name: Optional[str] = Query(None)):
   if name is None:
      return {"error": "Name query parameter is required"}
   for user in users.values():
      if user["name"] == name:
         return user
   return {"error": "User not found"}