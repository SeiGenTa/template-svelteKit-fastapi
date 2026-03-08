from fastapi import FastAPI
from src.routes import auth_router

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

app.include_router(auth_router)