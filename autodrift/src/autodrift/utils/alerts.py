import requests


def send_webhook(url: str, payload: dict):
    response = requests.post(url, json=payload, timeout=5)
    response.raise_for_status()