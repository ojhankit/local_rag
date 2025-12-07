import requests

def chat(prompt, model="llama3.1"):
    url = "http://localhost:11434/api/chat"
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}]
    }
    r = requests.post(url, json=payload)
    return r.json()["message"]["content"]
