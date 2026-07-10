import fastapi
from fastapi import FastAPI
from app.database import engine
from sqlalchemy import text

app = FastAPI(title="Library")

@app.get("/")
def root():
    with engine.connect() as connection:
        connection.execute(text("Select 1"))
    return {"message": "Conexiunea PostgreSQL funcționează"}

