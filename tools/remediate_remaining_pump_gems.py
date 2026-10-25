#!/usr/bin/env python3
import json
import re
import os

TAG_REGEX = re.compile(r'\{TAG:[0-9a-fA-F]+\}')

def get_tags(text):
    return TAG_REGEX.findall(text)

def safe_replace(filepath, label, old_text, new_text):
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
            if old_text not in orig:
                print(f"Target text not found in {filepath}::{label}")
                print(f"  Target: {repr(old_text)}")
                print(f"  Actual: {repr(orig)}")
                return False
                
            orig_tags = get_tags(orig)
            modified = orig.replace(old_text, new_text)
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

FIXES = [
    # 1. Jock house coordinate PUMPED
    ("TalkNNpc_USen/B2_Ha/React/HA_React_AfterCoordinateNpcHouse.msbt.json", "001_03",
     "BƠM!", "HÁO HỨC LẮM LUÔN ĐẤY!"),

    # 2. Sisterly blood pumping
    ("TalkNNpc_USen/G4_An/Free/AN_FreeA_Questions.msbt.json", "042",
     "nó có bơm máu,", "nó giúp máu lưu thông tốt hơn đấy,"),

    # 3. Peppy anime pumped into eyes
    ("TalkNNpc_USen/G2_Ge/Free/GE_FreeD_RumorP_Favorite.msbt.json", "104_04",
     "có anime bơm vào mắt cậu trong hai giờ liên tục",
     "đắm chìm ngấu nghiến anime suốt hai tiếng đồng hồ"),

    # 4. Jock pumping up candy stash
    ("TalkNNpc_USen/B2_Ha/React/HA_React_DIY.msbt.json", "036",
     "bơm đầy kho kẹo của cậu.", "tiếp thêm kẹo cho kho đồ của cậu."),
    ("TalkNNpc_USen/B2_Ha/React/HA_React_Cooking.msbt.json", "035",
     "bơm đầy kho kẹo của cậu.", "tiếp thêm kẹo cho kho đồ của cậu."),

    # 5. Jock mail wallet
    ("Mail_USen/NNpc/B2_Ha/MAIL_HA_ReSpecial.msbt.json", "111",
     "Đã đến lúc bơm căng ví của tớ!", "Đã đến lúc làm căng phồng chiếc ví của tớ rồi!"),
]

success = 0
failed = 0
for filepath, label, old_text, new_text in FIXES:
    if safe_replace(filepath, label, old_text, new_text):
        success += 1
    else:
        failed += 1

print(f"\nRemaining pump fixes: {success} succeeded, {failed} failed.")
