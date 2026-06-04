import requests

class APIClient:
    def __init__(self, base_url):
        self.base_url = base_url

    def get_request(self, endpoint):
        return requests.get(f"{self.base_url}{endpoint}")

    def post_request(self, endpoint, payload):
        return requests.post(f"{self.base_url}{endpoint}", json=payload)
