import upstox_client

from app.broker.token_manager import TokenManager


class UpstoxClient:

    def __init__(self):

        token_data = TokenManager.load()

        if token_data is None:
            raise Exception("Access token not found.")

        configuration = upstox_client.Configuration()
        configuration.access_token = token_data["access_token"]

        api_client = upstox_client.ApiClient(configuration)

        self.user_api = upstox_client.UserApi(api_client)

    def get_profile(self):

        return self.user_api.get_profile("2.0").to_dict()
