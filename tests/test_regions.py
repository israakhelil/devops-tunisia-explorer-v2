"""Tests unitaires complementaires (regions, filtre Sud-Est, page d'accueil)."""
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_six_regions():
    assert len(client.get("/api/regions").json()) == 6


def test_sud_est():
    r = client.get("/api/gouvernorats", params={"region": "Sud-Est"}).json()
    assert sorted(g["nom"] for g in r) == ["Gabès", "Médenine", "Tataouine"]


def test_home_page():
    r = client.get("/")
    assert r.status_code == 200 and "Tunisia Explorer" in r.text
