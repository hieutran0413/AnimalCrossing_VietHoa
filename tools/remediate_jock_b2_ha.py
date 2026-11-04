#!/usr/bin/env python3
"""
tools/remediate_jock_b2_ha.py

Proofread and remediate all 166 flagged entries for Jock Villagers (B2_Ha):
- Persona: High-energy, gym/fitness/running/cardio enthusiast, calls self 'tớ', calls player 'cậu'.
- CẤM: Xưng 'tôi' với người chơi, dịch máy thô thiển ('uốn cong' cho flex, 'bánh bò' cho beefcake,
  'hồi chiêu' cho cooldown, 'đảng popper' cho party popper, 'ở trong đó cùng nhau' cho in it together...).
- Bảo toàn 100% {TAG:...} qua tools.translation_review.check_tags.
"""

import os
import sys
import json

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO_ROOT)
from tools.translation_review import check_tags
from workbench.build_and_test_b2 import edits

def main():
    print(f"Loaded {len(edits)} remediations for Jock (B2_Ha)...")
    
    # 1. Pre-validation: verify all 166 edits against raw sources
    val_errors = 0
    for (frel, lbl), new_dst in edits.items():
        raw_path = os.path.join(REPO_ROOT, 'raw', frel)
        with open(raw_path, 'r', encoding='utf-8') as f:
            raw_data = json.load(f)
        re_ent = next((e for e in raw_data['entries'] if e['label'] == lbl), None)
        if not re_ent:
            print(f"[ERROR] Label {lbl} not found in raw {frel}")
            val_errors += 1
            continue
        try:
            check_tags(re_ent['src'], new_dst)
        except Exception as e:
            print(f"[ERROR] Tag check failed for {frel}:{lbl} -> {e}")
            val_errors += 1

    if val_errors > 0:
        print(f"[ABORT] {val_errors} validation errors encountered. Aborting update.")
        sys.exit(1)

    print("All 166 remediations passed check_tags pre-validation!")

    # 2. Group edits by file path
    by_file = {}
    for (frel, lbl), new_dst in edits.items():
        by_file.setdefault(frel, {})[lbl] = new_dst

    # 3. Apply updates to translated files
    updated_files = 0
    updated_entries = 0
    for frel, lbl_map in by_file.items():
        trans_path = os.path.join(REPO_ROOT, 'translated', frel)
        with open(trans_path, 'r', encoding='utf-8') as f:
            trans_data = json.load(f)

        modified = False
        for entry in trans_data['entries']:
            lbl = entry['label']
            if lbl in lbl_map:
                entry['dst'] = lbl_map[lbl]
                modified = True
                updated_entries += 1

        if modified:
            with open(trans_path, 'w', encoding='utf-8') as f:
                json.dump(trans_data, f, ensure_ascii=False, indent=2)
                f.write('\n')
            updated_files += 1

    print(f"Successfully applied {updated_entries} remediations across {updated_files} B2_Ha files.")

if __name__ == '__main__':
    main()
