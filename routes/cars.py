from fastapi import APIRouter, Depends, HTTPException
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession

from schemas import Car, CarCreate
from services.car_service import get_all_cars, get_car_by_id, create_car, update_car, delete_car
from database import get_session  # функция зависимости для сессии

router = APIRouter(prefix="/cars")

@router.get("/", response_model=List[Car])
async def list_cars(session: AsyncSession = Depends(get_session)):
    return await get_all_cars(session)

@router.get("/{car_id}", response_model=Car)
async def get_car(car_id: int, session: AsyncSession = Depends(get_session)):
    car = await get_car_by_id(session, car_id)
    if not car:
        raise HTTPException(status_code=404, detail="Автомобиль с таким ID не найден")
    return car

@router.post("/", response_model=Car)
async def add_car(car_data: CarCreate, session: AsyncSession = Depends(get_session)):
    return await create_car(session, car_data)

@router.put("/{car_id}", response_model=Car)
async def edit_car(car_id: int, car_data: CarCreate, session: AsyncSession = Depends(get_session)):
    car = await update_car(session, car_id, car_data)
    if not car:
        raise HTTPException(status_code=404, detail="Автомобиль с таким ID не найден")
    return car

@router.delete("/{car_id}", status_code=204) # Для удаления указать статус-код 204  - хорошая практика
async def remove_car(car_id: int, session: AsyncSession = Depends(get_session)):
    success = await delete_car(session, car_id)
    if not success:
        raise HTTPException(status_code=404, detail="Автомобиль с таким ID не найден")







