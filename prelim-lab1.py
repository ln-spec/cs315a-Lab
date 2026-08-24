from fastapi import FastAPI, Path, Query
from typing import Dict, Any

app = FastAPI

db = {}

accounts: Dict[int, Dict[str, Any]] = {
  501:{"owner": "Alice", "balance": 1200.0},
  502:{"owner": "Bob", "balance": 450.0}
}

@app.delete("/accounts/{acc_id}")
async def delete_account(acc_id: int = Path(..., gt=0)):
   if acc_id not in accounts:
      return {"error": "Account not found"}
   del accounts[acc_id]
   return {"message": "Account deleted successfully"}
