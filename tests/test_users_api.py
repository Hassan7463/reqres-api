import pytest

from utils.api_client import ApiClient

@pytest.fixture(scope="module")
def api_client():
    return ApiClient()

def test_get_users(api_client):
    params = {}
    response = api_client.get("api/users", params)
    assert response.status_code == 200
    assert len(response.json()) > 0
    print(response.json())

def test_create_user(api_client):
    payload = {
        "email": "eve.holt@reqres.in",
        "password": "pistol",
    }
    response_create_user = api_client.post("/api/register", payload)
    print(response_create_user.status_code)
    assert response_create_user.status_code == 200
    assert len(response_create_user.json()) > 0
    print(response_create_user.json())
    assert response_create_user.json()["id"] == 4

def test_update_user(api_client):
    payload = {
            "name": "morpheus",
            "job": "zion resident"
    }
    response_update_user = api_client.put("api/users/4", payload)
    print(response_update_user.json())
    assert response_update_user.status_code == 200
    assert len(response_update_user.json()) > 0
    assert response_update_user.json()["name"] == "morpheus"
    assert response_update_user.json()["job"] == "zion resident"

def test_delete_user(api_client):
    response_delete_user = api_client.delete("api/users/4")
    assert response_delete_user.status_code == 204