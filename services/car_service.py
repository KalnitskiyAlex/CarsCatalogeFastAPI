from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import update, delete
from models import Car
from schemas import CarCreate

# получаем все авто из каталога
async def get_all_cars(session: AsyncSession) -> List[Car]:
    result = await session.execute(select(Car))
    return result.scalars().all() # результат возвращается в виде списка экземпляров класса Car

# получаем авто по ID
async def get_car_by_id(session: AsyncSession, car_id: int) -> Optional[Car]:
    result = await session.execute(select(Car).where(Car.id == car_id))
    return result.scalar_one_or_none() # защита от дубликатов. Либо один объект, либо None

# добавляем авто
async def create_car(session: AsyncSession, car_data: CarCreate) -> Car:
    car = Car(**car_data.model_dump())
    session.add(car)
    await session.commit()
    await session.refresh(car)  # обновляем объект, чтобы получить id из БД
    return car # объект возвращается уже с ID из базы после сохранения

# исправляем данные авто по id
async def update_car(session: AsyncSession, car_id: int, car_data: CarCreate) -> Optional[Car]:
    query = (update(Car).where(Car.id == car_id).values(**car_data.model_dump()).
             execution_options(synchronize_session="fetch"))
    await session.execute(query)
    await session.commit()
    return await get_car_by_id(session, car_id)

# удаляем авто по ID
async def delete_car(session: AsyncSession, car_id: int) -> bool:
    query = delete(Car).where(Car.id == car_id)
    result = await session.execute(query)
    await session.commit()
    return result.rowcount > 0
