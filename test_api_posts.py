import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_posts_returns_200():
    response = requests.get(f"{BASE_URL}/posts", timeout=10)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list) and len(data) > 0


def test_get_single_post_schema():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)
    assert response.status_code == 200
    body = response.json()
    assert {"userId", "id", "title", "body"} <= set(body.keys())


def test_create_post_returns_201():
    payload = {"title": "QA smoke check", "body": "pytest API test", "userId": 1}
    response = requests.post(f"{BASE_URL}/posts", json=payload, timeout=10)
    assert response.status_code == 201
    assert response.json()["title"] == "QA smoke check"


def test_nonexistent_post_returns_404():
    response = requests.get(f"{BASE_URL}/posts/999999", timeout=10)
    assert response.status_code == 404
