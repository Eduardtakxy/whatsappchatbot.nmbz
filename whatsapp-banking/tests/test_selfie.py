def test_selfie_verify_success(client):
    payload = {"image_url": "http://example.com/fake.jpg"}
    r = client.post("/selfie/verify", json=payload)
    assert r.status_code == 200
    body = r.json()
    assert body["verified"] is True
    assert body["confidence"] > 0.0


def test_selfie_missing(client):
    r = client.post("/selfie/verify", json={})
    assert r.status_code == 400
