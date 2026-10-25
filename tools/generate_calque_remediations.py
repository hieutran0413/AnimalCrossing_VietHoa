import json

with open('tools/all_calques_dump.txt') as f:
    text = f.read()

blocks = [b.strip() for b in text.split('-'*60) if b.strip()]

remediations = {}

for b in blocks:
    if 'KEY:' not in b:
        continue
    lines = [l.strip() for l in b.split('\n') if l.strip()]
    k_line = [l for l in lines if l.startswith('KEY:')][0]
    key = k_line.replace('KEY:', '').strip()
    cat_line = [l for l in lines if l.startswith('CAT:')][0]
    match_line = [l for l in lines if l.startswith('MATCH:')][0]
    
    remediations[key] = {
        "cat": cat_line.replace('CAT:', '').strip(),
        "match": match_line.replace('MATCH:', '').strip()
    }

print(f"Total unique keys: {len(remediations)}")
with open('tools/calque_keys.json', 'w', encoding='utf-8') as f:
    json.dump(remediations, f, ensure_ascii=False, indent=2)
