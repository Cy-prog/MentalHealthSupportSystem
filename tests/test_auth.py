import json

def test_register(client):
    resp = client.post("/api/v1/auth/register", json={"email":"test@example.com","password":"123"})
    assert resp.status_code in [201, 400]  # 201 for first run, 400 if already exists



