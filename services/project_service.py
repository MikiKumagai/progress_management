import json
from datetime import datetime, time, timedelta
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

from dotenv import dotenv_values

from models import project_model
from services.db import PROJECT_ROOT

JST = ZoneInfo("Asia/Tokyo")


def get_json(url, headers):
    with urlopen(Request(url, headers=headers), timeout=20) as response:
        return json.load(response)


def get_commits(url, headers, start, end, author=""):
    results = []
    params = {"since": start.isoformat(), "until": end.isoformat(), "per_page": 100, "page": 1}
    if author:
        params["author"] = author
    while True:
        commits = get_json(url + "/commits?" + urlencode(params), headers)
        for commit in commits:
            timestamp = datetime.fromisoformat(commit["commit"]["committer"]["date"].replace("Z", "+00:00"))
            if start <= timestamp <= end:
                detail = get_json(url + "/commits/" + commit["sha"], headers)
                results.append(detail)
        if len(commits) < 100:
            return results
        params["page"] += 1


def get_repositories(owner, headers):
    account_url = f"https://api.github.com/users/{owner}"
    account = get_json(account_url, headers)
    if account["type"] == "Organization":
        url = f"https://api.github.com/orgs/{owner}/repos"
    elif "Authorization" in headers:
        url = "https://api.github.com/user/repos"
    else:
        url = account_url + "/repos"
    repositories = []
    page = 1
    while True:
        items = get_json(f"{url}?per_page=100&page={page}", headers)
        repositories.extend(item for item in items if item["owner"]["login"].lower() == owner.lower())
        if len(items) < 100:
            return repositories
        page += 1


def sync_github_commits():
    config = dotenv_values(PROJECT_ROOT / ".env", interpolate=False)
    owner = config["GITHUB_OWNER"]
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "progress-management"}
    if config.get("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + config["GITHUB_TOKEN"]
    repositories = get_repositories(owner, headers)
    now = datetime.now(JST)
    start = datetime.combine(now.date() - timedelta(days=29), time.min, JST)
    for repository in repositories:
        url = f"https://api.github.com/repos/{owner}/{repository['name']}"
        commits = get_commits(url, headers, start, now, config.get("GITHUB_AUTHOR") or "")
        project_model.save_commits(repository["full_name"], repository["language"] or "未設定", commits)
    return len(repositories)
