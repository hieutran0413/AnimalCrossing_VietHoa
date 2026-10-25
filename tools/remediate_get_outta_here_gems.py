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
    # 1. Cranky bee buzz fella
    ("TalkNNpc_USen/B3_Ko/React/KO_React_Run.msbt.json", "003",
     "Ra khỏi đây ngay! Đi vòng quanh một số bác chàng khác!",
     "Biến đi cho khuất mắt ta! Đi mà vo ve quanh đứa khác ấy!"),

    # 2. Cranky leaving visit
    ("TalkNNpc_USen/B3_Ko/Spot/KO_Spot_VisitP.msbt.json", "402",
     "Thôi, bác nên ra khỏi đây trước Bác cảm thấy quá thoải mái.",
     "Thôi, bác phải xin phép về trước kẻo lại ngồi lâu quá đâm lười."),

    # 3. Cranky birthday cake
    ("TalkNNpc_USen/B3_Ko/GEvent/KO_GEvent_BirthdayN_H.msbt.json", "065",
     "Không để cháu ra khỏi đây mà không có",
     "Bác đâu thể để cháu về mà chưa ăn"),

    # 4. Lazy moving away
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeD_Moving.msbt.json", "003",
     "Chỉ còn chút nữa thôi là tớ sẽ ra khỏi đây đi,",
     "Chỉ còn chút xíu nữa thôi là tớ phải dọn đi rồi,"),

    # 5. Peppy KK Fest invitation
    ("TalkNNpc_USen/G2_Ge/OneRoom/GE_Facility_KKFes.msbt.json", "105",
     "Hả, cậu đang mời TÔI?! {TAG:0e000a0003000000}Vâng, tớ sẽ thích!",
     "Hả, cậu mời TỚ á?! {TAG:0e000a0003000000}Có chứ, tớ thích mê luôn!"),

    # 6. Sisterly garden
    ("TalkNNpc_USen/G4_An/OneRoom/AN_Facility_Hospital.msbt.json", "403_05",
     "Điểm dừng đầu tiên khi chị ra khỏi đây là chắc chắn là khu vườn của chị rồi,",
     "Rời khỏi đây là chị phải phi ngay về khu vườn của mình,"),
]

success = 0
failed = 0
for filepath, label, old_text, new_text in FIXES:
    if safe_replace(filepath, label, old_text, new_text):
        success += 1
    else:
        failed += 1

print(f"\nRemediation completed: {success} succeeded, {failed} failed.")
