import json

# Load JSON data
with open("data/recent_matches.json", "r") as f:
    data = json.load(f)

# Simple real processing
match_types = len(data.get("typeMatches", []))

# Save output
output = {
    "total_match_types": match_types
}

with open("output.json", "w") as f:
    json.dump(output, f, indent=2)

print("Processing completed successfully")

