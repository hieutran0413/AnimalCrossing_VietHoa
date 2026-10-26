import json

with open("tools/milestone4_scan_candidates.json") as f:
    m4_scan = json.load(f)

with open("tools/idiom_calques_found.json") as f:
    idioms = json.load(f)

candidates = []

# 1. catch_up (71 items)
for it in m4_scan.get("catch_up", []):
    candidates.append({
        "category": "catch_up",
        "file": it["file"],
        "label": it["label"],
        "src": it["src"],
        "dst": it["dst"]
    })

# 2. dont_sweat_it (14 items)
for it in m4_scan.get("dont_sweat_it", []):
    candidates.append({
        "category": "dont_sweat_it",
        "file": it["file"],
        "label": it["label"],
        "src": it["src"],
        "dst": it["dst"]
    })

# 3. check_out (3 items)
for it in m4_scan.get("check_out", []):
    candidates.append({
        "category": "check_out",
        "file": it["file"],
        "label": it["label"],
        "src": it["src"],
        "dst": it["dst"]
    })

# 4. look_forward (2 items)
for it in m4_scan.get("look_forward", []):
    candidates.append({
        "category": "look_forward",
        "file": it["file"],
        "label": it["label"],
        "src": it["src"],
        "dst": it["dst"]
    })

# 5. newly identified idiom calques
extra_keys = [
    ("lấy hơi thở", idioms.get("lấy hơi thở", [])),
    ("xuống trái đất", [it for it in idioms.get("xuống trái đất", []) if "ZK_Conv_BO" in it["file"]]),
    ("dân gian", [it for it in idioms.get("dân gian", []) if it["file"].startswith("Talk")]),
    ("hét lên nếu", [it for it in idioms.get("hét lên nếu", []) if it["file"].startswith("Talk")]),
]

seen = set((c["file"], c["label"]) for c in candidates)

for cat, items in extra_keys:
    for it in items:
        key = (it["file"], it["label"])
        if key not in seen:
            seen.add(key)
            candidates.append({
                "category": cat,
                "file": it["file"],
                "label": it["label"],
                "src": it["src"],
                "dst": it["dst"]
            })

print(f"Total Milestone 4 candidates: {len(candidates)}")

with open("tools/milestone4_targets.json", "w", encoding="utf-8") as out:
    json.dump(candidates, out, ensure_ascii=False, indent=2)
