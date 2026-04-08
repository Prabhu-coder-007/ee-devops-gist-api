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