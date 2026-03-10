import pytest

from utils.api_client import ApiClient

@pytest.fixture(scope="module")
def api_client():
    return ApiClient()

def test_get_users(api_client):
    params = {}
    response = api_client.get("api/users", params)
    assert response.status_code == 200
    assert len(response.json()) > 1
    print(response.json())

