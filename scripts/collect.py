import json
import os
import urllib.request
from pathlib import Path

# repos list that we want to make for them 
REPOS = ["TahaAsefnia/github-actions-lab"] 

def api(path):
    headers = {"Accept": "application/vnd.github+json"}

    # we are getting token for prevention of request limitation
    if token := os.environ.get("GH_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    
    request = urllib.request.Request(
        "https://api.github.com" + path, headers=headers
    )
    with urllib.request.urlopen(request, timeout=30) as res:
        return json.load(res)

rows = []
for repo in REPOS:

    # getting the commit from the main 
    
    commit = api(f"/repos/{repo}/commits?per_page=1")[0]
    rows.append({
        "repository": repo,
        "sha": commit["sha"][:7],         
        "updated_at": commit["commit"]["committer"]["date"],
        "message": commit["commit"]["message"],
        "url": commit["html_url"],
    })

path = Path("docs/data/repos.json")
path.parent.mkdir(parents=True, exist_ok=True)
tmp = path.with_suffix(".tmp")
tmp.write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
tmp.replace(path)
