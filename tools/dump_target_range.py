import json

with open("tools/milestone4_targets.json") as f:
    targets = json.load(f)

def dump_range(start, end):
    for i in range(start, min(end, len(targets))):
        t = targets[i]
        print(f"=== [{i+1}/104] {t['category']} | {t['file']} : {t['label']} ===")
        print("SRC:", repr(t["src"]))
        print("DST:", repr(t["dst"]))
        print()

import sys
s = int(sys.argv[1]) if len(sys.argv) > 1 else 0
e = int(sys.argv[2]) if len(sys.argv) > 2 else 20
dump_range(s, e)
