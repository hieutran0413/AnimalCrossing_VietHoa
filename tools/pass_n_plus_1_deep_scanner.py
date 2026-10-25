import json
import os
import re
from collections import defaultdict

IDIOM_PATTERNS = {
    "trên hàng rào (on the fence)": re.compile(r'\btrên hàng rào\b', re.IGNORECASE),
    "cắn viên đạn (bite the bullet)": re.compile(r'\bcắn viên đạn\b', re.IGNORECASE),
    "đổ hạt đậu / làm đổ đậu (spill the beans)": re.compile(r'\b(làm )?đổ (hạt )?đậu\b', re.IGNORECASE),
    "dưới thời tiết (under the weather)": re.compile(r'\bdưới thời tiết\b', re.IGNORECASE),
    "kéo chân (pulling leg)": re.compile(r'\bkéo chân (tôi|cậu|bạn|mình|chị|bác|nhóc)\b', re.IGNORECASE),
    "đánh bao / đập cỏ khô (hit the sack)": re.compile(r'\b(đánh bao|đập cỏ khô)\b', re.IGNORECASE),
    "bắt trôi dạt (catch drift)": re.compile(r'\bbắt (được )?trôi dạt\b', re.IGNORECASE),
    "quy tắc ngón tay cái (rule of thumb)": re.compile(r'\bquy tắc ngón tay cái\b', re.IGNORECASE),
    "cắt góc (cut corners)": re.compile(r'\bcắt góc\b', re.IGNORECASE),
    "gọi đó là một ngày (call it a day)": re.compile(r'\bgọi đó là một ngày\b', re.IGNORECASE),
    "chân lạnh (cold feet)": re.compile(r'\bchân lạnh\b', re.IGNORECASE),
    "khoai tây đi văng (couch potato)": re.compile(r'\bkhoai tây đi văng\b', re.IGNORECASE),
    "đối mặt với âm nhạc (face the music)": re.compile(r'\bđối mặt với âm nhạc\b', re.IGNORECASE),
    "đánh quanh bụi cây (beat around bush)": re.compile(r'\bđánh quanh bụi cây\b', re.IGNORECASE),
    "sủa nhầm cây (barking wrong tree)": re.compile(r'\bsủa nhầm cây\b', re.IGNORECASE),
    "mưa chó mèo (raining cats and dogs)": re.compile(r'\bmưa chó mèo\b', re.IGNORECASE),
    "ngồi chặt (sit tight)": re.compile(r'\bngồi thật? chặt\b', re.IGNORECASE),
    "treo chặt (hang tight)": re.compile(r'\btreo thật? chặt\b', re.IGNORECASE),
    "đổ trà (spill the tea)": re.compile(r'\bđổ trà\b', re.IGNORECASE),
    "bắt cậu/em sau (catch you later)": re.compile(r'\bbắt (cậu|em|anh|cháu|bạn) sau\b', re.IGNORECASE),
    "thổ nhĩ kỳ (Turkey)": re.compile(r'\bthổ nhĩ kỳ\b', re.IGNORECASE),
    "khóa học (of course)": re.compile(r'\bkhóa học\b', re.IGNORECASE),
    "không có mồ hôi (no sweat)": re.compile(r'\bkhông (có )?mồ hôi\b', re.IGNORECASE),
    "trong đôi giày của (in sb shoes)": re.compile(r'\btrong đôi giày của\b', re.IGNORECASE),
    "mắt này sang mắt khác (eye to eye)": re.compile(r'\bmắt này sang mắt khác\b', re.IGNORECASE),
    "đốt cầu (burn bridges)": re.compile(r'\bđốt cầu\b', re.IGNORECASE),
    "băng mỏng (thin ice)": re.compile(r'\b(trên )?băng mỏng\b', re.IGNORECASE),
    "ném khăn lau (throw in towel)": re.compile(r'\bném khăn lau\b', re.IGNORECASE),
    "con voi trong phòng (elephant in room)": re.compile(r'\bcon voi trong phòng\b', re.IGNORECASE),
    "cái đinh trên đầu (hit nail on head)": re.compile(r'\b(đánh|gõ) trúng cái đinh trên đầu\b', re.IGNORECASE),
    "cho vào lò vi sóng (microwave)": re.compile(r'\bcho vào lò vi sóng\b', re.IGNORECASE),
    "nóng bỏng và lạnh lùng (hot and cold)": re.compile(r'\bnóng bỏng và lạnh lùng\b', re.IGNORECASE),
    "ngầu như dưa chuột (cool as cucumber)": re.compile(r'\b(ngầu|mát) như dưa chuột\b', re.IGNORECASE),
    "khóc vì sữa đổ (cry over spilled milk)": re.compile(r'\bkhóc (vì|trên) sữa (đã )?đổ\b', re.IGNORECASE)
}

