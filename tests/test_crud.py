import pytest
from schemas import CarCreate
from services.car_service import create_car, get_car_by_id, get_all_cars, update_car, delete_car


@pytest.mark.asyncio
async def test_get_all_cars(session):
    await create_car(session, CarCreate(make="Ford", model="Focus", year=2019, price=500000))
    await create_car(session, CarCreate(make="BMW", model="X5", year=2022, price=2500000))

    cars = await get_all_cars(session)

    assert len(cars) == 2
    assert {c.make for c in cars} == {"Ford", "BMW"}


@pytest.mark.asyncio
async def test_create_car(session):
    car_data = CarCreate(make="Toyota", model="Camry", year=2020, price=1000000)
    car = await create_car(session, car_data)

    assert car.id is not None
    assert car.make == "Toyota"
    assert car.model == "Camry"
    assert car.year == 2020
    assert car.price == 1000000


@pytest.mark.asyncio
async def test_get_car_by_id(session):
    car_data = CarCreate(make="Honda", model="Civic", year=2021, price=950000)
    car = await create_car(session, car_data)

    retrieved = await get_car_by_id(session, car.id)

    assert retrieved is not None
    assert retrieved.id == car.id
    assert retrieved.make == "Honda"


@pytest.mark.asyncio
async def test_get_car_by_id_not_found(session):
    retrieved = await get_car_by_id(session, 999)
    assert retrieved is None


@pytest.mark.asyncio
async def test_update_car(session):
    car_data = CarCreate(make="Tesla", model="Model 3", year=2023, price=5500000)
    car = await create_car(session, car_data)

    updated_data = CarCreate(make="Tesla", model="Model S", year=2024, price=7000000)
    updated_car = await update_car(session, car.id, updated_data)

    assert updated_car is not None
    assert updated_car.model == "Model S"
    assert updated_car.year == 2024


@pytest.mark.asyncio
async def test_update_car_not_found(session):
    updated_data = CarCreate(make="Error", model="Car", year=2000, price=1000000000)
    updated_car = await update_car(session, 999, updated_data)
    assert updated_car is None


@pytest.mark.asyncio
async def test_delete_car(session):
    car_data = CarCreate(make="Audi", model="A4", year=2020, price=1500000)
    car = await create_car(session, car_data)

    deleted = await delete_car(session, car.id)
    assert deleted is True

    # Проверяем, что его больше нет
    retrieved = await get_car_by_id(session, car.id)
    assert retrieved is None


@pytest.mark.asyncio
async def test_delete_car_not_found(session):
    deleted = await delete_car(session, 999)
    assert deleted is False
