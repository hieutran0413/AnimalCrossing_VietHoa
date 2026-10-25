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
    # Greet Fine2
    ("TalkNNpc_USen/B2_Ha/Greet/HA_Greet_Fine2.msbt.json", "011",
     re.compile(r'Chẳng\s*có\s*gì\s*giống\s*đi\s*bộ\s*vào\s*ban\s*đêm\s*để\s*đón\s*cậu\s*tất\s*cả\s*đã\s*được\s*bơm\s*lên,\s*phải\s*không\?', re.IGNORECASE),
     "Đi bộ đêm làm tinh thần cậu phấn chấn hẳn lên, đúng không?"),

    # FreeA Always 036_01
    ("TalkNNpc_USen/B2_Ha/Free/HA_FreeA_Always.msbt.json", "036_01",
     re.compile(r'nghĩ\s*đến\s*việc\s*bơm\s*lên\s*một\s*hoặc\s*hai\s*sở\s*thích\s*khác', re.IGNORECASE),
     "nghĩ đến việc thử thêm một hai sở thích mới"),

    # FreeA Week 001
    ("TalkNNpc_USen/B2_Ha/Free/HA_FreeA_Week.msbt.json", "001",
     re.compile(r'Sẽ\s*làm\s*cho\s*những\s*cơ\s*bắp\s*này\s*được\s*bơm\s*lên!', re.IGNORECASE),
     "Phải làm cho những múi cơ này căng tràn sức sống mới được!"),

    # FreeC Genre 003
    ("TalkNNpc_USen/B2_Ha/Free/HA_FreeC_FurnitureP_Genre.msbt.json", "003",
     re.compile(r'Tớ\s*có\s*thể\s*bơm\s*sắt\s*tới,', re.IGNORECASE),
     "để vừa nghe vừa đẩy tạ,"),

    # FreeC Genre 025
    ("TalkNNpc_USen/B2_Ha/Free/HA_FreeC_FurnitureP_Genre.msbt.json", "025",
     re.compile(r'cậu\s*phải\s*được\s*bơm\s*để\s*có\s*một\s*cái\s*gì\s*đó\s*nổi\s*tiếng\s*như\s*thế', re.IGNORECASE),
     "cậu hẳn là sướng rơn khi sở hữu một tác phẩm trứ danh như thế"),

    # FreeE Event 020
    ("TalkNNpc_USen/B2_Ha/Free/HA_FreeE_Event.msbt.json", "020",
     re.compile(r'cậu\s*có\s*phải\s*được\s*bơm,\s*\{TAG:0e006e0003000000\}\?\s*\{TAG:0e000a00000002002800\}\{TAG:0e0028003500040000cd0000\}Cậu\s*BIẾT\s*tớ\s*rồi!', re.IGNORECASE),
     "cậu đã thấy rạo rực chưa, {TAG:0e006e0003000000}? {TAG:0e000a00000002002800}{TAG:0e0028003500040000cd0000}Tớ thì hưng phấn khỏi phải bàn rồi!"),

    # FreeA AlwaysA 049
    ("TalkNNpc_USen/B2_Ha/Free/HA_FreeA_AlwaysA.msbt.json", "049",
     re.compile(r'thành\s*cơ\s*hội\s*để\s*bơm,', re.IGNORECASE),
     "thành cơ hội tập luyện cơ bắp,"),

    # FreeD Rumor Favorite 032_02
    ("TalkNNpc_USen/B2_Ha/Free/HA_FreeD_RumorP_Favorite.msbt.json", "032_02",
     re.compile(r'nhưng\s*cậu\s*đang\s*hiểu\s*tớ\s*rồi\s*bơm\s*thử\s*đi,', re.IGNORECASE),
     "nhưng cậu làm tớ háo hức muốn thử ghê,"),

    # FreeC Theme 029
    ("TalkNNpc_USen/B2_Ha/Free/HA_FreeC_FurnitureP_Theme.msbt.json", "029",
     re.compile(r'tớ\s*có\s*thể\s*cảm\s*nhận\s*được\s*máu\s*của\s*mình\s*bơm', re.IGNORECASE),
     "tớ cảm thấy máu trong người đang sôi sục"),

    # Countdown 030
    ("TalkNNpc_USen/B2_Ha/GEvent/HA_GEvent_Countdown.msbt.json", "030",
     re.compile(r'Đã\s*đến\s*lúc\s*rồi\s*được\s*bơm!', re.IGNORECASE),
     "Đã đến lúc quẩy hết mình rồi!"),

    # Tailor 303
    ("TalkNNpc_USen/B2_Ha/Spot/HA_Spot_Tailor.msbt.json", "303",
     re.compile(r'Cậu\s*bơm\s*sắt\s*nhiều\s*quá\s*rồi\s*dạo\s*này\s*có\s*lẽ\s*tớ\s*sắp\s*nổ\s*tung\s*rồi\s*ra\s*khỏi\s*áo\s*của\s*tớ!', re.IGNORECASE),
     "Dạo này tớ đẩy tạ hăng quá nên cơ bắp sắp làm bục cả áo ra rồi này!"),

    # Missing 30
    ("TalkNNpc_USen/B2_Ha/React/HA_React_Missing30.msbt.json", "004_01",
     re.compile(r'Chỉ\s*cần\s*nói\s*điều\s*đó\s*làm\s*tớ\s*hiểu\s*bơm\.\s*Tớ\s*sẽ\s*đi\s*làm\s*vài\s*việc\s*bộ\s*bổ\s*sung!', re.IGNORECASE),
     "Chỉ cần nói đến đó thôi là tớ đã sục sôi khí thế rồi. Tớ phải đi tập thêm vài hiệp nữa mới được!"),

    # First Acquaintance 412_03
    ("TalkNNpc_USen/B2_Ha/React/HA_React_First_Acquaintance.msbt.json", "412_03",
     re.compile(r'Cậu\s*bơm\s*à\?\s*\{TAG:0e000a0002000000\}Tớ\s*phấn\s*khích\s*quá\.', re.IGNORECASE),
     "Cậu thấy phấn khích không? {TAG:0e000a0002000000}Tớ thì hào hứng lắm luôn rồi."),

    # New Year Chinese 005
    ("TalkNNpc_USen/B2_Ha/React/HA_React_NewYear_Chinese.msbt.json", "005",
     re.compile(r'Cậu\s*đã\s*bơm\?\s*\{TAG:0e000a00000002002800\}\{TAG:0e0028002500040000cd0000\}Trông\s*cậu\s*rất\s*phấn\s*khích\.\s*\{TAG:0e000a0002000000\}\s*Và\s*tớ\s*biết\s*tớ\s*bơm,', re.IGNORECASE),
     "Cậu đã thấy hưng phấn chưa? {TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000}Trông cậu tràn đầy năng lượng đấy. {TAG:0e000a0002000000}Tớ cũng đang hừng hực khí thế đây này,"),

    # Cooking 003
    ("TalkNNpc_USen/B2_Ha/React/HA_React_Cooking.msbt.json", "003",
     re.compile(r'nếu\s*cậu\s*bơm\s*khí\s*vào\s*bếp\s*của\s*mình\s*trò\s*chơi,', re.IGNORECASE),
     "nếu cậu có hứng thú nâng tầm tài nghệ nấu nướng,"),

    # Cranky KO_HotelGuest 521_01
    ("TalkNNpc_USen/B3_Ko/HotelGuest/KO_HotelGuest.msbt.json", "521_01",
     re.compile(r'thứ\s*khiến\s*bác\s*phải\s*bơm\s*máu\.', re.IGNORECASE),
     "thứ khiến máu trong người bác sôi sục lên đấy."),

    # Isabelle Fireworks 050
    ("TalkSNpc_USen/sza/GEvent/SP_sza_GEvent_Fireworks.msbt.json", "050",
     re.compile(r'Sẽ\s*luôn\s*có\s*một\s*màn\s*trình\s*diễn\s*pháo\s*hoa\s*như\s*thế\s*bơm\s*adrenaline\s*của\s*tôi!', re.IGNORECASE),
     "Một màn pháo hoa đỉnh cao như vậy luôn khiến tim mình đập rộn ràng!"),

    # Gracie WherearenGarden 111_02
    ("TalkSNpc_USen/grf/SP_grf_Spot_WherearenGarden.msbt.json", "111_02",
     re.compile(r'có\s*được\s*thiết\s*kế\s*của\s*tôi\s*rồi\s*bơm\s*máu\.', re.IGNORECASE),
     "thắp lên ngọn lửa sáng tạo trong tôi."),
]

success = 0
failed = 0
for filepath, label, pattern, replacement in RULES:
    if regex_replace_entry(filepath, label, pattern, replacement):
        success += 1
    else:
        failed += 1

print(f"\nJock pump remediations: {success} succeeded, {failed} failed.")
