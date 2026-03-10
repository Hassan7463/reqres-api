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

