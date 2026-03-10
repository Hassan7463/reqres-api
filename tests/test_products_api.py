from utils.api_client import ApiClient
import pytest

@pytest.fixture(scope="module")
def api_client():
    return ApiClient()

def test_get_products(api_client):
    params = {
        'page': 1,
        'per_page': 3,
    }
    response = api_client.get("api/products",params)
    print(response.json())
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_create_product(api_client):
    payload = {
        "id": 1,
        "name": "proplean",
        "year": 2026,
        "color": "#98B2D1",
        "pantone_value": "15-4020"
    }
    response_create_product = api_client.post("api/products", payload)
    assert response_create_product.status_code == 201
    assert len(response_create_product.json()) > 0
    assert response_create_product.json()["name"] == "proplean"
    assert response_create_product.json()["year"] == 2026

def test_update_product(api_client):
    payload = {
        "id": 1,
        "name": "proplean updated",
        "year": 2027,
        "color": "#98B2D1",
        "pantone_value": "15-4020"
    }
    response_update_product = api_client.put("api/products/1", payload)
    assert response_update_product.status_code == 200
    assert len(response_update_product.json()) > 0
    assert response_update_product.json()["name"] == "proplean updated"
    assert response_update_product.json()["year"] == 2027

def test_delete_product(api_client):
    response_delete_product = api_client.delete("api/products/1")
    assert response_delete_product.status_code == 204
