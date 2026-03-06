"""REST API сервиса сокращения ссылок."""
from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from app.config import settings
from app.database import get_db, init_db
from app.schemas import ShortenRequest, ShortenResponse, StatsResponse
from app import crud

app = FastAPI(
    title="URL Shortener API",
    description="Микросервис для сокращения ссылок (аналог bitly)",
    version="1.0.0",
)


@app.on_event("startup")
def on_startup():
    """Инициализация БД при старте."""
    init_db()


@app.post("/shorten", response_model=ShortenResponse)
def shorten_url(request: ShortenRequest, req: Request, db: Session = Depends(get_db)):
    """
    Принимает длинную ссылку, возвращает короткий идентификатор и полный короткий URL.
    """
    link = crud.create_short_link(db, request.url)
    base_url = str(req.base_url).rstrip("/")
    short_url = f"{base_url}/{link.short_id}"
    return ShortenResponse(short_id=link.short_id, short_url=short_url)


@app.get("/stats/{short_id}", response_model=StatsResponse)
def get_stats(short_id: str, db: Session = Depends(get_db)):
    """
    Возвращает количество переходов по короткой ссылке.
    """
    link = crud.get_link_by_short_id(db, short_id)
    if link is None:
        raise HTTPException(status_code=404, detail="Ссылка не найдена")
    return StatsResponse(short_id=link.short_id, clicks=link.clicks)


@app.get("/{short_id}")
def redirect_to_original(short_id: str, db: Session = Depends(get_db)):
    """
    Редирект на оригинальную ссылку. Увеличивает счётчик переходов.
    """
    link = crud.get_link_by_short_id(db, short_id)
    if link is None:
        raise HTTPException(status_code=404, detail="Ссылка не найдена")
    crud.increment_clicks(db, link)
    return RedirectResponse(url=link.original_url, status_code=302)


@app.get("/")
def root():
    """Информация об API (в Swagger отображается как GET / или «root» по имени функции)."""
    return {"message": "URL Shortener API", "docs": "/docs"}
