import os

import httpx


class ModelClient:
    def __init__(self):
        self.base_url = os.getenv("MODEL_BASE_URL", "").rstrip("/")
        self.model = os.getenv("MODEL_NAME", "")
        self.api_key = os.getenv("MODEL_API_KEY", "")
        self.enabled = bool(self.base_url and self.model)

    async def chat(self, system: str, user: str) -> str:
        if not self.enabled:
            return (
                "DEMO MODE: No model endpoint is configured.\n\n"
                "Suggested workflow:\n"
                "1. Inspect relevant project files.\n"
                "2. Identify the smallest safe change.\n"
                "3. Propose a patch for human review.\n"
                "4. Run tests after approval."
            )

        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
            "temperature": 0.2,
        }
        async with httpx.AsyncClient(timeout=90) as client:
            response = await client.post(
                f"{self.base_url}/chat/completions",
                headers=headers,
                json=payload,
            )
            response.raise_for_status()
            data = response.json()
        return data["choices"][0]["message"]["content"]
