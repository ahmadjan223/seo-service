from fastapi import FastAPI
from  database import fetchDocument
import os


app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}

@app.post("/offerid/{offer_id}")
async def create_offer(offer_id: int):
    data = await fetchDocument(offer_id)
    return {"offer_id": offer_id, "data": data}