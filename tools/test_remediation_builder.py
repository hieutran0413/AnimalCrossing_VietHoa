import json, re

with open("tools/blunders_and_slangs_to_fix.json", "r", encoding="utf-8") as f:
    items = json.load(f)

print(f"Loaded {len(items)} items to remediate.")
