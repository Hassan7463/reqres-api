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