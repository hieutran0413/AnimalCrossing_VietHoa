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
    # 2. Flick roommate
    ("TalkSNpc_USen/bey/SP_bey_daily.msbt.json", "213",
     "nó chỉ là có ý nghĩa.",
     "ở chung với nhau kể cũng hợp lý."),

    # 3. Hospital prep
    ("TalkSNpc_USen/otg/SP_otg_07_WherearenEvent_Hospital.msbt.json", "001",
     "Chỉ có sự chuẩn bị mới có ý nghĩa.",
     "chuẩn bị trước chu đáo là điều hoàn toàn hợp lý."),

    # 4. Lazy book chapter
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeD_RumorN1.msbt.json", "013_03",
     "chương này lại có ý nghĩa nữa.",
     "câu chuyện từng chương mới đâu vào đấy được."),

    # 5. Lazy melting furniture
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeC_FurnitureP_Theme.msbt.json", "002",
     "Đồ đạc của cậu chẳng có ý nghĩa gì cả",
     "Đống nội thất của cậu lạ lùng kỳ quặc ghê"),

    # 6. Lazy in the dark
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeA_AlwaysA.msbt.json", "013",
     "KHÔNG CÓ GÌ CÓ Ý NGHĨA TRONG BÓNG TỐI!",
     "TRONG BÓNG TỐI CHẲNG CÓ GÌ THEO LẼ THƯỜNG CẢ!"),

    # 13. Lazy shop at festival
    ("TalkNNpc_USen/B1_Bo/Spot/BO_Spot_Camp.msbt.json", "108",
     "Chà, điều đó chỉ có ý nghĩa khi một người dân địa phương\ncửa hàng sẽ tham gia vào một hoạt động địa phương\nlễ hội.",
     "Chà, một cửa hàng trên đảo tham gia vào lễ hội của đảo là điều đương nhiên rồi."),

    # 14. Normal school lecture
    ("TalkNNpc_USen/G1_Fu/OneRoom/FU_Facility_School.msbt.json", "002_01",
     "Đã làm tất cả những gì chúng mình đã làm hôm nay có ý nghĩa với bạn không,",
     "Những gì chúng mình học hôm nay cậu có hiểu hết không,"),

    # 15. Normal tailor materials
    ("TalkNNpc_USen/G1_Fu/React/FU_React_Shopping_Tailor.msbt.json", "002",
     "Nên mình nghĩ nó có ý nghĩa ở chỗ mùa hè",
     "Nên mình nghĩ mùa hè"),

    # 16. Snooty knifejaw
    ("TalkNNpc_USen/G3_Ot/GEvent/OT_GEvent_Harvest.msbt.json", "1027",
     "vậy nó chỉ có ý nghĩa thôi,",
     "thế nên kết hợp như vậy là chuẩn bài nhất rồi,"),

    # 17. Snooty amazing voice
    ("TalkNNpc_USen/G3_Ot/Conv/OT_Conv_GE.msbt.json", "104",
     "vậy nên nó hoàn toàn có ý nghĩa",
     "người ta mê mẩn cũng phải thôi"),

    # 18. Snooty designed for me
    ("TalkNNpc_USen/G3_Ot/OneRoom/OT_Spot_WherearenGarden.msbt.json", "111_02",
     "Cái nào thôi có ý nghĩa. {TAG:0e000a0002000000}Bạn thiết kế nó cho rốt cuộc là tôi,",
     "Mà cũng đúng thôi. {TAG:0e000a0002000000}Rốt cuộc thì chính cưng đã thiết kế nơi này cho tôi mà,"),

    # 19. Snooty school lesson
    ("TalkNNpc_USen/G3_Ot/OneRoom/OT_Facility_School.msbt.json", "002_02",
     "Đã làm tất cả điều đó có ý nghĩa? {TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000}Cho dù có bây giờ thì không, cuối cùng nó sẽ như vậy.",
     "Các em có hiểu hết bài chưa nào? {TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000}Dù giờ chưa hiểu thì dần dần rồi cũng sẽ ngộ ra thôi."),

    # 20. Snooty makes sense to me
    ("TalkNNpc_USen/G3_Ot/React/OT_React_Anger.msbt.json", "103_a",
     "Có ý nghĩa với mình.",
     "Nghe cũng có lý."),

    # 21. Smug bunny day magic
    ("TalkNNpc_USen/B4_Zk/Free/ZK_FreeF_Easter.msbt.json", "101",
     "Nó không cần phải có ý nghĩa!",
     "Phép thuật thì cần gì phải theo logic chứ!"),

    # 22. Smug brand
    ("TalkNNpc_USen/B4_Zk/Approach/ZK_ApproachB_Greeting.msbt.json", "007",
     "thì không có ý nghĩa để pha loãng nó.",
     "thì pha loãng nó chẳng hợp lý chút nào."),

    # 23. Smug distance heart
    ("TalkNNpc_USen/B4_Zk/HotelGuest/ZK_HotelGuest.msbt.json", "103_03",
     "Nó chưa bao giờ có ý nghĩa với tôi dù sao đi nữa.",
     "Dù sao thì tôi cũng chẳng tin vào cái lý thuyết đó."),

    # 24. Cranky makes sense right
    ("TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorOP_Favorite.msbt.json", "001_03_a",
     "Có ý nghĩa, phải không?",
     "Hợp lý quá còn gì?"),

    # 25. Peppy art doesn't make sense
    ("TalkNNpc_USen/G2_Ge/Conv/GE_Conv_BO.msbt.json", "106",
     "Nó không phải được cho là có ý nghĩa.",
     "Đã là nghệ thuật thì cần gì phải hiểu được chứ."),
]

success = 0
failed = 0
for filepath, label, old_text, new_text in FIXES:
    if safe_replace(filepath, label, old_text, new_text):
        success += 1
    else:
        failed += 1

print(f"\nMake sense remediation completed: {success} succeeded, {failed} failed.")
