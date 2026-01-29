import json

with open("data/recent_matches.json") as f:
    data = json.load(f)

print("Number of match types:", len(data.get("typeMatches", [])))

