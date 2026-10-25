import os
import json
import re
from collections import defaultdict

# 1. MT Calques & Unnatural literal translations
CALQUE_PATTERNS = {
    "cái mà / điều mà (relative clause calque)": re.compile(r'\b(những|các)?\s*(cái|điều|thứ)\s+mà\s+(tôi|bạn|cậu|chúng ta|nó)\b', re.IGNORECASE),
    "người mà (person who calque)": re.compile(r'\bngười\s+mà\s+(tôi|bạn|cậu|chúng ta)\b', re.IGNORECASE),
    "nơi mà (place where calque)": re.compile(r'\bnơi\s+mà\s+(tôi|bạn|cậu|chúng ta)\b', re.IGNORECASE),
    "làm cho có ý nghĩa (make sense)": re.compile(r'\blàm\s+(cho\s+)?có\s+ý\s+nghĩa\b', re.IGNORECASE),
    "có ý nghĩa (makes sense / is meaningful)": re.compile(r'\bđiều\s+đó\s+có\s+ý\s+nghĩa\b', re.IGNORECASE),
    "đưa ra ý nghĩa (make sense)": re.compile(r'\bđưa\s+ra\s+ý\s+nghĩa\b', re.IGNORECASE),
    "trong thực tế (in fact)": re.compile(r'\btrong\s+thực\s+tế\b', re.IGNORECASE),
    "nhìn như (look like)": re.compile(r'\bnhìn\s+như\s+(một|là)\b', re.IGNORECASE),
    "âm thanh như (sound like)": re.compile(r'\bâm\s+thanh\s+như\b', re.IGNORECASE),
    "nghe giống như là (sounds like)": re.compile(r'\bnghe\s+như\s+là\s+một\b', re.IGNORECASE),
    "mất một cái nhìn (take a look)": re.compile(r'\b(mất|uống|lấy)\s+một\s+cái\s+nhìn\b', re.IGNORECASE),
    "có một cái nhìn (have a look)": re.compile(r'\bcó\s+một\s+cái\s+nhìn\b', re.IGNORECASE),
    "cho một cái nhìn (give a look)": re.compile(r'\bcho\s+một\s+cái\s+nhìn\b', re.IGNORECASE),
    "tạo ra sự khác biệt (make a difference)": re.compile(r'\btạo\s+ra\s+sự\s+khác\s+biệt\b', re.IGNORECASE),
    "làm một chuyến đi (take a trip)": re.compile(r'\blàm\s+một\s+chuyến\s+đi\b', re.IGNORECASE),
    "ở trên một chuyến đi (on a trip)": re.compile(r'\bở\s+trên\s+một\s+chuyến\s+đi\b', re.IGNORECASE),
    "lấy nó dễ dàng (take it easy)": re.compile(r'\blấy\s+nó\s+dễ\s+dàng\b', re.IGNORECASE),
    "giữ nó lên (keep it up)": re.compile(r'\bgiữ\s+nó\s+lên\b', re.IGNORECASE),
    "trên đầu của điều đó (on top of that)": re.compile(r'\btrên\s+đầu\s+của\s+(điều\s+đó|nó)\b', re.IGNORECASE),
    "tại cuối ngày (at the end of the day)": re.compile(r'\btại\s+cuối\s+ngày\b', re.IGNORECASE),
    "đi trước (go ahead)": re.compile(r'\bđi\s+trước\s+và\b', re.IGNORECASE),
    "ra khỏi đây (out of here)": re.compile(r'\bra\s+khỏi\s+đây\b', re.IGNORECASE),
    "loại của (kind of)": re.compile(r'\bloại\s+của\b', re.IGNORECASE),
    "sắp xếp của (sort of)": re.compile(r'\bsắp\s+xếp\s+của\b', re.IGNORECASE),
    "một chút của (a bit of)": re.compile(r'\bmột\s+chút\s+của\b', re.IGNORECASE),
    "tất cả về (all about)": re.compile(r'\btất\s+cả\s+về\b', re.IGNORECASE),
    "làm việc ra (work out)": re.compile(r'\blàm\s+việc\s+ra\b', re.IGNORECASE),
    "mang lại (bring about/up)": re.compile(r'\bmang\s+lại\s+nó\b', re.IGNORECASE),
    "đặt lên (put up with)": re.compile(r'\bđặt\s+lên\s+với\b', re.IGNORECASE),
    "chăm sóc của (take care of)": re.compile(r'\bchăm\s+sóc\s+của\b', re.IGNORECASE),
}

