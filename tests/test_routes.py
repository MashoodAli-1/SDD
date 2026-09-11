import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_privacy_route(client):
    """Test that the /privacy route returns a 200 OK status."""
    response = client.get('/privacy')
    assert response.status_code == 200
