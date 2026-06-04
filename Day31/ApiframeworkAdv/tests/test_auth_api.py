from utilities.api_client import APIClient
from config.config import BASE_URL
api=APIClient(BASE_URL)
def test_authenticated_get_request():
    headers = {
        "Content-Type": "application/json"
    }

    response = api.send_request(
        method="GET",
        endpoint="/users?page=2",
        headers=headers
    )

    assert response.status_code == 401
