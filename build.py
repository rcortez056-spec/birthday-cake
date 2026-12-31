"""Read a GitHub user's public repos and write cake.json (one candle per repo)."""
import json
import os
import sys
import urllib.parse
import urllib.request

API = "https://api.github.com"
BAD = {"failure", "timed_out", "startup_failure"}


def get(path):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "birthday-cake"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    with urllib.request.urlopen(urllib.request.Request(API + path, headers=headers), timeout=30) as r:
        return json.load(r)


def state(runs):
    """'lit', 'smoking' or 'unlit', from the newest finished run of each workflow."""
    newest = {}
    for run in runs:  # the API lists newest first
        if str(run.get("path", "")).startswith("dynamic/"):
            continue  # GitHub's own Pages and Dependabot jobs are not the repo's checks
        if run.get("conclusion") == "success" or run.get("conclusion") in BAD:
            newest.setdefault(run["workflow_id"], run["conclusion"])
    if not newest:
        return "unlit"
    return "smoking" if any(c in BAD for c in newest.values()) else "lit"


def repos(user, fetch=get):
    page = 1
    while True:
        batch = fetch(f"/users/{user}/repos?type=owner&sort=created&direction=asc&per_page=100&page={page}")
        yield from (r for r in batch if not r["fork"] and not r["archived"])
        if len(batch) < 100:
            return
        page += 1


def build(user, fetch=get):
    candles = []
    for repo in repos(user, fetch):
        branch = urllib.parse.quote(repo["default_branch"], safe="")
        runs = fetch(f"/repos/{repo['full_name']}/actions/runs?branch={branch}&status=completed&per_page=50")
        candles.append({"name": repo["name"], "url": repo["html_url"], "state": state(runs["workflow_runs"])})
    return {"user": user, "candles": candles}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python build.py <github-username>")
    cake = build(sys.argv[1])
    with open("cake.json", "w") as f:
        json.dump(cake, f)
    print(f"{len(cake['candles'])} candles")
    for c in cake["candles"]:
        if c["state"] == "smoking":
            print(f"smoking: {c['name']}")
