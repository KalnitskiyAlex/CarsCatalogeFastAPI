from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import DeclarativeBase

"""
Создаю базовый класс в SQLAlchemy
"""

class Base(DeclarativeBase):
    pass


"""
Создаю описание таблицы "cars" в PostgreSQL
"""

class Car(Base):
    __tablename__ = "cars"
    id = Column(Integer, primary_key=True, autoincrement=True)
    make = Column(String(50))
    model = Column(String(50))
    year = Column(Integer)
    price = Column(Float)

