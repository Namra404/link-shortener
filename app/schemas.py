"""Pydantic-схемы для API."""
from pydantic import BaseModel, HttpUrl, Field


class ShortenRequest(BaseModel):
    """Запрос на сокращение ссылки."""

    url: HttpUrl = Field(..., description="Длинная ссылка для сокращения")


class ShortenResponse(BaseModel):
    """Ответ с коротким идентификатором и полной короткой ссылкой."""

    short_id: str = Field(..., description="Короткий идентификатор ссылки")
    short_url: str = Field(..., description="Полный короткий URL для перехода")


class StatsResponse(BaseModel):
    """Статистика переходов по ссылке."""

    short_id: str
    clicks: int
