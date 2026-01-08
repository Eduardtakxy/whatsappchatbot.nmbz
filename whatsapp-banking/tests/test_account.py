def test_health_root(client):
    r = client.get("/")
    assert r.status_code == 200
    assert r.json().get("status") == "ok"


def test_open_account(client):
    payload = {
        "first_name": "Alice",
        "last_name": "Brown",
        "id_number": "ID123",
        "phone": "+263771234567",
        "email": "alice@example.com"
    }
    r = client.post("/account/open", json=payload)
    assert r.status_code == 200
    body = r.json()
    assert "account_id" in body
    assert body["status"] == "pending_verification"


def test_get_account_persists_and_retrievable(client):
    payload = {
        "first_name": "Alice",
        "last_name": "Brown",
        "id_number": "ID123",
        "phone": "+263771234567",
        "email": "alice@example.com"
    }
    r = client.post("/account/open", json=payload)
    assert r.status_code == 200
    acct = r.json()["account_id"]

    r2 = client.get(f"/account/{acct}")
    assert r2.status_code == 200
    body = r2.json()
    assert body["account_id"] == acct
    assert body["owner"] == payload["phone"]
