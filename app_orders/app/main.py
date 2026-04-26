from fastapi import FastAPI
from app.db import Base, engine
from app.routers import orders

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(orders.router)