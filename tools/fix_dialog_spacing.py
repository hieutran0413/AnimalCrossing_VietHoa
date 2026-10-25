#!/usr/bin/env python3
import os, sys, json, re

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRANSLATED_DIR = os.path.join(REPO_ROOT, "translated")

TAG_RE = re.compile(r"\{TAG:[0-9a-fA-F]+\}")

# Dynamic tags representing words/names/numbers at runtime
DYN_FOLLOW_RE = re.compile(r'(\{TAG:(?:0e006e000[12]000000|0e006e0008000000|0e0073[0-9a-fA-F]+|0e007d[0-9a-fA-F]+|0e005a[0-9a-fA-F]+)\}(?:\{TAG:(?:0e0000000[0-9a-fA-F]{8}|0e000a[0-9a-fA-F]{10}|0e0028[0-9a-fA-F]{16}|0f00[0-9a-fA-F]{4,8})\})*)([a-zA-ZÀ-ỹ])')
DYN_PRE_RE = re.compile(r'([a-zA-ZÀ-ỹ])((?:\{TAG:(?:0e0000000[0-9a-fA-F]{8}|0e000a[0-9a-fA-F]{10}|0e0028[0-9a-fA-F]{16}|0f00[0-9a-fA-F]{4,8})\})*\{TAG:(?:0e006e000[12]000000|0e006e0008000000|0e0073[0-9a-fA-F]+|0e007d[0-9a-fA-F]+|0e005a[0-9a-fA-F]+)\})')

def fix_spacing(text):
    if not text:
        return text
    
    s = text
    
    # Rule 1: Trailing space inside color tags -> move space outside
    # e.g. {TAG:color}Timmy {TAG:reset} -> {TAG:color}Timmy{TAG:reset} 
    s = re.sub(r'(\{TAG:0e000000030002000[123]00\}[^\{]*?)[ \t]+(\{TAG:0e00000003000200ffff\})', r'\1\2 ', s)
    
    # Rule 2: Reset tag directly followed by word character -> insert space
    # e.g. {TAG:reset}hoặc -> {TAG:reset} hoặc
    s = re.sub(r'(\{TAG:0e00000003000200ffff\})([a-zA-ZÀ-ỹ0-9])', r'\1 \2', s)
    
    # Rule 3: Word character directly followed by open color tag -> insert space
    # e.g. từ{TAG:open} -> từ {TAG:open}
    s = re.sub(r'([a-zA-ZÀ-ỹ0-9])(\{TAG:0e000000030002000[123]00\})', r'\1 \2', s)

    # Rule 4: Word + control tags (pause, emotion, wait, ruby) + Word without space
    # e.g. có{TAG:pause}vài -> có {TAG:pause}vài
    def fix_control_tag_glue(m):
        w1 = m.group(1)
        tags = m.group(2)
        w2 = m.group(3)
        # Avoid breaking rainbow single letters (e.g. S{TAG}U{TAG}P{TAG}E{TAG}R)
        if len(w1) == 1 and len(w2) == 1 and w1.isupper() and w2.isupper():
            return m.group(0)
        return f'{w1} {tags}{w2}'

    # Run loop to catch consecutive / overlapping control tag occurrences
    prev_s = ""
    while prev_s != s:
        prev_s = s
        s = re.sub(r'([a-zA-ZÀ-ỹ0-9]{2,}|[a-zà-ỹ])((?:\{TAG:[0-9a-fA-F]+\})+)([a-zA-ZÀ-ỹ0-9]{2,}|[a-zà-ỹ])', fix_control_tag_glue, s)
    
    # Rule 5: Punctuation (.,!?) + tags + Word without space
    # e.g. đơn giản,{TAG}được -> đơn giản, {TAG}được
    s = re.sub(r'([.!?,])((?:\{TAG:[0-9a-fA-F]+\})+)([a-zA-ZÀ-ỹ0-9])', r'\1 \2\3', s)

    # Rule 6: Fix comma immediately followed by a letter (not digits):
    # e.g. "đơn giản,được chứ" -> "đơn giản, được chứ"
    s = re.sub(r'(,)([a-zA-ZÀ-ỹ])', r'\1 \2', s)

    # Rule 7: Dynamic text variable tags (player name, villager, item, number) touching letters
    s = DYN_FOLLOW_RE.sub(r'\1 \2', s)
    s = DYN_PRE_RE.sub(r'\1 \2', s)

    # Clean double spaces created by overlapping rules (while preserving single newlines)
    s = re.sub(r'[ ]{2,}', ' ', s)

    return s

def run():
    print(f"Auditing and fixing dialogue spacing across: {TRANSLATED_DIR}")
    
    total_files = 0
    modified_files = 0
    total_strings = 0
    modified_strings = 0
    modified_by_archive = {}

    for root, dirs, files in os.walk(TRANSLATED_DIR):
        for f in sorted(files):
            if not f.endswith(".json"):
                continue
            p = os.path.join(root, f)
            total_files += 1
            
            try:
                data = json.load(open(p, "r", encoding="utf-8"))
            except Exception as e:
                print(f"Error loading {p}: {e}")
                continue

            file_modified = False
            entries = data.get("entries", [])
            for entry in entries:
                total_strings += 1
                is_src_dst = "dst" in entry
                dst = entry.get("dst", entry.get("text", ""))
                
                new_dst = fix_spacing(dst)
                if new_dst != dst:
                    if is_src_dst:
                        entry["dst"] = new_dst
                    else:
                        entry["text"] = new_dst
                    modified_strings += 1
                    file_modified = True

            if file_modified:
                modified_files += 1
                arc = data.get("archive", os.path.basename(os.path.dirname(p)))
                modified_by_archive[arc] = modified_by_archive.get(arc, 0) + 1
                with open(p, "w", encoding="utf-8") as out_f:
                    json.dump(data, out_f, ensure_ascii=False, indent=2)

    print(f"\nCompleted spacing audit & repair:")
    print(f"  Files modified: {modified_files:,} / {total_files:,}")
    print(f"  Strings updated: {modified_strings:,} / {total_strings:,}")
    print("\nModified files by archive:")
    for arc, count in sorted(modified_by_archive.items()):
        print(f"  - {arc:20}: {count} files")

if __name__ == "__main__":
    run()
