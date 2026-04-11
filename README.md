# GitHub Gist Fetcher Service

A production-ready microservice built for the Equal Experts DevOps/Operability assessment. This service retrieves public GitHub Gists for any given username.

## 🚀 Quick Start (Docker)

The easiest way to run the application is using Docker:

1. **Build the image**:
   ```bash
   docker build -t gist-app .
   
2. **Run the container**:
   ```bash
   docker run -p 8080:8080 gist-app
   
3. **Access the API**:
   Open http://localhost:8080/gists/octocat in your browser.

## 🧪 Testing 
Automated tests are included to verify API behavior and error handling.
   1. Install dependencies:
      ```bash
      pip install -r requirements.txt

   2. Run pytest
      ```bash
      python -m pytest

Note: Tests use unittest.mock to ensure they are deterministic and do not hit GitHub API rate limits.

### Test coverage

| Test | Scenario | Expected response |
|------|----------|-------------------|
| `test_get_gists_success` | GitHub returns 200 with a list of gists | `200 OK` with gist list |
| `test_user_not_found` | GitHub returns 404 (unknown username) | `404 Not Found` |
| `test_github_rate_limit_returns_502` | GitHub returns 403 (rate limit exceeded) | `502 Bad Gateway` |
| `test_github_unprocessable_entity_returns_502` | GitHub returns 422 (invalid request) | `502 Bad Gateway` |
| `test_github_internal_server_error_returns_502` | GitHub returns 500 | `502 Bad Gateway` |
| `test_github_service_unavailable_returns_502` | GitHub returns 503 | `502 Bad Gateway` |
| `test_connection_timeout_returns_502` | Network request times out | `502 Bad Gateway` |
| `test_connection_error_returns_502` | Network connection refused | `502 Bad Gateway` |


## 🛠 Design Decisions & Operability

This project follows "Clean Engineering" and "Operability" best practices:

**Framework:** Built with FastAPI for high performance, asynchronous capabilities, and built-in validation.

**Security:**
The Dockerfile uses a non-root user (myuser) to run the application, following the principle of least privilege.
Uses a slim base image (python:3.11-slim) to reduce the attack surface and image size.

**Reliability:** Implemented robust error handling (502 Bad Gateway for upstream issues and 404 for missing users).

**Docker Efficiency:** Used Layer Caching by copying requirements.txt separately, ensuring faster rebuilds when code changes.

**Logging:** Enabled PYTHONUNBUFFERED in Docker to ensure logs are streamed in real-time for better observability.

601_Git!!

## 📁 Project Structure

**app/:** Main application logic.
**tests/:** Automated test suite.
**Dockerfile:** Containerization logic with security best practices.
**.dockerignore:** Ensures local environment files are not leaked into the image.