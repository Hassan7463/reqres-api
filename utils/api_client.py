import requests
import reports

class ApiClient:
    BASE_URL = "https://reqres.in/"
    def __init__(self):
        self.headers = {
            'Content-Type': 'application/json',
            'x-api-key': 'reqres_83d2655c82244babaa38678923fae75c'
        }

    def get(self, endpoint, params):
        url = self.BASE_URL + endpoint
        response = requests.get(url, headers=self.headers, params=params)
        return response

    def post(self, endpoint, payload):
        url = self.BASE_URL + endpoint
        response_push = requests.post(url, json=payload, headers=self.headers)
        return response_push

    def put(self,endpoint, payload):
        url = self.BASE_URL + endpoint
        response_put = requests.put(url, json=payload, headers=self.headers)
        return response_put

    def delete(self,endpoint):
        url = self.BASE_URL + endpoint
        print("The url is: ", url)
        response_delete = requests.delete(url, headers=self.headers)
        return response_delete