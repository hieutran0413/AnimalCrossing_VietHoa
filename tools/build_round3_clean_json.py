import os
import json
import re

tag_re = re.compile(r"\{TAG:[^}]+\}")

import create_round3_remediations as core
import build_all_unpack_translations as unpack

clean_items = []
seen_keys = set()

# 1. Add core items (58)
for (rel_path, label), (new_dst, cat) in core.REMEDS.items():
    key = (rel_path, label)
    assert key not in seen_keys, f"Duplicate key: {key}"
    seen_keys.add(key)
    clean_items.append({
        "file": rel_path,
        "label": label,
        "new_dst": new_dst,
        "category": cat
    })

# 2. Add unpack items (107)
for (rel_path, label), new_dst in unpack.REMEDS.items():
    key = (rel_path, label)
    assert key not in seen_keys, f"Duplicate key: {key}"
    seen_keys.add(key)
    clean_items.append({
        "file": rel_path,
        "label": label,
        "new_dst": new_dst,
        "category": "unpack_calque_remediation"
    })

print(f"Total merged items: {len(clean_items)} (58 core + 107 unpack)")
assert len(clean_items) == 165, f"Expected 165, got {len(clean_items)}"

# Verify all 165 items against source tags
tag_errors = []
for it in clean_items:
    rel_path = it["file"]
    label = it["label"]
    new_dst = it["new_dst"]
    
    # Try raw first for most authoritative src, fall back to translated
    raw_path = os.path.join("raw", rel_path)
    trans_path = os.path.join("translated", rel_path)
    
    src = None
    if os.path.exists(raw_path):
        with open(raw_path, "r", encoding="utf-8") as f:
            d = json.load(f)
        for e in d.get("entries", []):
            if e.get("label") == label and e.get("src"):
                src = e.get("src")
                break
                
    if src is None and os.path.exists(trans_path):
        with open(trans_path, "r", encoding="utf-8") as f:
            d = json.load(f)
        for e in d.get("entries", []):
            if e.get("label") == label:
                src = e.get("src", "")
                break
                
    assert src is not None, f"Could not find src for {rel_path}:{label}"
    
    src_tags = tag_re.findall(src)
    dst_tags = tag_re.findall(new_dst)
    
    if src_tags != dst_tags:
        tag_errors.append((rel_path, label, src_tags, dst_tags))

print(f"Tag errors across all 165 items: {len(tag_errors)}")
if tag_errors:
    for e in tag_errors:
        print("TAG ERROR:", e[0], e[1])
        print("  SRC:", e[2])
        print("  DST:", e[3])
    raise AssertionError("Tag errors found!")

out_file = "tools/milestone_round3_remediations_clean.json"
with open(out_file, "w", encoding="utf-8") as f:
    json.dump(clean_items, f, ensure_ascii=False, indent=2)

print(f"Successfully generated {out_file} with 165 clean, verified remediations!")
