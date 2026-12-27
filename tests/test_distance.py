from unittest.mock import Mock, patch

import pytest
import requests

from app.routing.distance import HEADERS, GeocodingError, geocode

# Where geocode() looks up requests.get
GET = "app.routing.distance.requests.get"


def test_geocode_returns_floats():
    fake = Mock()
    fake.json.return_value = [{"lat": "30.73", "lon": "76.77"}]

    with patch(GET, return_value=fake) as mock_get:
        assert geocode("Chandigarh") == (30.73, 76.77)

    assert mock_get.call_args.kwargs["headers"] == HEADERS
    assert mock_get.call_args.kwargs["timeout"] > 0


def test_geocode_place_not_found():
    fake = Mock()
    fake.json.return_value = []

    with patch(GET, return_value=fake):
        with pytest.raises(GeocodingError, match="not found"):
            geocode("zzzz")


def test_geocode_timeout():
    with patch(GET, side_effect=requests.Timeout):
        with pytest.raises(GeocodingError, match="too long"):
            geocode("Delhi")


def test_geocode_rate_limited():
    fake = Mock()
    fake.raise_for_status.side_effect = requests.HTTPError(
        response=Mock(status_code=429)
    )

    with patch(GET, return_value=fake):
        with pytest.raises(GeocodingError, match="HTTP 429"):
            geocode("Delhi")


def test_geocode_blank_name_makes_no_request():
    with patch(GET) as mock_get:
        with pytest.raises(GeocodingError):
            geocode("   ")

    mock_get.assert_not_called()