from pydantic import BaseModel

"""
Добавляем Pydantic-модель для передачи данных в запросах
"""


class CarBase(BaseModel):
    make: str
    model: str
    year: int
    price: float


class CarCreate(CarBase):
    """Модель для создания — без id"""
    pass


class Car(CarBase):
    """Модель для ответа — с id"""
    id: int

    class Config:
        from_attributes = True  # разрешает FastAPI преобразовывать SQLAlchemy-объект в Pydantic-модель,
        # даже если это не словарь
