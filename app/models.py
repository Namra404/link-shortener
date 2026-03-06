"""Модели БД."""
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from app.db_base import Base


class Link(Base):
    """Модель сокращённой ссылки."""

    __tablename__ = "links"

    id = Column(Integer, primary_key=True, index=True)
    short_id = Column(String(16), unique=True, index=True, nullable=False)
    original_url = Column(String(2048), nullable=False)
    clicks = Column(Integer, default=0, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
