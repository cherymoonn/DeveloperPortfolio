"""Fetch public GitHub data for a user and save the responses as JSON."""
import json
import urllib.request

USERNAME = "cherymoonn"
BASE = "https://api.github.com"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "DeveloperPortfolio"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.load(resp)


def save(data, filename):
    with open(filename, "w") as f:
        json.dump(data, f, indent=2)


if __name__ == "__main__":
    user = fetch(f"{BASE}/users/{USERNAME}")
    repos = fetch(f"{BASE}/users/{USERNAME}/repos")

    save(user, "API/github_user.json")
    save(repos, "API/github_repos.json")

    print(f"User: {user['login']}")
    print(f"Public repos: {user['public_repos']}")
    for repo in repos:
        print(f" - {repo['name']}")
