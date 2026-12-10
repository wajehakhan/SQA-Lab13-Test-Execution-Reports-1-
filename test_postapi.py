
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_create_post_returns_201():
    data = {
        "title": "SQA Lab 13",
        "body": "Testing POST API",
        "userId": 1
    }

    response = requests.post(
        f"{BASE_URL}/posts",
        json=data
    )

    assert response.status_code == 201

def test_create_post_has_title():
    data = {
        "title": "SQA Lab 13",
        "body": "Testing POST API",
        "userId": 1
    }

    response = requests.post(
        f"{BASE_URL}/posts",
        json=data
    )

    assert response.json()["title"] == "SQA Lab 13"

def test_create_post_has_id():
    data = {
        "title": "SQA Lab 13",
        "body": "Testing POST API",
        "userId": 1
    }

    response = requests.post(
        f"{BASE_URL}/posts",
        json=data
    )

    assert "id" in response.json()