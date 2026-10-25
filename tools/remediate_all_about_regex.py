#!/usr/bin/env python3
import json
import re
import os

TAG_REGEX = re.compile(r'\{TAG:[0-9a-fA-F]+\}')

def get_tags(text):
    return TAG_REGEX.findall(text)

def regex_replace_entry(filepath, label, pattern, replacement):
    full_path = os.path.join('/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/translated', filepath)
    if not os.path.exists(full_path):
        print(f"File not found: {full_path}")
        return False
        
    with open(full_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    found = False
    for entry in data.get('entries', []):
        if entry.get('label') == label:
            orig = entry.get('dst', '')
            if not pattern.search(orig):
                print(f"Pattern not found in {filepath}::{label}")
                return False
                
            orig_tags = get_tags(orig)
            modified = pattern.sub(replacement, orig)
            mod_tags = get_tags(modified)
            
            if orig_tags != mod_tags:
                print(f"TAG MISMATCH in {filepath}::{label}!")
                print(f"  Old tags: {orig_tags}")
                print(f"  New tags: {mod_tags}")
                return False
                
            entry['dst'] = modified
            found = True
            break
            
    if found:
        with open(full_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"Successfully updated {filepath}::{label}")
        return True
    else:
        print(f"Label not found: {label} in {filepath}")
        return False

RULES = [
    # 1. Tom Nook
    ("TalkSNpc_USen/rco/SP_rco_03_PcHouseTent.msbt.json", "021_01",
     re.compile(r'học\s*hỏi\s*tất\s*cả\s*về\s*hòn\s*đảo', re.IGNORECASE),
     "tìm hiểu tường tận về hòn đảo"),

    # 2. Isabelle
    ("TalkSNpc_USen/sza/v2_0_0/SP_sza_0_common_v2.msbt.json", "102",
     re.compile(r'nhưng\s*hôm\s*nay\s*sẽ\s*là\s*tất\s*cả\s*về\s*tận\s*hưởng\s*ngày\s*hôm\s*nay!', re.IGNORECASE),
     "nhưng hôm nay tụi mình cứ thoải mái tận hưởng trọn vẹn ngày vui này nhé!"),

    # 3. Lazy Halloween 101
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeF_Halloween.msbt.json", "101",
     re.compile(r'và\s*đó\s*là\s*điều\s*Halloween\s*là\s*tất\s*cả\s*về!', re.IGNORECASE),
     "và đó mới đúng là tinh thần của ngày lễ Halloween chứ!"),

    # 4. Lazy Halloween 102
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeF_Halloween.msbt.json", "102",
     re.compile(r'đó\s*không\s*phải\s*là\s*tất\s*cả\s*về\s*những\s*nỗi\s*sợ\s*hãi—có\s*cả\s*kẹo\s*nữa!', re.IGNORECASE),
     "đâu chỉ toàn những trò dọa ma dọa quỷ—còn có cả kẹo ngon nữa chứ!"),

    # 5. Lazy Life perspective
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeD_RumorP_Action.msbt.json", "126_02",
     re.compile(r'Cuộc\s*sống\s*là\s*tất\s*cả\s*về\s*phối\s*cảnh,', re.IGNORECASE),
     "Cuộc sống quan trọng nhất là góc nhìn thôi mà,"),

    # 6. Lazy birthday 005
    ("TalkNNpc_USen/B1_Bo/GEvent/BO_GEvent_BirthdayN_H.msbt.json", "005",
     re.compile(r'Họ\s*là\s*tất\s*cả\s*về\s*bánh\s*và\s*quà!', re.IGNORECASE),
     "Cứ có bánh kem với quà là tuyệt nhất rồi!"),

    # 7. Lazy missing 7 days
    ("TalkNNpc_USen/B1_Bo/React/BO_React_Missing7.msbt.json", "001_01",
     re.compile(r'Nói\s*cho\s*tớ\s*biết\s*TẤT\s*CẢ\s*về\s*nó!', re.IGNORECASE),
     "Kể cho tớ nghe tường tận mọi chuyện đi!"),

    # 8. Sisterly welcome migrants
    ("TalkNNpc_USen/G4_An/Approach/AN_ApproachE_WelcomeMigrants.msbt.json", "004",
     re.compile(r'Chị\s*là\s*tất\s*cả\s*về\s*sự\s*rung\s*cảm\s*chị\s*em\s*mình\s*đang\s*có\s*bây\s*giờ\.', re.IGNORECASE),
     "Chị cực kỳ kết cái không khí chị em mình đang có bây giờ."),

    # 9. Smug resume
    ("TalkNNpc_USen/B4_Zk/React/ZK_React_First_Stranger.msbt.json", "204",
     re.compile(r'Tôi\s*là\s*tất\s*cả\s*về', re.IGNORECASE),
     "Sở trường của tôi là"),

    # 10. Jock teammates
    ("TalkNNpc_USen/B2_Ha/React/HA_React_First_Stranger.msbt.json", "302_02",
     re.compile(r'Tớ\s*là\s*tất\s*cả\s*về\s*một\s*số', re.IGNORECASE),
     "Tớ cực kỳ đam mê môn"),

    # 11 & 12. Peppy KK concert
    ("TalkNNpc_USen/G2_Ge/Approach/GE_ApproachE_MainSeq.msbt.json", "101_01",
     re.compile(r'Tớ\s*nghe\s*thấy\s*TẤT\s*CẢ\s*về\s*những\s*gì\s*cậu\s*đang\s*làm', re.IGNORECASE),
     "Tớ đã nghe tường tận mọi chuyện cậu làm"),
    ("TalkNNpc_USen/G2_Ge/Approach/GE_ApproachE_MainSeq.msbt.json", "101_02",
     re.compile(r'Tớ\s*nghe\s*thấy\s*TẤT\s*CẢ\s*về\s*những\s*gì\s*cậu\s*đang\s*làm', re.IGNORECASE),
     "Tớ đã nghe tường tận mọi chuyện cậu làm"),

    # 13. Peppy New Year sequel
    ("TalkNNpc_USen/G2_Ge/React/GE_React_NewYear_Chinese.msbt.json", "004",
     re.compile(r'Vậy\s*là\s*tớ\s*TẤT\s*CẢ\s*về\s*phần\s*tiếp\s*theo\s*của', re.IGNORECASE),
     "Nên tớ cực kỳ hóng phần tiếp theo của"),

    # 14. Peppy Camp tell friends
    ("TalkNNpc_USen/G2_Ge/Spot/GE_Spot_Camp.msbt.json", "502_02",
     re.compile(r'Tớ\s*sẽ\s*nói\s*với\s*tớ\s*bạn\s*bè\s*tất\s*cả\s*về', re.IGNORECASE),
     "Tớ sẽ kể cho bạn bè nghe tường tận về"),
]

success = 0
failed = 0
for filepath, label, pattern, replacement in RULES:
    if regex_replace_entry(filepath, label, pattern, replacement):
        success += 1
    else:
        failed += 1

print(f"\nRegex remediations: {success} succeeded, {failed} failed.")
