import requests

class APIClientJsonPlaceholder:
    def __init__(self):
        self.BASE_URL = "https://jsonplaceholder.typicode.com/"
        self.headers = {
            "Content-Type": "application/json"
        }

    def get(self, endpoint):
        url = self.BASE_URL + endpoint
        response_get = requests.get(url, headers=self.headers)
        return response_get

    def post(self, endpoint, payload):
        url = self.BASE_URL + endpoint
        response_post = requests.post(url, json=payload, headers=self.headers)
        return response_post

    def put(self, endpoint, payload):
        url = self.BASE_URL + endpoint
        response_put = requests.put(url, json=payload, headers=self.headers)
        return response_put

    def patch(self, endpoint, payload):
        url = self.BASE_URL + endpoint
        response_put = requests.patch(url, json=payload, headers=self.headers)
        return response_put

    def delete(self, endpoint):
        url = self.BASE_URL + endpoint
        response_delete = requests.delete(url, headers=self.headers)
        return response_delete