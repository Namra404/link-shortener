"""Базовый класс для моделей SQLAlchemy (без зависимостей от database)."""
from sqlalchemy.orm import declarative_base

Base = declarative_base()
