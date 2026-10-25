import json

with open("tools/remaining_114.json", "r", encoding="utf-8") as f:
    items = json.load(f)

print(f"Loaded {len(items)} items")
