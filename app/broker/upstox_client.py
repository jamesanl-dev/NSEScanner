import upstox_client

from app.broker.token_manager import TokenManager


class UpstoxClient:

    def __init__(self):

        token = TokenManager.load()

        if token is None:
            raise Exception("Access token not found.")

        configuration = upstox_client.Configuration()
        configuration.access_token = token["access_token"]

        self.client = upstox_client.ApiClient(configuration)

        self.user_api = upstox_client.UserApi(self.client)

    def get_profile(self):

        return self.user_api.get_profile("2.0").to_dict()
