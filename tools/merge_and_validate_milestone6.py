import json
import os
import re
from build_milestone6_part1 import validate as v1
from build_milestone6_part2 import validate as v2
from build_milestone6_part3 import validate as v3
from build_milestone6_part4 import validate as v4

tag_re = re.compile(r"\{TAG:[^}]+\}")

def main():
    p1 = v1()
    p2 = v2()
    p3 = v3()
    p4 = v4()
    
    merged = {}
    merged.update(p1)
    merged.update(p2)
    merged.update(p3)
    merged.update(p4)
    
    assert len(merged) == 100, f"Expected 100 items, got {len(merged)}"
    
    print("\n--- Verifying all 100 against raw/ and translated/ files on disk ---")
    raw_dir = "raw"
    trans_dir = "translated"
    
    for key, data in merged.items():
        rel_path = data["file"]
        label = data["label"]
        raw_path = os.path.join(raw_dir, rel_path)
        trans_path = os.path.join(trans_dir, rel_path)
        
        assert os.path.exists(raw_path), f"Raw file missing: {raw_path}"
        assert os.path.exists(trans_path), f"Translated file missing: {trans_path}"
        
        with open(raw_path, "r", encoding="utf-8") as f:
            raw_data = json.load(f)
        
        raw_entries = {e["label"]: e.get("src", "") for e in raw_data.get("entries", [])}
        assert label in raw_entries, f"Label {label} not found in raw {raw_path}"
        
        raw_text = raw_entries[label]
        raw_tags = tag_re.findall(raw_text)
        new_tags = tag_re.findall(data["new_text"])
        
        assert raw_tags == new_tags, f"Tag mismatch with disk raw for {key}!\nRaw: {raw_tags}\nNew: {new_tags}"
    
    print(f"SUCCESS: All {len(merged)} items strictly verified against raw disk files!")
    
    with open("tools/milestone6_patch.json", "w", encoding="utf-8") as f:
        json.dump(merged, f, ensure_ascii=False, indent=2)
    print("Saved tools/milestone6_patch.json successfully.")

if __name__ == "__main__":
    main()
