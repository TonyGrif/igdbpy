import os

import pytest

from igdbpy import IgdbWrapper


@pytest.fixture
def wrapper():
    return IgdbWrapper(os.getenv("CLIENT_ID"), os.getenv("ACCESS_TOKEN"))


class TestIgdbWrapper:
    def test_init(self, wrapper):
        assert wrapper.client_id is not None
        assert wrapper.access_token is not None
