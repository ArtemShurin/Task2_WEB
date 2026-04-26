from fastapi import FastAPI
from app.routers import products, categories, reviews
from app.db import Base, engine

app = FastAPI()

Base.metadata.create_all(bind=engine)
app.include_router(products.router)
app.include_router(categories.router)
app.include_router(reviews.router)