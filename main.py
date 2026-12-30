import requests
import argparse

BEGINNER_LABELS = {"good first issue", "help wanted", "beginner", "easy"}

def fetch(repo, extra_params):
    r = requests.get(
        f"https://api.github.com/repos/{repo}/issues",
        headers={"Accept": "application/vnd.github+json"},
        params={"per_page": 100, **extra_params},
        timeout=20,
    )
    r.raise_for_status()  # stop on any 4xx or 5xx reply
    return r.json()

def priority(item):  # lower number prints first
    labels = [label["name"].lower() for label in item["labels"]]
    if "good first issue" in labels:
        return 0
    if any(label in BEGINNER_LABELS for label in labels):
        return 1
    return 2

def print_issues(items):
    for item in items:
        if "pull_request" in item:
            continue
        labels = [label["name"] for label in item["labels"]]
        print(f"#{item['number']}  {item['title']}")
        print(f"   Labels: {', '.join(labels) or 'none'}")

parser = argparse.ArgumentParser(description="Find issues in a GitHub repo")
parser.add_argument("repo", help="owner/name, for example pallets/flask")
args = parser.parse_args()

good = fetch(args.repo, {"labels": "good first issue"})
recent = fetch(args.repo, {})

seen = {item["number"] for item in good}
items = good + [item for item in recent if item["number"] not in seen]
items.sort(key=priority)

print_issues(items)
good_count = sum("pull_request" not in item for item in good)
print(f"\nGood first issues found: {good_count}")