import pytest
from utils.api_client_jsonplaceholder import APIClientJsonPlaceholder

@pytest.fixture(scope="module")
def api_client_json_placeholder():
    api_client_json_place_holder = APIClientJsonPlaceholder()
    return api_client_json_place_holder

def test_get_all_posts(api_client_json_placeholder):
    response_get_all_posts = api_client_json_placeholder.get(endpoint="/posts")
    assert response_get_all_posts.status_code == 200

def test_get_post_by_id(api_client_json_placeholder):
    response_get_post_by_id = api_client_json_placeholder.get(endpoint="/posts/1")
    assert response_get_post_by_id.status_code == 200
    assert response_get_post_by_id.json()["id"] == 1

def test_get_comments_of_post_one(api_client_json_placeholder):
    response_get_comments_of_post_one = api_client_json_placeholder.get(endpoint="/posts/1/comments")
    assert response_get_comments_of_post_one.status_code == 200
    assert response_get_comments_of_post_one.json()[0]["id"] == 1
    assert response_get_comments_of_post_one.json()[0]["name"] == "id labore ex et quam laborum"

def test_get_comments_by_post_id(api_client_json_placeholder):
    response_get_comments_by_post_id = api_client_json_placeholder.get(endpoint="/comments?postsId=1")
    assert response_get_comments_by_post_id.status_code == 200
    assert response_get_comments_by_post_id.json()[0]["id"] == 1
    assert response_get_comments_by_post_id.json()[0]["name"] == "id labore ex et quam laborum"

def test_create_a_post(api_client_json_placeholder):
    payload = {
        "title": "foo",
        "body": "bar",
        "userId": 1
    }
    response_create_user = api_client_json_placeholder.post("/posts", payload)
    assert response_create_user.status_code == 201
    print(response_create_user.json())
    assert response_create_user.json()["id"] == 101

def test_update_a_post(api_client_json_placeholder):
    payload = {
        "title": "foo2",
        "body": "bar2",
        "userId": 1
    }
    response_create_user = api_client_json_placeholder.put("/posts/1", payload)
    assert response_create_user.status_code == 200
    print(response_create_user.json())
    assert response_create_user.json()["title"] == "foo2"
    assert response_create_user.json()["body"] == "bar2"

def test_update_a_field_of_post(api_client_json_placeholder):
    # PATCH updates only the fields that are provided in the request.
    payload = {
        "body": "This is the test body",
    }
    response_update_a_field = api_client_json_placeholder.patch("/posts/1", payload)
    assert response_update_a_field.status_code == 200
    print(response_update_a_field.json())
    assert response_update_a_field.json()["id"] == 1
    assert response_update_a_field.json()["body"] == "This is the test body"


def test_delete_a_post(api_client_json_placeholder):
    response_update_a_field = api_client_json_placeholder.delete("/posts/1")
    assert response_update_a_field.status_code == 200
    print(response_update_a_field.json())
    assert len(response_update_a_field.json()) == 0