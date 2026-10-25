import json
import os
import re

tag_re = re.compile(r"\{TAG:[^}]+\}")

REMEDIATIONS_FILE = "tools/milestone_round2_remediations_clean.json"

with open(REMEDIATIONS_FILE, "r", encoding="utf-8") as f:
    items = json.load(f)

print(f"Loaded {len(items)} verified remediations from {REMEDIATIONS_FILE}")

base_dir = "translated"
files_modified = set()
entries_updated = 0

remediation_map = {}
for it in items:
    remediation_map[(it["file"], it["label"])] = it["new_dst"]

for (rel_path, label), new_dst in remediation_map.items():
    full_path = os.path.join(base_dir, rel_path)
    if not os.path.exists(full_path):
        raise FileNotFoundError(f"File not found: {full_path}")
    
    with open(full_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    found = False
    for entry in data.get("entries", []):
        if entry.get("label") == label:
            found = True
            src = entry.get("src", "")
            src_tags = tag_re.findall(src)
            dst_tags = tag_re.findall(new_dst)
            if src_tags != dst_tags:
                print(f"[TAG MISMATCH] {rel_path}:{label}")
                print(f"  src tags ({len(src_tags)}): {src_tags}")
                print(f"  dst tags ({len(dst_tags)}): {dst_tags}")
                raise AssertionError(f"Tag mismatch at {rel_path}:{label}")
            entry["dst"] = new_dst
            entries_updated += 1
            files_modified.add(full_path)
            break
            
    if not found:
        raise KeyError(f"[LABEL NOT FOUND] {rel_path}:{label}")

for full_path in files_modified:
    with open(full_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    for entry in data.get("entries", []):
        rel = os.path.relpath(full_path, base_dir)
        lbl = entry.get("label")
        if (rel, lbl) in remediation_map:
            entry["dst"] = remediation_map[(rel, lbl)]
    with open(full_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

print(f"SUCCESS: Applied {entries_updated} remediations across {len(files_modified)} files with 0 errors!")
