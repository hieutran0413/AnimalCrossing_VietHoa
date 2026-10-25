import os, json

with open('/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/tools/giant_idiom_matches.json', 'r') as f:
    giant = json.load(f)

targets = giant.get('thay_doi_tam_tri', [])
for fp, lbl, match, src, dst in targets:
    print(f"=== {fp}::{lbl} ===")
    print("SRC:", src)
    print("DST:", dst)
    print()
