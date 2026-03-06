from fastapi import FastAPI
from .database import engine, Base
from .routes import router
from . import models 
app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(router)

@app.get("/")
def home():
    return {"message": "LinkForge API is running"}