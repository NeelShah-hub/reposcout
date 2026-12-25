import requests

r = requests.get(
    "https://api.github.com/repos/pallets/flask/issues",
    headers={"Accept": "application/vnd.github+json"},
    params={"per_page": 100},
    timeout=20,
)

# 1. Stop with an error on any 4xx or 5xx reply
r.raise_for_status()

# 2. Turn the response into Python data (a list of dictionaries)
items = r.json()

# 3. Loop, skipping pull requests
for item in items:
    if "pull_request" in item:
        continue

    # 4. Print number, title and label names
    labels = [label["name"] for label in item["labels"]]
    print(f"#{item['number']}  {item['title']}")
    print(f"   Labels: {', '.join(labels) or 'none'}")