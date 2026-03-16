from fastapi import FastAPI
from fastapi import FastAPI

from app.api.notes import router 
from app.db import Base, engine
from app.models.note import Note

app = FastAPI(tiitle = "Ai note assistant")

Base.metadata.create_all(bind=engine)

app.include_router(router)

@app.get("/")
def root():
    return {"message": "AI Notes Assistant API is running"}


