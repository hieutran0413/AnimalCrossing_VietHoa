import json
import os
import re

with open("tools/part1_data.json", "r", encoding="utf-8") as f:
    part1 = json.load(f)

with open("tools/part2_data.json", "r", encoding="utf-8") as f:
    part2 = json.load(f)

merged = {}
merged.update(part1)
merged.update(part2)

print(f"Total items in merged: {len(merged)}")

with open("tools/blunders_and_slangs_to_fix.json", "r", encoding="utf-8") as f:
    items = json.load(f)

applied_entries = 0
cleaned_top_keys = 0
modified_files = set()

for it in items:
    rel_path = it["file"]
    label = it["label"]
    key = rel_path + ":" + label
    new_text = merged[key]
    
    disk_path = os.path.join("translated", rel_path)
    with open(disk_path, "r", encoding="utf-8") as f:
        data = json.load(f)
        
    # Remove any extra top-level keys
    extra_keys = [k for k in data.keys() if k not in ["archive", "file", "sec_order", "entries"]]
    for k in extra_keys:
        del data[k]
        cleaned_top_keys += 1
        
    found_entry = False
    for entry in data.get("entries", []):
        if entry["label"] == label:
            entry["dst"] = new_text
            found_entry = True
            applied_entries += 1
            break
            
    if not found_entry:
        print(f"WARNING: Entry label {label} not found in {rel_path} entries!")
        
    with open(disk_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        
    modified_files.add(disk_path)

print(f"SUCCESS: Applied {applied_entries} / {len(items)} updates to data['entries'] across {len(modified_files)} files!")
print(f"Cleaned {cleaned_top_keys} extra top-level keys.")
