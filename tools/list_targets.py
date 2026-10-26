import json

with open("tools/milestone4_targets.json") as f:
    targets = json.load(f)

for i, t in enumerate(targets):
    cat = t["category"]
    f_path = t["file"]
    lbl = t["label"]
    print(f"[{i+1}/104] {cat} | {f_path} : {lbl}")
