from fastapi import FastAPI
from pydantic import BaseModel
from src.database.mongo import get_db
from src.kafka.producer import send_sale

app = FastAPI(title="TechStore API")

class Sale(BaseModel):
    order_id: int
    total: float

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/products")
def products():
    db = get_db()
    return list(db.productos.find({}, {"_id": 0}))

@app.post("/sales")
def sales(s: Sale):
    send_sale({"order_id": s.order_id, "total": s.total})
    return {"queued": True, "order_id": s.order_id}
