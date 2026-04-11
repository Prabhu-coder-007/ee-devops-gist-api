from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock
import requests
from app.main import app

client = TestClient(app)

def test_get_gists_success():
    # Mocking the external API call
    with patch('requests.get') as mock_get:
        mock_get.return_value.status_code = 200
        mock_get.return_value.json.return_value = [{"id": "123", "description": "test gist"}]

        response = client.get("/gists/octocat")

        assert response.status_code == 200
        assert isinstance(response.json(), list)
        assert response.json()[0]["id"] == "123"

def test_user_not_found():
    with patch('requests.get') as mock_get:
        mock_get.return_value.status_code = 404

        response = client.get("/gists/nonexistentuser")
        assert response.status_code == 404

# --- 400 series error tests ---

def test_github_rate_limit_returns_502():
    """GitHub 403 (rate limited) should surface as 502 Bad Gateway."""
    with patch('requests.get') as mock_get:
        mock_get.return_value.status_code = 403
        mock_get.return_value.raise_for_status.side_effect = requests.exceptions.HTTPError("403 Forbidden")

        response = client.get("/gists/octocat")

        assert response.status_code == 502
        assert "GitHub API Error" in response.json()["detail"]

def test_github_unprocessable_entity_returns_502():
    """GitHub 422 (unprocessable entity) should surface as 502 Bad Gateway."""
    with patch('requests.get') as mock_get:
        mock_get.return_value.status_code = 422
        mock_get.return_value.raise_for_status.side_effect = requests.exceptions.HTTPError("422 Unprocessable Entity")

        response = client.get("/gists/octocat")

        assert response.status_code == 502
        assert "GitHub API Error" in response.json()["detail"]

# --- 500 series error tests ---

def test_github_internal_server_error_returns_502():
    """GitHub 500 should surface as 502 Bad Gateway."""
    with patch('requests.get') as mock_get:
        mock_get.return_value.status_code = 500
        mock_get.return_value.raise_for_status.side_effect = requests.exceptions.HTTPError("500 Internal Server Error")

        response = client.get("/gists/octocat")

        assert response.status_code == 502
        assert "GitHub API Error" in response.json()["detail"]

def test_github_service_unavailable_returns_502():
    """GitHub 503 should surface as 502 Bad Gateway."""
    with patch('requests.get') as mock_get:
        mock_get.return_value.status_code = 503
        mock_get.return_value.raise_for_status.side_effect = requests.exceptions.HTTPError("503 Service Unavailable")

        response = client.get("/gists/octocat")

        assert response.status_code == 502
        assert "GitHub API Error" in response.json()["detail"]

def test_connection_timeout_returns_502():
    """A network timeout should surface as 502 Bad Gateway."""
    with patch('requests.get') as mock_get:
        mock_get.side_effect = requests.exceptions.Timeout("Connection timed out")

        response = client.get("/gists/octocat")

        assert response.status_code == 502
        assert "GitHub API Error" in response.json()["detail"]

def test_connection_error_returns_502():
    """A network connection error should surface as 502 Bad Gateway."""
    with patch('requests.get') as mock_get:
        mock_get.side_effect = requests.exceptions.ConnectionError("Connection refused")

        response = client.get("/gists/octocat")

        assert response.status_code == 502
        assert "GitHub API Error" in response.json()["detail"]
