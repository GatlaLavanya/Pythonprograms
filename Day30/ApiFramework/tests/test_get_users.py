from utilities.api_client import APIClient
from config.config import BASE_URL

api = APIClient(BASE_URL)

def test_get_users():
   response=api.get_request("/users?page=2")
   assert response.status_code == 200
   response_json=response.json()
   assert response_json["page"] == 2
   print(response_json)
