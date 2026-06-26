import requests


class OllamaClient:
    def __init__(self, model="llama3.1:8b"):
        self.model = model
        self.url = "http://localhost:11434/api/generate"

    def ask(self, prompt):
        response = requests.post(
            self.url,
            json={
                "model": self.model,
                "prompt": prompt,
                "stream": False
            }
        )

        response.raise_for_status()

        return response.json()["response"]


if __name__ == "__main__":
    client = OllamaClient()

    answer = client.ask(
        "Who is the Prime Minister of India? Answer in one sentence."
    )

    print("\nAI Response:\n")
    print(answer)