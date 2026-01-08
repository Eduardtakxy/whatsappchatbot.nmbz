def test_send_and_verify_otp(client):
    r = client.post("/auth/otp/send", json={"phone": "+263771234567"})
    assert r.status_code == 200
    assert r.json()["status"] == "sent"

    r2 = client.post("/auth/otp/verify", json={"phone": "+263771234567", "otp": "123456"})
    assert r2.status_code == 200
    assert r2.json()["status"] == "verified"


def test_login_returns_token(client):
    r = client.post("/auth/login", json={"phone": "+263771234567", "pin": "0000"})
    assert r.status_code == 200
    body = r.json()
    assert "access_token" in body
