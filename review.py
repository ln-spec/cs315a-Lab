from operator import ge
from fastapi import FastAPI, Path, Query, Body
from typing import Optional


app = FastAPI()

db = {}

@app.get("/inventory/{item_id}")
async def get_inventory_item(
  item_id: int = Path(..., ge=1),
  category: str = Query(..., max_length=15),
  discount: float = Query(0.0, ge=0.0, le=100.0)
):
  return {"item_id": item_id, "category": category, "discount": discount}

@app.post("/items/{item_id}")
async def create_item(
  item_id: int = Path(..., gt=0),
  price: float = Query(..., gt=0.0)
):
 return {"item_id": item_id, "price": price}

@app.get("/search")
async def search(
  term: Optional[str] = Query(None, max_length=10, min_length=3)
):
 return {"term": term}

@app.get("/data/{item_id}")
async def get_data(
  item_id: int = Path(...)
):
 return {"status":"updated"}

@app.post("/users/update_name")
async def update_name(
  user_id: int = Body(...), 
  new_name: str = Body(...)
):
 db[user_id] = new_name
 return {"status": "updated"}

@app.get("/items/{item_id}")
async def read_item(
  item_id: int = Path(..., gt=0)
):
 return {"item_id": item_id}

@app.get("/check/")
async def check(flag: bool = Query(False)):
 return {"flag": flag}