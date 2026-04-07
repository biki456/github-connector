# 🔌 GitHub Cloud Connector

> A production-ready REST API built with **FastAPI** that connects to the GitHub API — fetch repos, list issues, create issues, and view commits for any user or repository.

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green?style=flat-square&logo=fastapi)
![GitHub API](https://img.shields.io/badge/GitHub_API-v3-black?style=flat-square&logo=github)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)
![Status](https://img.shields.io/badge/Status-Active-success?style=flat-square)

---

## 📌 What is this?

**GitHub Cloud Connector** is a lightweight backend service that acts as a middleware between your application and the GitHub REST API. It uses **async HTTP requests** (via `httpx`) and **secure token-based authentication** to expose clean, simplified endpoints for common GitHub operations.

Built for developers who want to integrate GitHub data into their own apps, dashboards, or portfolios without dealing with GitHub API complexity directly.

---

## ✨ Features

- 🔍 **Fetch all repositories** for any GitHub user
- 📋 **List issues** from any repository
- ✏️ **Create new issues** programmatically
- 📜 **View commit history** with author and date
- 🔐 **Secure PAT authentication** via `.env` file
- ⚡ **Async HTTP** with `httpx` for fast responses
- 📄 **Auto-generated API docs** via Swagger UI

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| **Python 3.10+** | Core language |
| **FastAPI** | Web framework |
| **httpx** | Async HTTP client |
| **Pydantic** | Request validation |
| **python-dotenv** | Secure env config |
| **Uvicorn** | ASGI server |

---

## 📁 Project Structure

```
github-connector/
│
├── main.py              # All API routes and logic
├── requirements.txt     # Project dependencies
├── .env                 # GitHub token (not committed)
├── .gitignore           # Ignores .env and __pycache__
└── README.md            # You are here
```

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/biki456/github-connector.git
cd github-connector
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate      # Linux / Mac
venv\Scripts\activate         # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your GitHub Token

Create a `.env` file in the root directory:

```env
GITHUB_TOKEN=your_github_personal_access_token_here
```

> **How to get a GitHub Token:**
> Go to GitHub → Settings → Developer Settings → Personal Access Tokens → Generate new token
> Required scopes: `repo`, `read:user`

### 5. Run the server

```bash
uvicorn main:app --reload
```

### 6. Open API docs

```
http://localhost:8000/docs
```

---

## 📡 API Endpoints

### `GET /`
Health check — confirms the connector is running.

**Response:**
```json
{
  "message": "GitHub Cloud Connector is running!"
}
```

---

### `GET /repos?username={username}`
Fetch all public repositories for a GitHub user.

**Example:**
```
GET /repos?username=biki456
```

**Response:**
```json
[
  {
    "name": "github-connector",
    "description": "A simple GitHub Cloud Connector built with FastAPI",
    "stars": 0,
    "url": "https://github.com/biki456/github-connector",
    "private": false
  }
]
```

---

### `GET /list-issues?owner={owner}&repo={repo}`
List all open issues from a repository.

**Example:**
```
GET /list-issues?owner=biki456&repo=github-connector
```

**Response:**
```json
[
  {
    "id": 1,
    "title": "Fix API authentication error",
    "state": "open",
    "url": "https://github.com/biki456/github-connector/issues/1"
  }
]
```

---

### `POST /create-issue`
Create a new issue in a repository.

**Request Body:**
```json
{
  "owner": "biki456",
  "repo": "github-connector",
  "title": "Bug: Token expiry not handled",
  "body": "The API should return a proper error when the token has expired."
}
```

**Response:**
```json
{
  "message": "Issue created successfully!",
  "issue_url": "https://github.com/biki456/github-connector/issues/2"
}
```

---

### `GET /commits?owner={owner}&repo={repo}`
Fetch recent commits from a repository.

**Example:**
```
GET /commits?owner=biki456&repo=github-connector
```

**Response:**
```json
[
  {
    "sha": "a1b2c3d",
    "message": "Initial commit",
    "author": "Bikita Hait",
    "date": "2026-04-07T10:30:00Z"
  }
]
```

---

## 🔐 Security

- GitHub Token is stored in `.env` — **never hardcoded**
- `.env` is listed in `.gitignore` — **never pushed to GitHub**
- Token is passed via `Authorization: Bearer` header
- No sensitive data is exposed in API responses

---

## 💡 Use Cases

- Build a **personal portfolio** that shows your GitHub repos live
- Create a **GitHub dashboard** for your team
- Automate **issue creation** from external tools
- Display **commit history** on any website using this API as backend

---

## 🔮 Future Improvements

- [ ] Add rate limit handling for GitHub API
- [ ] Add pagination support for repos and commits
- [ ] Add GitHub OAuth login flow
- [ ] Deploy to Railway / Render for public access
- [ ] Add webhook support for real-time events
- [ ] Write unit tests with `pytest`

---

## 👤 Author

**Bikita Hait**
Python Full Stack Developer | MCA Graduate

[![GitHub](https://img.shields.io/badge/GitHub-biki456-black?style=flat-square&logo=github)](https://github.com/biki456)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Bikita_Hait-blue?style=flat-square&logo=linkedin)](https://www.linkedin.com/in/bikita-hait-2b59b91b3)
[![Portfolio](https://img.shields.io/badge/Portfolio-Visit-orange?style=flat-square)](https://biki456.github.io/Portfolio)

---

## 📄 License

This project is licensed under the **MIT License** — feel free to use, modify, and distribute.

---

⭐ If you found this useful, give it a star on GitHub!