# 2. Strict Persona checks
PERSONA_RULES = {
    # B1_Bo (Lazy) should NOT use stiff "tôi" when talking to player
    "B1_Bo_formal_toi": (re.compile(r'TalkNNpc_USen/B1_Bo/'), re.compile(r'\b(Tôi|tôi)\b')),
    # B3_Ko (Cranky) should NOT use "tớ" or "chúng tớ"
    "B3_Ko_youth_to": (re.compile(r'TalkNNpc_USen/B3_Ko/'), re.compile(r'\b(tớ|chúng tớ)\b')),
    # G1_Fu (Normal) should NOT use rude/harsh words
    "G1_Fu_harsh": (re.compile(r'TalkNNpc_USen/G1_Fu/'), re.compile(r'\b(ngu ngốc|chết tiệt|đồ khùng)\b')),
    # G4_An (Sisterly) should NOT use "anh" for herself or "em" for herself
    "G4_An_anh": (re.compile(r'TalkNNpc_USen/G4_An/'), re.compile(r'\b(anh|anh đây|anh mày)\b')),
    "G4_An_em": (re.compile(r'TalkNNpc_USen/G4_An/'), re.compile(r'\b(em|em đây)\b')),
}

calque_findings = defaultdict(list)
persona_findings = defaultdict(list)
total_files = 0
total_entries = 0

for root, _, files in os.walk("translated"):
    for file in files:
        if not file.endswith(".json"):
            continue
        total_files += 1
        fp = os.path.join(root, file)
        rel_path = os.path.relpath(fp, "translated")
        
        with open(fp, "r", encoding="utf-8") as f:
            data = json.load(f)
            
        for entry in data.get("entries", []):
            total_entries += 1
            dst = entry.get("dst", "")
            src = entry.get("src", "")
            label = entry.get("label", "")
            if not isinstance(dst, str):
                continue
                
            clean_dst = re.sub(r'\{TAG:[^}]+\}', '', dst)
            
            # Check calques
            for name, pat in CALQUE_PATTERNS.items():
                m = pat.search(clean_dst)
                if m:
                    calque_findings[name].append((rel_path, label, m.group(0), src, dst))
                    
            # Check persona
            for pname, (ff, pf) in PERSONA_RULES.items():
                if ff.search(rel_path):
                    m = pf.search(clean_dst)
                    if m:
                        persona_findings[pname].append((rel_path, label, m.group(0), src, dst))

print(f"Audit completed: {total_files} files, {total_entries} entries.")
print("\n=== CALQUE FINDINGS SUMMARY ===")
for k, v in calque_findings.items():
    print(f"  {k}: {len(v)} matches")

print("\n=== PERSONA FINDINGS SUMMARY ===")
for k, v in persona_findings.items():
    print(f"  {k}: {len(v)} matches")

# Save detailed dump
dump_data = {
    "calques": {k: [item[:4] for item in v[:50]] for k, v in calque_findings.items()},
    "persona": {k: [item[:4] for item in v[:50]] for k, v in persona_findings.items()}
}
with open("tools/deep_persona_and_mt_audit.json", "w", encoding="utf-8") as f:
    json.dump(dump_data, f, ensure_ascii=False, indent=2)
print("Saved summary to tools/deep_persona_and_mt_audit.json")
