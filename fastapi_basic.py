import fastapi
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def read_root():
    return {"message": "Hello, FastAPI"}   

@app.get("/greet/{name}")
async def read_greet(name: str):
    return {"message": f"Hello, {name}!"}

@app.post("/items/")
async def create_item(item: dict):
    return {"item": item}
