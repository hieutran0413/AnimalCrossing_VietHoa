#!/usr/bin/env python3
import os
import json
import glob
import re

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRANSLATED_DIR = os.path.join(REPO_ROOT, "translated")

def protect_tags(text):
    tags = []
    def save_tag(m):
        tags.append(m.group(0))
        return f"\uFFF0TAG_{len(tags)-1}\uFFF1"
    
    t = re.sub(r"\{TAG:[^}]+\}", save_tag, text)
    t = re.sub(r"\{TAG_RESET\}", save_tag, t)
    return t, tags

def restore_tags(text, tags):
    text = re.sub(r"\s+([.,!?:;])", r"\1", text)
    text = re.sub(r"[ ]{2,}", " ", text)
    for i, tag in enumerate(tags):
        text = text.replace(f"\uFFF0TAG_{i}\uFFF1", tag)
    text = re.sub(r"(\{TAG:0e00000003000200ffff\}|\{TAG:0e000000020002006400\}|\{TAG:0e00000002000200ffff\})([a-zA-ZÀ-ỹ0-9])", r"\1 \2", text)
    text = re.sub(r"(\{TAG:0e0073[^}]+\}|\{TAG:0e006e[^}]+\})([a-zA-ZÀ-ỹ0-9])", r"\1 \2", text)
    text = re.sub(r"\s+([.,!?:;])", r"\1", text)
    return text

def fix_all_string(text):
    t, tags = protect_tags(text)
    
    # Clean up remnants
    t = re.sub(r"\bChúng [Ee]m\b", "Tụi em", t)
    t = re.sub(r"\bchúng [Ee]m\b", "tụi em", t)
    t = re.sub(r"\bBọn [Ee]m\b", "Tụi em", t)
    t = re.sub(r"\bbọn [Ee]m\b", "tụi em", t)
    
    # Mail shouts
    t = re.sub(r"CÓ AI NGHE TA KHÔNG\?", "CÓ AI NGHE THẤY TỚ KHÔNG?", t)
    t = re.sub(r"TA ĐÃ LÀM NÓ\!", "MÌNH LÀM ĐƯỢC RỒI!", t)
    t = re.sub(r"TA ĐẦY ỨNG KHOAI TAY\!", "TỚ ĂN NO CĂNG KHOAI TÂY RỒI!", t)
    
    return restore_tags(t, tags)

def main():
    all_jsons = glob.glob(os.path.join(TRANSLATED_DIR, "**/*.json"), recursive=True)
    count = 0
    files_changed = 0
    for fpath in all_jsons:
        with open(fpath, "r", encoding="utf-8") as f:
            data = json.load(f)
        changed = False
        for e in data.get("entries", []):
            dst = e.get("dst", "")
            if not dst:
                continue
            new_dst = fix_all_string(dst)
            if new_dst != dst:
                e["dst"] = new_dst
                changed = True
                count += 1
        if changed:
            files_changed += 1
            with open(fpath, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"Final polish completed: {count} strings updated across {files_changed} files.")

if __name__ == "__main__":
    main()
