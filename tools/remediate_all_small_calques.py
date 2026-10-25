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
    # have a look (có một cái nhìn)
    ("TalkSNpc_USen/fox/SP_fox.msbt.json", "203",
     re.compile(r'có\s*một\s*cái\s*nhìn', re.IGNORECASE),
     "ngắm nghía cho thật kỹ"),
    ("TalkSNpc_USen/fox/SP_fox_02_Commune.msbt.json", "021",
     re.compile(r'có\s*một\s*cái\s*nhìn', re.IGNORECASE),
     "ngắm nghía cho thật kỹ"),
    ("TalkSNpc_USen/ForCafe/Normal_Sitting/SP_CafeSitting_ows.msbt.json", "011_11",
     re.compile(r'có\s*một\s*cái\s*nhìn\s*đáng\s*yêu\s*về\s*các\s*vì\s*sao', re.IGNORECASE),
     "ngắm nhìn bầu trời sao tuyệt đẹp"),

    # take a look (lấy/mất một cái nhìn)
    ("TalkNNpc_USen/G3_Ot/Quest/OT_Quest_LostProperty_Begin.msbt.json", "024",
     re.compile(r'lấy\s*một\s*cái\s*nhìn\s*khác\.', re.IGNORECASE),
     "đi tìm kiếm lại xem sao."),
    ("TalkNNpc_USen/B3_Ko/Free/KO_FreeE_Snpc.msbt.json", "020",
     re.compile(r'lấy\s*một\s*cái\s*nhìn\.', re.IGNORECASE),
     "ghé qua xem thử xem sao."),
    ("TalkFtr_USen/FTR_Chest.msbt.json", "001",
     re.compile(r'lấy\s*một\s*cái\s*nhìn\s*nhỏ\s*bé,\s*nhỏ\s*bé,\s*nhỏ\s*bé', re.IGNORECASE),
     "nhìn trộm một xíu xiu thôi"),

    # in fact (trong thực tế)
    ("TalkSNpc_USen/owl/SP_owl_Comment_DiveFish.msbt.json", "DiveFish_07203",
     re.compile(r'trong\s*thực\s*tế\s*là', re.IGNORECASE),
     "thực chất là"),
    ("TalkSNpc_USen/owl/SP_owl_Spot_WherearenGarden.msbt.json", "111_02",
     re.compile(r'trong\s*thực\s*tế', re.IGNORECASE),
     "thực ra"),
    ("TalkNNpc_USen/G4_An/Spot/AN_Spot_Camp_Quest.msbt.json", "002",
     re.compile(r'trong\s*thực\s*tế,', re.IGNORECASE),
     "thực ra thì,"),
    ("TalkNNpc_USen/G4_An/Spot/AN_Spot_Camp_Quest.msbt.json", "003",
     re.compile(r'trong\s*thực\s*tế,', re.IGNORECASE),
     "thực ra thì,"),

    # kind of (loại của)
    ("TalkSNpc_USen/owl/SP_owl_Comment_Insect.msbt.json", "Insect_00614",
     re.compile(r'loại\s*của', re.IGNORECASE),
     "loài"),
    ("TalkSNpc_USen/owl/SP_owl_Comment_Insect.msbt.json", "Insect_03487",
     re.compile(r'loại\s*của', re.IGNORECASE),
     "loài"),
    ("TalkSNpc_USen/rco/SP_rco_03_PcHouseTent.msbt.json", "103",
     re.compile(r'loại\s*của', re.IGNORECASE),
     "loài"),
    ("TalkSNpc_USen/chy/SP_chy_event.msbt.json", "059",
     re.compile(r'loại\s*của', re.IGNORECASE),
     "kiểu như"),
    ("TalkSNpc_USen/otg/SP_otg_08_WherearenEvent_Tailor.msbt.json", "042",
     re.compile(r'loại\s*của', re.IGNORECASE),
     "mặt hàng"),
    ("Dialog_USen/DIALOG_Msg.msbt.json", "5003",
     re.compile(r'loại\s*của', re.IGNORECASE),
     "loại"),
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeC_RoomH.msbt.json", "010",
     re.compile(r'loại\s*của\s*mảnh\s*vụn', re.IGNORECASE),
     "đủ các vụn bánh"),

    # sort of (sắp xếp của)
    ("TalkNNpc_USen/G3_Ot/Free/OT_FreeC_FurnitureP_Same.msbt.json", "002",
     re.compile(r'sắp\s*xếp\s*của', re.IGNORECASE),
     "kiểu"),
    ("TalkNNpc_USen/B3_Ko/React/KO_React_Quest_VisitN.msbt.json", "001",
     re.compile(r'sắp\s*xếp\s*của\s*chúng\s*ta', re.IGNORECASE),
     "kèo hẹn của bác cháu mình"),

    # take care of (chăm sóc của)
    ("TalkSNpc_USen/rco/SP_rco_04_DonationReward.msbt.json", "006_01",
     re.compile(r'chăm\s*sóc\s*của\s*nó\.', re.IGNORECASE),
     "chăm sóc nó thật chu đáo."),
    ("TalkNNpc_USen/G4_An/Free/AN_FreeC_FurnitureP_Genre.msbt.json", "036",
     re.compile(r'chăm\s*sóc\s*của\s*cậu\.', re.IGNORECASE),
     "chăm sóc cậu thật tốt."),

    # a bit of (một chút của)
    ("TalkNNpc_USen/G3_Ot/Free/OT_FreeA_ClothesP.msbt.json", "261",
     re.compile(r'một\s*chút\s*của\s*một\s*cú\s*sốc', re.IGNORECASE),
     "một cú sốc nhẹ"),
    ("TalkNNpc_USen/G3_Ot/GEvent/OT_GEvent_Countdown.msbt.json", "008",
     re.compile(r'một\s*chút\s*của', re.IGNORECASE),
     "chút đỉnh"),
    ("TalkNNpc_USen/B2_Ha/HotelGuest/HA_HotelGuest.msbt.json", "571_03",
     re.compile(r'một\s*chút\s*của\s*chế\s*độ\s*ăn\s*uống', re.IGNORECASE),
     "chế độ ăn kiêng"),
    ("TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "105",
     re.compile(r'làm\s*một\s*chút\s*của\s*clammin', re.IGNORECASE),
     "đi đào nghêu đào sò"),
    ("TalkNNpc_USen/B3_Ko/GEvent/KO_GEvent_Fireworks.msbt.json", "007",
     re.compile(r'bỏ\s*lỡ\s*một\s*chút\s*của\s*chương\s*trình', re.IGNORECASE),
     "bỏ lỡ một chút pháo hoa"),
    ("TalkNNpc_USen/B3_Ko/Select/KO_Select_Present.msbt.json", "419",
     re.compile(r'cho\s*một\s*chút\s*của\s*tôi\s*cũ', re.IGNORECASE),
     "cho ông già này"),

    # relative calques
    ("TalkSNpc_USen/wrl/SP_wrl_Spot_WherearenGarden.msbt.json", "003_03",
     re.compile(r'những\s*thứ\s*mà\s*nó\s*chứa\s*đựng', re.IGNORECASE),
     "những món đồ chứa bên trong"),
    ("System_USen/OneRoom/OneRoom_ThemeTweet.msbt.json", "0066",
     re.compile(r'nơi\s*mà\s*tôi', re.IGNORECASE),
     "nơi tôi"),
]

success = 0
failed = 0
for filepath, label, pattern, replacement in RULES:
    if regex_replace_entry(filepath, label, pattern, replacement):
        success += 1
    else:
        failed += 1

print(f"\nSmall calques remediation: {success} succeeded, {failed} failed.")
