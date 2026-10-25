import json

with open('tools/deep_persona_and_mt_audit.json') as f:
    d = json.load(f)

categories = [
    'lấy nó dễ dàng (take it easy)',
    'mất một cái nhìn (take a look)',
    'có một cái nhìn (have a look)',
    'cho một cái nhìn (give a look)',
    'trên đầu của điều đó (on top of that)',
    'loại của (kind of)',
    'sắp xếp của (sort of)',
    'âm thanh như (sound like)',
    'một chút của (a bit of)',
    'ở trên một chuyến đi (on a trip)',
    'làm việc ra (work out)',
    'làm cho có ý nghĩa (make sense)',
    'làm một chuyến đi (take a trip)',
    'nhìn như (look like)',
    'chăm sóc của (take care of)',
    'đi trước (go ahead)'
]

total = 0
for cat in categories:
    items = d['calques'].get(cat, [])
    total += len(items)
    for rel, lbl, m, src in items:
        # Load dst from file
        with open('translated/' + rel, 'r', encoding='utf-8') as f:
            fd = json.load(f)
        dst = ''
        for e in fd.get('entries', []):
            if e.get('label') == lbl:
                dst = e.get('dst', '')
                break
        print(f"KEY: {rel}::{lbl}")
        print(f"CAT: {cat}")
        print(f"MATCH: {m}")
        print(f"SRC: {repr(src)}")
        print(f"DST: {repr(dst)}")
        print("-" * 60)

print(f"TOTAL CALQUES DUMPED: {total}")
