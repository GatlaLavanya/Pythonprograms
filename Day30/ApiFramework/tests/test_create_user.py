from utilities.api_client import APIClient
from config.config import BASE_URL

api = APIClient(BASE_URL)

def test_create_user():
    payload = {
        "name": "lavanya",
        "job": "QA Automation engineer"
    }

    response = api.post_request("/users", payload)

    assert response.status_code == 201

    response_json = response.json()

    assert response_json["name"] == "lavanya"

    print(response_json)