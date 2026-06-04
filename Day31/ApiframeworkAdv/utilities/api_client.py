import requests
import time
class APIClient:
    def __init__(self,base_url):
        self.base_url=base_url
    def send_request(
            self,
            method,
            endpoint,payload=None,
            headers=None,
            auth=None):
        url=f"{self.base_url}{endpoint}"
        start_time=time.time()
        response=requests.request(
            method=method,
            url=url,
            json=payload,
            headers=headers,
            auth=auth
        )
        end_time=time.time()
        response.response_time=end_time-start_time
        return response