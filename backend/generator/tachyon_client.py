import requests, os

class TachyonClient:
    def __init__(self):
        self.base_url = "https://apigw-unt.westang.net/action/opener/service/chat/completions"
        self.api_key = os.getenv("TACHYON_API_KEY")

    def generate(self, prompt: str):
        headers = {"Authorization": f"Bearer {self.api_key}"}
        resp = requests.post(self.base_url, headers=headers, json={"prompt": prompt})
        return resp.json()
