# URL Shortener — тестовое задание Junior Python Backend Developer

Микросервис для сокращения ссылок (аналог bitly): REST API, БД, счётчик переходов, тесты.

## Запуск через Docker Compose (рекомендуется)

По умолчанию используется **SQLite** (данные в Docker volume), сборка не требует нативных пакетов и проходит стабильно.

```bash
docker-compose up --build
```

API будет доступен по адресу: **http://localhost:8000**

- Документация Swagger: http://localhost:8000/docs  
- ReDoc: http://localhost:8000/redoc  

## Эндпоинты

| Метод | Путь | Описание |
|-------|------|----------|
| POST | `/shorten` | Принимает длинную ссылку (`{"url": "https://..."}`), возвращает `short_id` |
| GET | `/{short_id}` | Редирект на оригинальную ссылку, счётчик переходов +1 |
| GET | `/stats/{short_id}` | Возвращает количество переходов по ссылке |

## Примеры

**Сократить ссылку:**
```bash
curl -X POST http://localhost:8000/shorten -H "Content-Type: application/json" -d "{\"url\": \"https://example.com/long-page\"}"
# {"short_id":"abc12X"}
```

**Перейти по короткой ссылке (редирект):**
```bash
curl -L http://localhost:8000/abc12X
# или в браузере: http://localhost:8000/abc12X
```

**Статистика переходов:**
```bash
curl http://localhost:8000/stats/abc12X
# {"short_id":"abc12X","clicks":42}
```

## Запуск без Docker (локально)

1. Создать виртуальное окружение и установить зависимости:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate   # Windows
   pip install -r requirements.txt
   ```

2. Запуск с SQLite (файл `shortener.db` в текущей папке):
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

3. С PostgreSQL — задать переменную окружения:
   ```bash
   set DATABASE_URL=postgresql://user:pass@localhost:5432/shortener
   uvicorn app.main:app --reload --port 8000
   ```

## Тесты

```bash
# локально
pytest tests/ -v

# в Docker
docker-compose run --rm api pytest tests/ -v
```

В проекте есть минимум 2 unit-теста на основную логику:
- создание короткой ссылки, редирект и увеличение счётчика переходов;
- уникальность `short_id` и ответ 404 для несуществующего идентификатора.

## Стек

- **FastAPI** — REST API  
- **SQLAlchemy** — ORM, работа с БД  
- **SQLite** — по умолчанию в Docker и при локальном запуске  
- **PostgreSQL** — опционально (см. `requirements-postgres.txt`, отдельный compose при необходимости)  
- **pytest + httpx** — тесты  
