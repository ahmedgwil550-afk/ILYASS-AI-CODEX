import os
import requests

class ModelClient:
    def __init__(self):
        self.base_url = os.getenv("MODEL_BASE_URL", "").rstrip("/")
        self.api_key = os.getenv("MODEL_API_KEY", "")
        self.model = os.getenv("MODEL_NAME", "")

    def chat(self, messages):
        if not self.base_url or not self.api_key or not self.model:
            raise RuntimeError(
                "Configure MODEL_BASE_URL, MODEL_API_KEY and MODEL_NAME in .env."
            )
        response = requests.post(
            self.base_url + "/chat/completions",
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            json={"model": self.model, "messages": messages, "temperature": 0.2},
            timeout=120,
        )
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]
