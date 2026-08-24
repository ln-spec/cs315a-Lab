from fastapi import FastAPI, Path
from pydantic  import BaseModel, Field
from typing import Optional

app = FastAPI()

class ProductSchema(BaseModel):
  title:  str = Field(..., min_length=3, max_length=50)
  price: float = Field(..., gt=0.0)
  in_stock: Optional[bool] = True

@app.post("/products", status_code=201)
async def create_product(product: ProductSchema):
   return {"status": "success", "data": product}
   return {"product": ProductSchema}