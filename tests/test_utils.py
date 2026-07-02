import os

import pytest
from requests.exceptions import HTTPError

from igdbpy import generate_api_key


@pytest.mark.live
def test_api_key_success():
    res = generate_api_key(os.getenv("CLIENT_ID"), os.getenv("CLIENT_SECRET"))
    assert res.access_token is not None
    assert res.expires_in > 0
    assert res.token_type is not None


@pytest.mark.live
def test_api_key_fail():
    with pytest.raises(HTTPError):
        generate_api_key("no", "still_no")
