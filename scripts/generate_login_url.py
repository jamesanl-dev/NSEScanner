import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("UPSTOX_API_KEY")
redirect_uri = os.getenv("UPSTOX_REDIRECT_URI")

login_url = (
    "https://api.upstox.com/v2/login/authorization/dialog"
    f"?response_type=code"
    f"&client_id={api_key}"
    f"&redirect_uri={redirect_uri}"
)

print("\nOpen this URL in your browser:\n")
print(login_url)
