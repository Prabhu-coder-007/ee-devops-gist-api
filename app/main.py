from fastapi import FastAPI, HTTPException
import requests

app = FastAPI(title="GitHub Gist Fetcher")

#GITHUB_API_URL = "https://github.com/{username}/gists"

GITHUB_API_URL = "https://api.github.com/users/{username}/gists"

@app.get("/gists/{username}")
def get_gists(username: str):
    try:
        response = requests.get(GITHUB_API_URL.format(username=username), timeout=10)

        # Handle GitHub-specific errors
        if response.status_code == 404:
            raise HTTPException(status_code=404, detail="User not found")

        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=502, detail=f"GitHub API Error: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)
