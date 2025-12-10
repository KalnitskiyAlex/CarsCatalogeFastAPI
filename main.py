from fastapi import FastAPI

from init_db import init_db
from routes import cars

app = FastAPI()
app.include_router(cars.router)


@app.get("/")
async def main_window():
    return {"message": "Welcome to Car Catalog"}


@app.on_event("startup")  # Когда сервер запустится — сразу выполни эту функцию и создай таблицы в DB
async def startup():
    await init_db()
