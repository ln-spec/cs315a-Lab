from fastapi  import FastAPI, Path
from typing import Optional

app = FastAPI()

@app.get("/inventory/{item_id}")
async def get_inventory_item(
  item_id: int = Path(..., gt=0),
  category: Optional[str] = Query(None, max_length=30),
  discount: float = Query(0.0, lt=100.0)
):
   return {"item_id": item_id, "category": category, "discount": discount}