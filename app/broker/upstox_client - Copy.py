import os
from dotenv import load_dotenv

load_dotenv()


class UpstoxClient:

    def __init__(self):
        self.api_key = os.getenv("UPSTOX_API_KEY")
        self.api_secret = os.getenv("UPSTOX_API_SECRET")
        self.redirect_uri = os.getenv("UPSTOX_REDIRECT_URI")

    def validate(self):

        print("API Key      :", "Loaded" if self.api_key else "Missing")
        print("API Secret   :", "Loaded" if self.api_secret else "Missing")
        print("Redirect URI :", self.redirect_uri)
