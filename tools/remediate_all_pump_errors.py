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
    # Shoes: pumps
    ("String_USen/Outfit/GroupName/STR_OutfitGroupName_Shoes.msbt.json", "1135",
     "Máy bơm Labelle", "Giày cao gót Labelle"),
    ("String_USen/Outfit/GroupName/STR_OutfitGroupName_Shoes.msbt.json", "1217",
     "máy bơm cưới", "Giày cao gót cô dâu"),
    ("String_USen/Outfit/GroupName/STR_OutfitGroupName_Shoes.msbt.json", "1453",
     "máy bơm cơ bản", "Giày bít mũi cổ điển"),
    ("String_USen/Outfit/GroupName/STR_OutfitGroupName_Shoes.msbt.json", "521",
     "Máy bơm mũi tròn bằng nhựa vinyl", "Giày cao gót mũi tròn bằng nhựa vinyl"),
    ("String_USen/Outfit/GroupName/STR_OutfitGroupName_Shoes.msbt.json", "768",
     "bơm da báo", "Giày cao gót da báo"),

    # Dialogue pumps
    ("TalkNNpc_USen/B1_Bo/HotelGuest/BO_HotelGuest.msbt.json", "521_03",
     "Máy bơm không có gì\ntớ vui hơn là nghe những điều đó\ngiai điệu,",
     "Không có gì làm tớ phấn chấn hơn\nkhi nghe những giai điệu đó,"),

    ("TalkNNpc_USen/B2_Ha/GEvent/HA_GEvent_Carnival.msbt.json", "011",
     "Cố tìm chỗ lông bơm lên\nđôi mắt của cậu quá. {TAG:0e000a0002000000}Cơ mắt là một\nwaaay nhóm cơ được bơm kém.",
     "Đảo mắt tìm lông vũ cũng là bài tập cho cơ mắt đấy. {TAG:0e000a0002000000}Cơ mắt đúng là nhóm cơ\nít được rèn luyện nhất trần đời."),

    ("TalkNNpc_USen/B2_Ha/Spot/HA_Spot_Tailor.msbt.json", "303",
     "Cậu bơm sắt nhiều quá rồi dạo này có lẽ tớ sắp nổ tung rồi ra khỏi áo của tớ!",
     "Dạo này tớ đẩy tạ hăng quá nên cơ bắp sắp làm bục cả áo ra rồi này!"),

    ("TalkNNpc_USen/B2_Ha/Spot/HA_Spot_Camp_Quest.msbt.json", "006",
     "sẽ khiến tớ bị BƠM!",
     "sẽ làm tớ HƯNG PHẤN KINH KHỦNG!"),

    ("TalkNNpc_USen/B2_Ha/GEvent/HA_GEvent_Countdown.msbt.json", "019",
     "Năm nay tớ đã bơm được một tấn sắt.",
     "Năm nay tớ đã nâng được không biết bao nhiêu tạ sắt đấy nhé."),

    ("TalkNNpc_USen/B2_Ha/Spot/HA_Spot_Camp.msbt.json", "101_02",
     "Chỉ cần nói điều đó làm tớ hiểu bơm. Tớ sẽ đi làm vài việc bộ bổ sung!",
     "Chỉ cần nói đến đó thôi là tớ đã sục sôi khí thế rồi. Tớ phải đi tập thêm vài hiệp nữa mới được!"),

    ("TalkNNpc_USen/B3_Ko/HotelGuest/KO_HotelGuest.msbt.json", "521_01",
     "chỉ là thứ khiến bác phải bơm máu.",
     "chính là thứ khiến máu trong người bác sôi sục lên đấy."),

    ("TalkSNpc_USen/sza/GEvent/SP_sza_GEvent_Fireworks.msbt.json", "050",
     "Sẽ luôn có một màn trình diễn pháo hoa như thế bơm adrenaline của tôi!",
     "Một màn pháo hoa đỉnh cao như vậy luôn khiến tim mình đập rộn ràng!"),

    ("TalkSNpc_USen/grf/SP_grf_Spot_WherearenGarden.msbt.json", "111_02",
     "Chỉ cần ngồi đây là có được thiết kế của tôi rồi bơm máu.",
     "Chỉ cần ngồi ngắm thôi cũng đủ thắp lên ngọn lửa sáng tạo trong tôi."),
]

success = 0
failed = 0
for filepath, label, old_text, new_text in FIXES:
    if safe_replace(filepath, label, old_text, new_text):
        success += 1
    else:
        failed += 1

print(f"\nPump remediation completed: {success} succeeded, {failed} failed.")
