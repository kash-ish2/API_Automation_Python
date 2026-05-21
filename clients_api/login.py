import requests
from config import BASE_URL

class AuthClient:

    def create_token(self, username="admin", password="password123"):
        payload = {
            "username": username,
            "password": password
        }

        response = requests.post(BASE_URL + "/auth", json=payload)
        return response