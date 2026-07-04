import os
import requests
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))
from dotenv import load_dotenv
from app.broker.token_manager import TokenManager

load_dotenv()

url = "https://api.upstox.com/v2/login/authorization/token"

payload = {
    "code": os.getenv("UPSTOX_AUTH_CODE"),
    "client_id": os.getenv("UPSTOX_API_KEY"),
    "client_secret": os.getenv("UPSTOX_API_SECRET"),
    "redirect_uri": os.getenv("UPSTOX_REDIRECT_URI"),
    "grant_type": "authorization_code"
}

headers = {
    "accept": "application/json",
    "Content-Type": "application/x-www-form-urlencoded"
}

response = requests.post(url, data=payload, headers=headers)

print("Status Code:", response.status_code)
if response.status_code == 200:

    token_data = response.json()

    TokenManager.save(token_data)

    print("Access Token saved successfully.")

else:

    print(response.text)