LEAK_WORDS = [
    r'\bfab\b', r'\bcrays?\b', r'\brando\b', r'\bsuper-duper\b', r'\bbummer\b',
    r'\bdunno\b', r'\bkinda\b', r'\bsorta\b', r'\blotsa\b', r'\bnada\b',
    r'\bgeez\b', r'\bjeez\b', r'\bchillax\b', r'\bhomie\b', r'\bpeeps\b',
    r'\byolo\b', r'\bswag\b', r'\banyway\b', r'\bseriously\b', r'\bobviously\b',
    r'\bwhatever\b', r'\bliterally\b', r'\bactually\b', r'\bbasically\b'
]
LEAK_REGEX = re.compile("|".join(LEAK_WORDS), re.IGNORECASE)

PRONOUN_CHECKS = {
    "KO_em (Cranky says em)": (re.compile(r'TalkNNpc_USen/B3_Ko/'), re.compile(r'\b(em|em ấy)\b', re.IGNORECASE)),
    "AN_anh (Sisterly says anh)": (re.compile(r'TalkNNpc_USen/G4_An/'), re.compile(r'\b(anh|anh đây)\b', re.IGNORECASE)),
    "HA_to (Jock says to)": (re.compile(r'TalkNNpc_USen/B2_Ha/'), re.compile(r'\btớ\b', re.IGNORECASE)),
}

idiom_matches = defaultdict(list)
leak_matches = []
pronoun_matches = defaultdict(list)

file_count = 0
for root, _, files in os.walk("translated"):
    for file in files:
        if not file.endswith(".json"):
            continue
        file_count += 1
        fp = os.path.join(root, file)
        rel_path = os.path.relpath(fp, "translated")
        
        with open(fp, "r", encoding="utf-8") as f:
            data = json.load(f)
                
        for entry in data.get("entries", []):
            text = entry.get("dst", "")
            label = entry.get("label", "")
            if not isinstance(text, str):
                continue
                
            # Check idioms
            for idiom_name, pattern in IDIOM_PATTERNS.items():
                if pattern.search(text):
                    idiom_matches[idiom_name].append((rel_path, label, text))
                    
            # Check leaks
            text_clean = re.sub(r'\{TAG:[^}]+\}', '', text)
            clean_m = LEAK_REGEX.findall(text_clean)
            if clean_m:
                leak_matches.append((rel_path, label, clean_m, text))
                    
            # Check pronouns
            for p_name, (file_filter, p_regex) in PRONOUN_CHECKS.items():
                if file_filter.search(rel_path):
                    m = p_regex.search(text)
                    if m:
                        pronoun_matches[p_name].append((rel_path, label, m.group(0), text))

print(f"Scanned {file_count} files across entries.")
print("=== IDIOM MATCHES SUMMARY ===")
for k, v in idiom_matches.items():
    print(f"  {k}: {len(v)} matches")

print(f"\n=== LEAK MATCHES SUMMARY ===")
print(f"  Total English leak instances: {len(leak_matches)}")

print(f"\n=== PRONOUN MATCHES SUMMARY ===")
for k, v in pronoun_matches.items():
    print(f"  {k}: {len(v)} matches")
