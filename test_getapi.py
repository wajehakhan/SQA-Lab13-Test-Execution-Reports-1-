
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_get_post_returns_200():
    response = requests.get(f"{BASE_URL}/posts/1")
    assert response.status_code == 200

def test_get_post_has_title():
    response = requests.get(f"{BASE_URL}/posts/1")
    data = response.json()
    assert "title" in data

def test_get_post_has_userid():
    response = requests.get(f"{BASE_URL}/posts/1")
    data = response.json()
    assert "userId" in data