from utilities.api_client import APIClient
from config.config import BASE_URL
api=APIClient(BASE_URL)
def test_create_user():
     payload = {
        "name": "lavanya",
        "job": "Automation tester"
    }

     response = api.send_request(
        method="POST",
        endpoint="/users",
        payload=payload
    )

     assert response.status_code == 200
     response_json = response.json()
     assert response_json["name"] == "lavanya"
     assert "application/json" in response.headers["content-type"]

     assert response.elapsed.total_seconds() < 5

     print(response_json)