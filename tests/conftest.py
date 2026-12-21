import pytest

from app import create_app


@pytest.fixture
def app():
    """Build a fresh app for each test, so tests never share state."""
    app = create_app()
    app.config.update(TESTING=True)
    return app


@pytest.fixture
def client(app):
    """A fake browser bound to that app."""
    return app.test_client()

