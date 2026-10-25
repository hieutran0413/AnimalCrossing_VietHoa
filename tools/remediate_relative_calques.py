import json
import glob
import re
import os

all_files = glob.glob('translated/**/*.json', recursive=True)

# Replace pattern: (cái|điều|thứ|nơi|chỗ|người) mà (pronoun) -> \1 \2
pattern = re.compile(r'\b(cái|điều|thứ|nơi|chỗ|người)\s+mà\s+(tôi|bạn|cậu|mình|cháu|chị|bác|nhóc|chúng ta|chúng mình|tụi mình|em)\b', re.IGNORECASE)

modified = 0
files_changed = set()

for fp in all_files:
    with open(fp, 'r', encoding='utf-8') as f:
        d = json.load(f)
        
    changed = False
    for e in d.get('entries', []):
        cur_dst = e.get('dst', '')
        if not cur_dst:
            continue
            
        def repl_func(m):
            w1 = m.group(1)
            w2 = m.group(2)
            return f"{w1} {w2}"
            
        new_dst = pattern.sub(repl_func, cur_dst)
        
        if new_dst != cur_dst:
            old_tags = re.findall(r'\{TAG:[^}]+\}', cur_dst)
            new_tags = re.findall(r'\{TAG:[^}]+\}', new_dst)
            assert old_tags == new_tags, f"Tag mismatch in {fp}::{e.get('label')}"
            e['dst'] = new_dst
            changed = True
            modified += 1
            
    if changed:
        with open(fp, 'w', encoding='utf-8') as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
        files_changed.add(fp)

print(f"Smoothed {modified} relative clause calques across {len(files_changed)} files.")
