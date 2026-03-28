import time
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import requests

from database import SessionLocal, engine
from models.customer import Customer
from database import Base

app = FastAPI()

time.sleep(5)

# Create tables
Base.metadata.create_all(bind=engine)

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ✅ Health check
@app.get("/")
def root():
    return {"message": "Pipeline service running"}


# 🚀 1. INGEST DATA
@app.post("/api/ingest")
def ingest_data(db: Session = Depends(get_db)):
    url = "http://mock-server:5000/api/customers?page=1&limit=100"

    response = requests.get(url)
    data = response.json()

    for item in data:
        customer = Customer(
            id=item["id"],
            name=item["name"],
            email=item["email"]
        )
        db.merge(customer)  # avoids duplicate issues

    db.commit()

    return {"message": "Data ingested successfully"}


# 🚀 2. GET CUSTOMERS
@app.get("/api/customers")
def get_customers(page: int = 1, limit: int = 5, db: Session = Depends(get_db)):
    offset = (page - 1) * limit

    customers = db.query(Customer).offset(offset).limit(limit).all()

    return [
        {
            "id": c.id,
            "name": c.name,
            "email": c.email
        }
        for c in customers
    ]