from utilities.api_client import APIClient
from config.config import BASE_URL

api = APIClient(BASE_URL)


def test_get_users():
    headers = {
    "Content-Type": "application/json"
}

    response = api.send_request(
    method="POST",
    endpoint="/users",
    #payload=payload,
    #headers=headers
)

    # ✅ Status code validation
    assert response.status_code == 200

    # ✅ Convert response to JSON
    response_json = response.json()

    # ✅ Validate page number
    assert response_json["page"] == 2

    # ✅ Validate response contains users data
    assert "data" in response_json
    assert len(response_json["data"]) > 0

    # ✅ Validate content type
    assert "application/json" in response.headers["Content-Type"]

    # ✅ Validate response time
    assert response.elapsed.total_seconds() < 5

    print(response_json)
