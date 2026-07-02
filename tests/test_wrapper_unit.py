"""Unit tests for IgdbWrapper — no live API calls."""

from unittest.mock import MagicMock, patch

import pytest

from igdbpy import IgdbWrapper


@pytest.fixture
def wrapper() -> IgdbWrapper:
    return IgdbWrapper("test_client_id", "test_access_token")


def test_init(wrapper: IgdbWrapper) -> None:
    assert wrapper.client_id == "test_client_id"
    assert wrapper.access_token == "test_access_token"
    assert wrapper.timeout == 3


def test_generic_header(wrapper: IgdbWrapper) -> None:
    header = wrapper._generic_header()
    assert header["Client-ID"] == "test_client_id"
    assert header["Authorization"] == "Bearer test_access_token"
    assert header["Accept"] == "application/json"


def test_make_request_success(wrapper: IgdbWrapper) -> None:
    mock_response = MagicMock()
    mock_response.json.return_value = [{"id": 1, "name": "Test Game"}]

    with patch("igdbpy.wrapper.requests.post", return_value=mock_response) as mock_post:
        result = wrapper.make_request("games", "fields name;")

    mock_post.assert_called_once_with(
        "https://api.igdb.com/v4/games",
        data="fields name;",
        headers=wrapper._generic_header(),
        timeout=3,
    )
    mock_response.raise_for_status.assert_called_once()
    assert result == [{"id": 1, "name": "Test Game"}]


def test_make_request_raises_on_error(wrapper: IgdbWrapper) -> None:
    mock_response = MagicMock()
    mock_response.raise_for_status.side_effect = Exception("401 Unauthorized")

    with patch("igdbpy.wrapper.requests.post", return_value=mock_response):
        with pytest.raises(Exception, match="401 Unauthorized"):
            wrapper.make_request("games", "fields name;")


def test_request_game_delegates(wrapper: IgdbWrapper) -> None:
    with patch.object(wrapper, "make_request", return_value=[]) as mock_make:
        wrapper.request_game("fields name;")

    mock_make.assert_called_once_with("games", "fields name;")
