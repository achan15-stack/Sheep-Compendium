from fastapi.testclient import TestClient

from main import app

client = TestClient(app)

def test_read_sheep():
    response = client.get("/sheep/1")
    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "name": "Spice",
        "breed": "Gotland",
        "sex": "ewe"
    }

def test_add_sheep():
    sheep_data = {
        "id": 7,
        "name": "babydoll",
        "breed": "something",
        "sex": "ewe"
    }

    response = client.post("/sheep/", json=sheep_data)

    assert response.status_code == 201

    assert response.json() == sheep_data

    get_response = client.get("/sheep/7")
    assert get_response.status_code == 200
    assert get_response.json() == sheep_data

def test_get_all_sheep():
    response = client.get("/sheep/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) >= 1

def test_update_sheep():
    updated_data = {
        "id": 1,
        "name": "Spice Updated",
        "breed": "Gotland",
        "sex": "ewe"
    }

    response = client.put("/sheep/1", json=updated_data)
    assert response.status_code == 200
    assert response.json() == updated_data

    get_response = client.get("/sheep/1")
    assert get_response.json()["name"] == "Spice Updated"

def test_delete_sheep():
    response = client.delete("/sheep/6")
    assert response.status_code == 200

    get_response = client.get("/sheep/6")
    assert get_response.status_code != 200