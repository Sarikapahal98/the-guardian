"""Turn place names into coordinates using Nominatim."""
import requests

NOMINATIM_URL = "https://nominatim.openstreetmap.org/search"
HEADERS = {
    "User-Agent": "the-guardian/0.1 (https://github.com/sarikapahal98/the-guardian)"
}
TIMEOUT_SECONDS = 10


class GeocodingError(Exception):
    """A place name could not be turned into coordinates."""


def geocode(place_name):
    """Return (lat, lon) as floats for the best match of place_name."""
    if not place_name or not place_name.strip():
        raise GeocodingError("Please enter a place name.")

    params = {"q": place_name.strip(), "format": "jsonv2", "limit": 1}
    try:
        response = requests.get(
            NOMINATIM_URL,
            params=params,
            headers=HEADERS,
            timeout=TIMEOUT_SECONDS,
        )
        response.raise_for_status()
        results = response.json()
    except requests.Timeout as error:
        raise GeocodingError("The map service took too long.") from error
    except requests.HTTPError as error:
        status = error.response.status_code
        raise GeocodingError(f"Map service refused: HTTP {status}.") from error
    except requests.RequestException as error:
        raise GeocodingError("Could not use the map service.") from error

    if not results:
        raise GeocodingError(f"Place not found: {place_name}")

    best = results[0]
    return float(best["lat"]), float(best["lon"])
