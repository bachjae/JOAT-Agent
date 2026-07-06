import requests
import json

class LLMManager:
    def __init__(self, model_name="gemma:2b", host="http://localhost:11434"):
        self.model_name = model_name
        self.host = host
        self.api_url = f"{self.host}/api/generate"

        # Keep a simple conversation history
        self.system_prompt = (
            "You are JOAT (Jack Of All Trades), a helpful, concise, and capable AI desktop assistant. "
            "Respond naturally and conversationally. Do not use formatting like markdown asterisks or code blocks "
            "unless explicitly asked, as your response will be read aloud via Text-to-Speech."
        )

    def query(self, prompt: str) -> str:
        """
        Sends a query to the local Ollama instance and returns the response.
        """
        print(f"[LLM] Querying {self.model_name}...")

        # We append the system prompt and the user's prompt
        full_prompt = f"{self.system_prompt}\n\nUser: {prompt}\nJOAT:"

        payload = {
            "model": self.model_name,
            "prompt": full_prompt,
            "stream": False
        }

        try:
            response = requests.post(self.api_url, json=payload, timeout=60)
            response.raise_for_status()
            result = response.json()
            return result.get("response", "").strip()
        except requests.exceptions.RequestException as e:
            print(f"[LLM] Error connecting to Ollama: {e}")
            return "I'm having trouble connecting to my brain. Is Ollama running?"

if __name__ == "__main__":
    llm = LLMManager()
    response = llm.query("What can you do?")
    print(f"Response: {response}")
