import os
import json
import re

# Precise remediation mapping for deep scan findings
# Each handler receives (src, current_dst) and returns the perfected dst.
# All {TAG:...} tokens must be preserved exactly.

def extract_tags(text):
    return re.findall(r'\{TAG:[^}]+\}', text)

def safe_replace(file_rel, label, new_text):
    full_path = os.path.join("/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/translated", file_rel)
    if not os.path.exists(full_path):
        print(f"File not found: {file_rel}")
        return False
        
    with open(full_path, "r", encoding="utf-8") as f:
        data = json.load(f)
        
    found = False
    for entry in data.get("entries", []):
        if entry.get("label") == label:
            found = True
            old_dst = entry.get("dst", "")
            raw_src = entry.get("src", "")
            
            # Verify tag preservation
            src_tags = extract_tags(raw_src)
            new_tags = extract_tags(new_text)
            if src_tags != new_tags:
                print(f"TAG MISMATCH in {file_rel}:{label}")
                print(f"  Expected: {src_tags}")
                print(f"  Got:      {new_tags}")
                return False
                
            entry["dst"] = new_text
            break
            
    if not found:
        print(f"Label {label} not found in {file_rel}")
        return False
        
    with open(full_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    return True

print("Remediation module loaded successfully.")
