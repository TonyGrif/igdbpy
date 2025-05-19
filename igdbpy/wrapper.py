"""This module defines the IGDB wrapper interface"""

from typing import Dict


class IgdbWrapper:
    """The main wrapper for the IGDB API

    Attributes:
        client_id: Your client ID
        access_token: Your generated access token
    """

    def __init__(self, client_id: str, access_token: str) -> None:
        """Constructor for the IgdbWrapper

        Args:
            client_id: Your client ID
            access_token: Your generated access token
        """
        self.client_id = client_id
        self.access_token = access_token

    def make_request(self, endpoint: str, field_query: str) -> Dict:
        """Make a custom request on the IGDB API

        Args:
            endpoint: Specific endpoint url to request
            field_query: The fields to gather and any filters placed on

        Throws:
            Request error on bad status code
        """
        raise NotImplementedError

    def request_game(self, field_query: str) -> Dict:
        """Make a request on the game endpoint

        Args:
            field_query: The fields to gather and any filters placed on

        Throws:
            Request error on bad status code
        """
        raise NotImplementedError
