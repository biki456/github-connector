# GitHub Cloud Connector

A simple cloud connector to GitHub built with Python and FastAPI.

## Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/github-connector.git
cd github-connector
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure environment
Create a `.env` file in the root directory:
```
GITHUB_TOKEN=your_github_personal_access_token
```

### 4. Run the project
```bash
uvicorn main:app --reload
```

### 5. Open in browser
```
http://localhost:8000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/repos?username=xxx` | Fetch all repositories for a user |
| GET | `/list-issues?owner=xxx&repo=yyy` | List issues from a repository |
| POST | `/create-issue` | Create a new issue in a repository |
| GET | `/commits?owner=xxx&repo=yyy` | Fetch commits from a repository |

## Authentication

This project uses GitHub Personal Access Token (PAT) for authentication.
Token is stored securely in `.env` file and never hardcoded.

## Tech Stack
- Python
- FastAPI
- httpx
- python-dotenv