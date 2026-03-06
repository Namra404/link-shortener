"""Unit-тесты основной логики API сокращения ссылок."""
import pytest
from fastapi.testclient import TestClient


def test_shorten_returns_short_id_and_redirect_increments_clicks(client: TestClient):
    """
    Тест основной логики: POST /shorten создаёт короткую ссылку,
    GET /{short_id} редиректит на оригинал и увеличивает счётчик,
    GET /stats/{short_id} возвращает количество переходов.
    """
    long_url = "https://example.com/very/long/path?query=1"
    response = client.post("/shorten", json={"url": long_url})
    assert response.status_code == 200
    data = response.json()
    assert "short_id" in data
    short_id = data["short_id"]
    assert len(short_id) >= 4

    # До перехода счётчик 0
    stats = client.get(f"/stats/{short_id}")
    assert stats.status_code == 200
    assert stats.json() == {"short_id": short_id, "clicks": 0}

    # Редирект и увеличение счётчика
    redirect = client.get(f"/{short_id}", follow_redirects=False)
    assert redirect.status_code == 302
    assert redirect.headers["location"] == long_url

    # После перехода счётчик 1
    stats_after = client.get(f"/stats/{short_id}")
    assert stats_after.json()["clicks"] == 1

    # Ещё один переход — счётчик 2
    client.get(f"/{short_id}", follow_redirects=False)
    assert client.get(f"/stats/{short_id}").json()["clicks"] == 2


def test_shorten_creates_unique_short_ids_and_stats_404_for_unknown(client: TestClient):
    """
    Тест: разные длинные ссылки получают разные short_id;
    GET /stats/{short_id} для несуществующего short_id возвращает 404.
    """
    r1 = client.post("/shorten", json={"url": "https://site-a.com/page1"})
    r2 = client.post("/shorten", json={"url": "https://site-b.com/page2"})
    assert r1.status_code == 200 and r2.status_code == 200
    id1 = r1.json()["short_id"]
    id2 = r2.json()["short_id"]
    assert id1 != id2

    # Несуществующий short_id → 404
    stats = client.get("/stats/nonexistent_id_xyz")
    assert stats.status_code == 404
    get_link = client.get("/nonexistent_id_xyz", follow_redirects=False)
    assert get_link.status_code == 404
