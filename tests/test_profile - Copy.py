import json
import upstox_client

from app.broker.token_manager import TokenManager

token_data = TokenManager.load()

if token_data is None:
    raise Exception("No token found. Run get_access_token.py first.")

configuration = upstox_client.Configuration()
configuration.access_token = token_data["access_token"]

client = upstox_client.ApiClient(configuration)

user_api = upstox_client.UserApi(client)

response = user_api.get_profile("2.0")

print(json.dumps(response.to_dict(), indent=4))
