import json
from pathlib import Path


class TokenManager:

    TOKEN_FILE = Path("data/token.json")

    @classmethod
    def save(cls, token_data):

        cls.TOKEN_FILE.parent.mkdir(parents=True, exist_ok=True)

        with open(cls.TOKEN_FILE, "w") as f:
            json.dump(token_data, f, indent=4)

    @classmethod
    def load(cls):

        if not cls.TOKEN_FILE.exists():
            return None

        with open(cls.TOKEN_FILE, "r") as f:
            return json.load(f)
