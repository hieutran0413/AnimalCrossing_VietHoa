#!/usr/bin/env python3
import json
import os
import re

tag_re = re.compile(r"\{TAG:[^}]+\}")

REMEDIATIONS_FILE = "tools/milestone_round4_remediations_clean.json"

with open(REMEDIATIONS_FILE, "r", encoding="utf-8") as f:
    items = json.load(f)

print(f"Loaded {len(items)} verified remediations from {REMEDIATIONS_FILE}")

base_dir = "translated"
raw_dir = "raw"
files_modified = set()
entries_updated = 0

remediation_map = {}
for it in items:
    new_dst = it.get("dst_new") or it.get("new_dst")
    remediation_map[(it["file"], it["label"])] = new_dst

for (rel_path, label), new_dst in remediation_map.items():
    full_path = os.path.join(base_dir, rel_path)
    if not os.path.exists(full_path):
        raise FileNotFoundError(f"File not found: {full_path}")
    
    with open(full_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    # Check if raw file exists to backfill empty src if needed
    raw_path = os.path.join(raw_dir, rel_path)
    raw_entries = {}
    if os.path.exists(raw_path):
        with open(raw_path, "r", encoding="utf-8") as rf:
            raw_data = json.load(rf)
            for re_item in raw_data.get("entries", []):
                raw_entries[re_item.get("label")] = re_item.get("src", "")

    found = False
    for entry in data.get("entries", []):
        if entry.get("label") == label:
            found = True
            src = entry.get("src", "")
            if not src and label in raw_entries:
                src = raw_entries[label]
                entry["src"] = src
            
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

print(f"Verified and in-memory updated {entries_updated} entries across {len(files_modified)} files.")

# Write back updated files
for full_path in sorted(files_modified):
    with open(full_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    rel = os.path.relpath(full_path, base_dir)
    
    raw_path = os.path.join(raw_dir, rel)
    raw_entries = {}
    if os.path.exists(raw_path):
        with open(raw_path, "r", encoding="utf-8") as rf:
            raw_data = json.load(rf)
            for re_item in raw_data.get("entries", []):
                raw_entries[re_item.get("label")] = re_item.get("src", "")

    for entry in data.get("entries", []):
        lbl = entry.get("label")
        if (rel, lbl) in remediation_map:
            entry["dst"] = remediation_map[(rel, lbl)]
            if not entry.get("src") and lbl in raw_entries:
                entry["src"] = raw_entries[lbl]
                
    with open(full_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Successfully wrote updates to {len(files_modified)} files in {base_dir}/!")
