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
                print(f"  Orig: {repr(orig)}")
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

# Patterns to run
RULES = [
    # Heads up
    ("TalkNNpc_USen/G3_Ot/Quest/OT_Quest_LostProperty_Begin.msbt.json", "015",
     re.compile(r'tôi nên ngẩng đầu lên\. Những thứ này có cách xoay chuyển\s*cuối cùng cũng lên', re.IGNORECASE),
     "tôi nên để mắt tìm kiếm. Rồi đồ thất lạc cũng sẽ sớm lộ diện thôi"),
     
    # Have a blast
    ("TalkNNpc_USen/G4_An/GEvent/AN_GEvent_Carnival.msbt.json", "016",
     re.compile(r'có\s*một vụ nổ', re.IGNORECASE),
     "quẩy hết nấc"),
    ("TalkNNpc_USen/G4_An/OneRoom/AN_Spot_WherearenGarden.msbt.json", "114",
     re.compile(r'chị em mình sẽ có\s*một vụ nổ lớn, và thế là xong\.', re.IGNORECASE),
     "chị em mình sẽ cãi nhau to một trận nảy lửa, rồi đường ai nấy đi."),
    ("TalkNNpc_USen/B2_Ha/HotelGuest/HA_HotelGuest.msbt.json", "3202_01",
     re.compile(r'Tớ đang có\s*một vụ nổ trên', re.IGNORECASE),
     "Tớ đang chơi vui hết nấc trên"),
    ("TalkNNpc_USen/G2_Ge/Greet/GE_Greet_Field1.msbt.json", "003",
     re.compile(r'Có một vụ nổ hoàn toàn', re.IGNORECASE),
     "Đang quẩy bung nóc luôn hả"),

    # Ring in the new year
    ("TalkSNpc_USen/PublicAnnouncement/SP_PublicAnnouncement_01_Sza.msbt.json", "007_01",
     re.compile(r'rung chuông chào năm mới với mọi người trên hòn đảo này!', re.IGNORECASE),
     "cùng mọi người trên đảo hân hoan đón chào năm mới!"),
    ("TalkSNpc_USen/sza/GEvent/SP_sza_GEvent_Countdown.msbt.json", "004",
     re.compile(r'rung chuông chào đón năm mới!', re.IGNORECASE),
     "hân hoan đón chào năm mới!"),
    ("TalkSNpc_USen/sza/GEvent/SP_sza_GEvent_Countdown.msbt.json", "038",
     re.compile(r'sẵn sàng rung chuông chào năm mới', re.IGNORECASE),
     "sẵn sàng đón chào năm mới"),
    ("TalkNNpc_USen/G4_An/GEvent/AN_GEvent_Countdown.msbt.json", "038",
     re.compile(r'sẵn sàng rung chuông chào năm mới', re.IGNORECASE),
     "sẵn sàng đón chào năm mới"),
    ("TalkNNpc_USen/G1_Fu/GEvent/FU_GEvent_Countdown.msbt.json", "008",
     re.compile(r'sẵn sàng rung chuông chào năm mới', re.IGNORECASE),
     "sẵn sàng đón chào năm mới"),
    ("TalkNNpc_USen/G3_Ot/Free/OT_FreeE_Event.msbt.json", "020",
     re.compile(r'rung chuông chào một năm mới!', re.IGNORECASE),
     "hân hoan đón chào năm mới!"),
    ("TalkNNpc_USen/G3_Ot/GEvent/OT_GEvent_Countdown.msbt.json", "027",
     re.compile(r'rung chuông chào năm mới,', re.IGNORECASE),
     "hân hoan đón chào năm mới,"),
    ("TalkNNpc_USen/G3_Ot/GEvent/OT_GEvent_Countdown.msbt.json", "055",
     re.compile(r'Bạn có định rung chuông vào năm mới không đây hả cậu yêu\?', re.IGNORECASE),
     "Cưng có định đón năm mới ở đây không, cưng ơi?"),
    ("TalkNNpc_USen/B2_Ha/GEvent/HA_GEvent_Countdown.msbt.json", "039",
     re.compile(r'Rung chuông năm mới xa nhà hoàn toàn cảm thấy đó là cách tốt nhất để đi\.', re.IGNORECASE),
     "Đón năm mới tại nhà đúng là cảm giác tuyệt nhất trần đời."),
    ("TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_Countdown.msbt.json", "021",
     re.compile(r'Rung chuông năm mới thật phong cách tớ RẤT phấn khích,', re.IGNORECASE),
     "Đón năm mới thật phong cách làm tớ hào hứng kinh khủng,"),
    ("TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_Countdown.msbt.json", "038",
     re.compile(r'rung chuông mới\s*năm trong hòa bình và yên tĩnh trong nhà!', re.IGNORECASE),
     "đón năm mới thật yên bình, thư thả trong nhà!"),

    # You bet
    ("TalkNNpc_USen/G4_An/GEvent/AN_GEvent_BirthdayP_G.msbt.json", "021",
     re.compile(r'cậu cá là chị', re.IGNORECASE),
     "chắc chắn chị"),
    ("TalkNNpc_USen/G4_An/React/AN_React_Watching_Fish.msbt.json", "011",
     re.compile(r'bạn cá', re.IGNORECASE),
     "chắc chắn rồi"),
    ("TalkNNpc_USen/G1_Fu/GEvent/FU_GEvent_BirthdayN_G.msbt.json", "015",
     re.compile(r'bạn cá là mình', re.IGNORECASE),
     "chắc chắn là mình"),
    ("TalkNNpc_USen/G3_Ot/Free/OT_FreeD_RumorOP_Favorite.msbt.json", "150",
     re.compile(r'cậu cá là tôi', re.IGNORECASE),
     "chắc chắn là tôi"),
    ("TalkNNpc_USen/G3_Ot/Free/OT_FreeB_Furniture_Genre.msbt.json", "021",
     re.compile(r'bạn cá', re.IGNORECASE),
     "chắc chắn rồi"),
    ("TalkNNpc_USen/B4_Zk/Free/ZK_FreeC_FurnitureN_Genre.msbt.json", "021",
     re.compile(r'Đó là cậu cậu cá của tôi', re.IGNORECASE),
     "Đó là cậu bạn cá của tôi"),
    ("System_USen/NookMilage/NookMilage_List.msbt.json", "035_1",
     re.compile(r'cho phép bạn\s*cá nhân hóa', re.IGNORECASE),
     "cho phép bạn tùy biến"),

    # Blown away
    ("TalkNNpc_USen/G4_An/OneRoom/AN_Facility_Restaurant.msbt.json", "102_02",
     re.compile(r'thổi bay', re.IGNORECASE),
     "ngạc nhiên"),

    # Jelly
    ("TalkNNpc_USen/G2_Ge/Spot/GE_Spot_Camp.msbt.json", "101_03",
     re.compile(r'Tớ thật là thạch của mọi người sống\s*ở đây toàn thời gian!', re.IGNORECASE),
     "Tớ ghen tị phát hờn với những ai được sống ở đây suốt ngày luôn á!"),

    # Moving right now
    ("TalkNNpc_USen/G2_Ge/Spot/GE_Spot_Camp_Amiibo.msbt.json", "001_01",
     re.compile(r'Tớ đang di chuyển sang phải\s*bây giờ nên không chat được', re.IGNORECASE),
     "Tớ đang bận dọn nhà lúc này nên chưa buôn chuyện được"),

    # Pascal apple of eye
    ("TalkSNpc_USen/seo/SP_seo_word.msbt.json", "040",
     re.compile(r'Một số người là quả táo của bạn\s*mắt\.\s*\{TAG:0e000a0001000000\}Người khác chỉ là miếng bánh trong lòng bạn\s*mặt\.\s*\{TAG:0e000a0002000000\}[\u200b\s]*Táo, maaan\.\s*Hãy gắn bó với họ\.', re.IGNORECASE),
     "Có người là bảo bối quý giá trong mắt chú mày. {TAG:0e000a0001000000}Có kẻ lại chỉ như cái bánh ụp thẳng vào mặt chú mày. {TAG:0e000a0002000000}Táo ấy mà, anh em ơi. Hãy trân trọng người quý như quả táo nhé."),

    # Tortimer em -> ông / nhóc con
    ("TalkSNpc_USen/ttl/SP_ttl_02_Commune.msbt.json", "103",
     re.compile(r'em\s*ghé qua bất cứ khi nào cháu thích, nảy mầm!', re.IGNORECASE),
     "cháu cứ ghé qua bất cứ khi nào thích nhé, nhóc con!"),

    # Snowman hard time
    ("TalkObj_USen/OBJ_Snowman.msbt.json", "089",
     re.compile(r'Cơ thể nhỏ bé này đã phải trải qua một thời gian khó khăn\s*đỡ cái đầu to của tôi\.\s*Trên\s*Ngoài ra, tôi rất thông minh\.', re.IGNORECASE),
     "Cái thân hình bé tí xíu này đỡ cái đầu to đùng kể cũng chật vật thật đấy. Nhưng bù lại thì ta thông minh tuyệt đỉnh."),

    # In no time
    ("TalkNNpc_USen/B1_Bo/GEvent/BO_GEvent_ChristmasEve.msbt.json", "113",
     re.compile(r'trong\s*không có thời gian!', re.IGNORECASE),
     "chỉ trong nháy mắt!"),

    # Your call
    ("TalkNNpc_USen/B2_Ha/Approach/HA_ApproachE_WelcomeMigrants.msbt.json", "006_02",
     re.compile(r'của cậu, vậy\s*cuộc gọi của cậu\.', re.IGNORECASE),
     "của cậu, vậy tùy cậu quyết định đấy."),
    ("TalkNNpc_USen/B2_Ha/Approach/HA_ApproachE_WelcomeMigrants.msbt.json", "014",
     re.compile(r'của cậu, vậy\s*cuộc gọi của cậu\.', re.IGNORECASE),
     "của cậu, vậy tùy cậu quyết định đấy."),
]

success = 0
failed = 0
for filepath, label, pattern, replacement in RULES:
    if regex_replace_entry(filepath, label, pattern, replacement):
        success += 1
    else:
        failed += 1

print(f"\nRobust remediations: {success} succeeded, {failed} failed.")
