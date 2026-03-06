"""Логика работы с ссылками."""
import secrets
from sqlalchemy.orm import Session

from app.models import Link
from app.config import settings


def generate_short_id(length: int | None = None) -> str:
    """Генерирует уникальный короткий идентификатор (URL-safe)."""
    length = length or settings.short_id_length
    return secrets.token_urlsafe(length)[:length].replace("-", "a").replace("_", "b")


def create_short_link(db: Session, original_url: str) -> Link:
    """
    Создаёт запись сокращённой ссылки в БД.
    При коллизии short_id повторяет генерацию.
    """
    for _ in range(10):
        short_id = generate_short_id()
        if get_link_by_short_id(db, short_id) is None:
            link = Link(short_id=short_id, original_url=str(original_url))
            db.add(link)
            db.commit()
            db.refresh(link)
            return link
    raise RuntimeError("Не удалось сгенерировать уникальный short_id")


def get_link_by_short_id(db: Session, short_id: str) -> Link | None:
    """Возвращает ссылку по short_id или None."""
    return db.query(Link).filter(Link.short_id == short_id).first()


def increment_clicks(db: Session, link: Link) -> None:
    """Увеличивает счётчик переходов на 1."""
    link.clicks += 1
    db.commit()
