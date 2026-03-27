from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(
    title="GitHub Cloud Connector",
    description="A simple cloud connector to GitHub API",
    version="1.0.0"
)

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
GITHUB_API_URL = "https://api.github.com"

headers = {
    "Authorization": f"Bearer {GITHUB_TOKEN}",
    "Accept": "application/vnd.github+json"
}

class IssueRequest(BaseModel):
    owner: str
    repo: str
    title: str
    body: str = ""


@app.get("/")
def root():
    return {"message": "GitHub Cloud Connector is running!"}


@app.get("/repos")
async def get_repos(username: str):
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{GITHUB_API_URL}/users/{username}/repos",
            headers=headers
        )
    if response.status_code != 200:
        raise HTTPException(status_code=response.status_code, detail=response.json())
    repos = response.json()
    return [
        {
            "name": r["name"],
            "description": r["description"],
            "stars": r["stargazers_count"],
            "url": r["html_url"],
            "private": r["private"]
        }
        for r in repos
    ]


@app.get("/list-issues")
async def list_issues(owner: str, repo: str):
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{GITHUB_API_URL}/repos/{owner}/{repo}/issues",
            headers=headers
        )
    if response.status_code != 200:
        raise HTTPException(status_code=response.status_code, detail=response.json())
    issues = response.json()
    return [
        {
            "id": i["number"],
            "title": i["title"],
            "state": i["state"],
            "url": i["html_url"]
        }
        for i in issues
    ]


@app.post("/create-issue")
async def create_issue(issue: IssueRequest):
    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{GITHUB_API_URL}/repos/{issue.owner}/{issue.repo}/issues",
            headers=headers,
            json={"title": issue.title, "body": issue.body}
        )
    if response.status_code != 201:
        raise HTTPException(status_code=response.status_code, detail=response.json())
    data = response.json()
    return {
        "message": "Issue created successfully!",
        "issue_url": data["html_url"]
    }


@app.get("/commits")
async def get_commits(owner: str, repo: str):
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{GITHUB_API_URL}/repos/{owner}/{repo}/commits",
            headers=headers
        )
    if response.status_code != 200:
        raise HTTPException(status_code=response.status_code, detail=response.json())
    commits = response.json()
    return [
        {
            "sha": c["sha"][:7],
            "message": c["commit"]["message"],
            "author": c["commit"]["author"]["name"],
            "date": c["commit"]["author"]["date"]
        }
        for c in commits
    ]