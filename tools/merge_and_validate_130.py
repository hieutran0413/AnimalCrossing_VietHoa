import json
import re
import os
import sys

TAG_REGEX = re.compile(r'\{TAG:[^}]+\}')

def extract_tags(text):
    return TAG_REGEX.findall(text)

with open("tools/part1_data.json", "r", encoding="utf-8") as f:
    part1 = json.load(f)

with open("tools/part2_data.json", "r", encoding="utf-8") as f:
    part2 = json.load(f)

merged = {}
merged.update(part1)
merged.update(part2)

print(f"Total merged items: {len(merged)}")
if len(merged) != 130:
    print(f"ERROR: Expected 130 items, got {len(merged)}")
    sys.exit(1)

with open("tools/blunders_and_slangs_to_fix.json", "r", encoding="utf-8") as f:
    items = json.load(f)

errors = []
for it in items:
    key = it["file"] + ":" + it["label"]
    if key not in merged:
        errors.append(f"Missing key in merged: {key}")
        continue
    
    new_text = merged[key]
    raw_text = it["raw"]
    
    raw_tags = extract_tags(raw_text)
    new_tags = extract_tags(new_text)
    
    if raw_tags != new_tags:
        errors.append(f"Tag mismatch for {key}:\nRAW TAGS ({len(raw_tags)}): {raw_tags}\nNEW TAGS ({len(new_tags)}): {new_tags}")

if errors:
    print(f"VALIDATION FAILED with {len(errors)} errors:")
    for err in errors:
        print("---------------------------------------------")
        print(err)
    sys.exit(1)

print("SUCCESS: 100% of all 130 items passed strict TAG validation against RAW!")

# Now apply to disk
applied_count = 0
file_cache = {}

for it in items:
    rel_path = it["file"]
    label = it["label"]
    key = rel_path + ":" + label
    new_text = merged[key]
    
    disk_path = os.path.join("translated", rel_path)
    if disk_path not in file_cache:
        with open(disk_path, "r", encoding="utf-8") as f:
            file_cache[disk_path] = json.load(f)
            
    file_cache[disk_path][label] = new_text
    applied_count += 1

# Save all modified files
for disk_path, data in file_cache.items():
    with open(disk_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

print(f"SUCCESS: Successfully updated and saved {applied_count} labels across {len(file_cache)} files!")
