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
    ("TalkSNpc_USen/bey/SP_bey_daily.msbt.json", "213",
     "nó\nchỉ là có ý nghĩa.",
     "ở chung với nhau kể cũng hợp lý."),

    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeA_AlwaysA.msbt.json", "013",
     "KHÔNG CÓ GÌ CÓ Ý NGHĨA\nTỐI TỐI!",
     "TRONG BÓNG TỐI CHẲNG CÓ GÌ THEO LẼ THƯỜNG CẢ!"),

    ("TalkNNpc_USen/G1_Fu/OneRoom/FU_Facility_KKFes.msbt.json", "108",
     "Chà, điều đó chỉ có ý nghĩa khi một người dân địa phương\ncửa hàng sẽ tham gia vào một hoạt động địa phương\nlễ hội.",
     "Chà, một cửa hàng trên đảo tham gia vào lễ hội địa phương là điều đương nhiên rồi."),

    ("TalkNNpc_USen/G1_Fu/OneRoom/FU_Facility_School.msbt.json", "002_01",
     "Đã làm tất cả những gì chúng mình đã làm hôm nay\ncó ý nghĩa với bạn không,",
     "Những gì chúng mình học hôm nay cậu có hiểu hết không,"),

    ("TalkNNpc_USen/G1_Fu/React/FU_React_Shopping_Tailor.msbt.json", "002",
     "Nên mình nghĩ nó có ý nghĩa ở chỗ\nmùa hè",
     "Nên mình nghĩ mùa hè"),

    ("TalkNNpc_USen/G3_Ot/GEvent/OT_GEvent_Harvest.msbt.json", "1027",
     "vậy\nnó chỉ có ý nghĩa thôi,",
     "thế nên kết hợp như vậy là chuẩn bài nhất rồi,"),

    ("TalkNNpc_USen/G3_Ot/Conv/OT_Conv_GE.msbt.json", "104",
     "Tôi biết\ncó một giọng nói tuyệt vời, vậy nên nó\nhoàn toàn có ý nghĩa",
     "Tôi sở hữu giọng ca đỉnh cao đến thế, người ta mê mẩn cũng phải thôi"),

    ("TalkNNpc_USen/G3_Ot/OneRoom/OT_Spot_WherearenGarden.msbt.json", "111_02",
     "Cái nào thôi\ncó ý nghĩa. {TAG:0e000a0002000000}Bạn thiết kế nó cho\nrốt cuộc là tôi,",
     "Mà cũng đúng thôi. {TAG:0e000a0002000000}Rốt cuộc thì chính cưng đã thiết kế nơi này cho tôi mà,"),

    ("TalkNNpc_USen/G3_Ot/OneRoom/OT_Facility_School.msbt.json", "002_02",
     "Đã làm\ntất cả điều đó có ý nghĩa? {TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000}Cho dù có\nbây giờ thì không, cuối cùng nó sẽ như vậy.",
     "Các em có hiểu hết bài chưa nào? {TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000}Dù giờ chưa hiểu thì dần dần rồi cũng sẽ ngộ ra thôi."),

    ("TalkNNpc_USen/B4_Zk/Approach/ZK_ApproachB_Greeting.msbt.json", "007",
     "thì không\ncó ý nghĩa để pha loãng nó.",
     "thì pha loãng nó chẳng hợp lý chút nào."),

    ("TalkNNpc_USen/B4_Zk/HotelGuest/ZK_HotelGuest.msbt.json", "103_03",
     "Nó chưa bao giờ có ý nghĩa với tôi\ndù sao đi nữa.",
     "Dù sao thì tôi cũng chẳng tin vào cái lý thuyết đó."),

    ("TalkNNpc_USen/G2_Ge/Conv/GE_Conv_BO.msbt.json", "106",
     "Nó không phải\nđược cho là có ý nghĩa.",
     "Đã là nghệ thuật thì cần gì phải hiểu được chứ."),
]

success = 0
failed = 0
for filepath, label, old_text, new_text in FIXES:
    if safe_replace(filepath, label, old_text, new_text):
        success += 1
    else:
        failed += 1

print(f"\nFinal 12 make sense fixes: {success} succeeded, {failed} failed.")
