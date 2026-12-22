import os
import requests
from dotenv import load_dotenv

load_dotenv()


def fetch_animal_data(name):
    key = os.getenv("API_KEY", "").strip()
    if not key:
        raise RuntimeError("API_KEY is not configured.")
    if not name.strip():
        return []
    try:
        response = requests.get(
            "https://api.api-ninjas.com/v1/animals",
            params={"name": name.strip()},
            headers={"X-Api-Key": key},
            timeout=10,
        )
        response.raise_for_status()
        data = response.json()
    except (requests.RequestException, ValueError):
        raise RuntimeError("The animal API is unavailable.") from None
    if not isinstance(data, list):
        raise RuntimeError("Unexpected response from the animal API.")
    return [animal for animal in data if isinstance(animal, dict)]
