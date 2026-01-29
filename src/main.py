kimport json

print("Code version: v2")

with open("data/recent_matches.json") as f:
    matches = json.load(f)

with open("data/icc_standings.json") as f:
    standings = json.load(f)

print("Number of match types:", len(matches.get("typeMatches", [])))
print("Number of standings entries:", len(standings))


