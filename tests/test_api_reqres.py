import requests

BASE = "http://reqres.in/api"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "es-ES,es;q=0.9",
    "Referer": "http://reqres.in/",
    "Origin": "http://reqres.in",
}

def test_get_users():
    r = requests.get(f"{BASE}/users", headers=HEADERS)
    print("STATUS GET:", r.status_code)
    print(r.text)  # debug
    assert r.status_code == 200
    data = r.json()
    assert "data" in data
    assert len(data["data"]) > 0


def test_create_user():
    payload = {"name": "qa", "job": "tester"}
    r = requests.post(f"{BASE}/users/add", json=payload, headers=HEADERS)
    print("STATUS POST:", r.status_code)
    print(r.text)  # debug
    assert r.status_code == 201
    data = r.json()
    assert data["name"] == "qa"
    assert data["job"] == "tester"
    assert "id" in data
    assert "createdAt" in data