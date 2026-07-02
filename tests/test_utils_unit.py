"""Unit tests for generate_api_key — no live API calls."""

from unittest.mock import MagicMock, patch

import pytest

from igdbpy import generate_api_key
from igdbpy.utils import Token


def test_generate_api_key_success() -> None:
    mock_response = MagicMock()
    mock_response.json.return_value = {
        "access_token": "abc123",
        "expires_in": 5184000,
        "token_type": "bearer",
    }

    with patch("igdbpy.utils.requests.post", return_value=mock_response):
        token = generate_api_key("client_id", "client_secret")

    assert isinstance(token, Token)
    assert token.access_token == "abc123"
    assert token.expires_in == 5184000
    assert token.token_type == "bearer"


def test_generate_api_key_raises_on_error() -> None:
    mock_response = MagicMock()
    mock_response.raise_for_status.side_effect = Exception("400 Bad Request")

    with patch("igdbpy.utils.requests.post", return_value=mock_response):
        with pytest.raises(Exception, match="400 Bad Request"):
            generate_api_key("bad_id", "bad_secret")
