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
    # 1. Celeste stars view
    ("TalkSNpc_USen/ForCafe/Normal_Sitting/SP_CafeSitting_ows.msbt.json", "011_11",
     "Chúng tôi nên có một cái nhìn đáng yêu về\nđêm nay đầy sao với bầu trời trong xanh như vậy.",
     "Trời quang đãng thế này, đêm nay ngắm sao thì tuyệt đẹp phải biết."),

    # 2. Snooty take another look
    ("TalkNNpc_USen/G3_Ot/Quest/OT_Quest_LostProperty_Begin.msbt.json", "024",
     "Tôi nghĩ tốt hơn là tôi nên lấy\nmột cái nhìn khác qua nhà tôi",
     "Tôi nghĩ mình nên tìm lại một lượt quanh nhà xem sao"),

    # 3. Cranky take a look-see
    ("TalkNNpc_USen/B3_Ko/Free/KO_FreeE_Snpc.msbt.json", "020",
     "Chắc bác sẽ ghé qua và lấy một cái\nnhìn xem. {TAG:0e000a00000002002800}{TAG:0e0028003900040000cd0000}Lý do gì cũng được\nđể duỗi chân bác.",
     "Chắc bác phải tạt qua xem thử thế nào. {TAG:0e000a00000002002800}{TAG:0e0028003900040000cd0000}Tiện thể đi dạo\ngiãn gân cốt luôn."),

    # 4. Chest take a peek
    ("TalkFtr_USen/FTR_Chest.msbt.json", "001",
     "Tôi sẽ chỉ lấy\nmột cái nhìn nhỏ xíu, nhỏ xíu",
     "Mình chỉ hé mắt nhìn trộm một tí tẹo thôi"),

    # 5. Blathers vampire squid
    ("TalkSNpc_USen/owl/SP_owl_Comment_DiveFish.msbt.json", "DiveFish_07203",
     "Con mực ma cà rồng thì có, trong\nthực tế, sống sâu trong đại dương",
     "Mực ma cà rồng thực chất sinh sống ở những vùng biển sâu thẳm"),

    # 6. Sisterly in fact camp quest
    ("TalkNNpc_USen/G4_An/Spot/AN_Spot_Camp_Quest.msbt.json", "002",
     "trong\nthực tế, điều đó gần như chính xác là những gì",
     "thực ra thì món đó đúng chóc thứ"),
    ("TalkNNpc_USen/G4_An/Spot/AN_Spot_Camp_Quest.msbt.json", "003",
     "trong\nthực tế, điều đó gần như chính xác là những gì",
     "thực ra thì món đó đúng chóc thứ"),

    # 7. Lazy rug crumbs
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeC_RoomH.msbt.json", "010",
     "loại của",
     "thể loại"),

    # 8. Tom Nook take care of donation
    ("TalkSNpc_USen/rco/SP_rco_04_DonationReward.msbt.json", "006_01",
     "Tôi hứa rằng tôi sẽ chăm sóc  của\nnó thật tốt.",
     "Tôi xin hứa sẽ chăm sóc cho nó thật chu đáo."),

    # 9. Sisterly take care of flowers
    ("TalkNNpc_USen/G4_An/Free/AN_FreeC_FurnitureP_Genre.msbt.json", "036",
     "Cách chăm sóc\n{TAG:0e007d00000002000000} của cậu!",
     "Cách cậu chăm sóc cho\n{TAG:0e007d00000002000000} chu đáo ghê!"),

    # 10. Snooty dressed as chick
    ("TalkNNpc_USen/G3_Ot/Free/OT_FreeA_ClothesP.msbt.json", "261",
     "bạn lại ăn mặc như một cô gái\nhôm nay phải không? {TAG:0e000a00000002002800}{TAG:0e0028000400040000cd0000} Tuyệt đối làm sao\ncậu yêu, {TAG:0e006e0003000000}! {TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Tôi dám bạn nhắc nhở tôi một chút\ncủa bản thân tôi khi còn là một đứa trẻ.",
     "hôm nay cưng hóa trang thành một chú gà con xinh xắn đấy à? {TAG:0e000a00000002002800}{TAG:0e0028000400040000cd0000}Trông cưng đáng yêu hết sức, {TAG:0e006e0003000000}! {TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Nhìn cưng làm tôi nhớ lại chính mình hồi còn là một chú chim non mới tập bay quá."),

    # 11. Jock compression socks
    ("TalkNNpc_USen/B2_Ha/HotelGuest/HA_HotelGuest.msbt.json", "571_03",
     "Bởi vì tớ có nhiều hơn một chút\ncủa những người nằm xung quanh",
     "Vì tớ có cả đống tất thể thao vứt lăn lóc khắp nơi"),

    # 12. Cranky clammin'
    ("TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "105",
     "Bác nghe nói cháu đã làm được một chút\ncủa tiếng kêu, {TAG:0e006e0003000000}",
     "Bác nghe nói dạo này cháu hay đi đào nghêu đào sò đấy hả, {TAG:0e006e0003000000}"),

    # 13. Cranky present
    ("TalkNNpc_USen/B3_Ko/Select/KO_Select_Present.msbt.json", "419",
     "cháu chắc chắn muốn cho bác một chút\n{TAG:0e007d00000002000000} của cháu?",
     "cháu chắc là muốn tặng ông già này món\n{TAG:0e007d00000002000000} của cháu chứ?"),

    # 14. Wardell crowded house
    ("TalkSNpc_USen/wrl/SP_wrl_Spot_WherearenGarden.msbt.json", "003_03",
     "nhà này đông quá\nvới những thứ mà nó bắt đầu cảm thấy\nhơi chật chội.",
     "ngôi nhà này bày biện nhiều đồ quá nên bắt đầu thấy\nhơi chật chội rồi."),

    # 15. Theme tweet
    ("System_USen/OneRoom/OneRoom_ThemeTweet.msbt.json", "0066",
     "Tôi cần một nơi {TAG:0e000000030002000100}mà tôi có thể\n{TAG:0e00000003000200ffff}",
     "Tôi cần một nơi {TAG:0e000000030002000100}để có thể\n{TAG:0e00000003000200ffff}"),
]

success = 0
failed = 0
for filepath, label, old_text, new_text in FIXES:
    if safe_replace(filepath, label, old_text, new_text):
        success += 1
    else:
        failed += 1

print(f"\nExact calques remediation: {success} succeeded, {failed} failed.")
