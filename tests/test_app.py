from app import app


def test_home_and_health():
    client = app.test_client()
    res_home = client.get("/")
    assert res_home.status_code == 200

    res_health = client.get("/health")
    assert res_health.status_code == 200
    assert res_health.get_json() == {"status": "ok"}
