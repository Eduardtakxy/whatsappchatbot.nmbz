def get_auth_headers(client):
    # login to obtain token
    r = client.post("/auth/login", json={"phone": "+263771234567", "pin": "0000"})
    assert r.status_code == 200
    token = r.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_internal_transfer(client):
    headers = get_auth_headers(client)
    payload = {
        "from_account": "ACCT123456",
        "to_account": "ACCT999999",
        "amount": 100.0
    }
    r = client.post("/transfer/internal", json=payload, headers=headers)
    assert r.status_code == 200
    body = r.json()
    assert body["status"] == "pending_verification"


def test_rtgs_transfer(client):
    headers = get_auth_headers(client)
    payload = {
        "from_account": "ACCT123456",
        "to_account": "ACCT888888",
        "amount": 10000.0
    }
    r = client.post("/transfer/rtgs", json=payload, headers=headers)
    assert r.status_code == 200
    assert r.json()["status"] == "submitted"
