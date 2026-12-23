import requests

def ask_brain(prompt: str, model: str = "llama3.2") -> str:
    try:
        resp = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": model,
                "prompt": f"Reply in 1-2 short spoken sentences: {prompt}",
                "stream": False,
            },
            timeout=20,
        )
        resp.raise_for_status()
        return resp.json().get("response", "").strip() or "No response."
    except requests.RequestException:
        return "Local model isn't running yet, so I can only run local commands."
