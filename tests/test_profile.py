import json

from app.broker.upstox_client import UpstoxClient

client = UpstoxClient()

profile = client.get_profile()

print(json.dumps(profile, indent=4))
