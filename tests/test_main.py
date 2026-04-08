from fastapi.testclient import TestClient
from unittest.mock import patch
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
