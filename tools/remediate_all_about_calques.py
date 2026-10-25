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

# Targeted fixes for "all about" calques
FIXES = [
    # 1. Blanca VIP experience
    ("TalkSNpc_USen/mka/SP_mka_HotelGuest.msbt.json", "102_01",
     "là tất cả về.",
     "thực sự là như thế nào."),

    # 4. Mabel apron pattern
    ("TalkSNpc_USen/hgs/SP_hgs.msbt.json", "105",
     "Mình là tất cả về",
     "Gu của cậu là"),

    # 5. Tom Nook island initiative
    ("TalkSNpc_USen/rco/SP_rco_03_PcHouseTent.msbt.json", "021_01",
     "học hỏi tất cả về",
     "tìm hiểu tường tận về"),

    # 7. Isabelle enjoy the day
    ("TalkSNpc_USen/sza/v2_0_0/SP_sza_0_common_v2.msbt.json", "102",
     "nhưng hôm nay sẽ là tất cả về tận hưởng ngày hôm nay!",
     "nhưng hôm nay tụi mình cứ thoải mái tận hưởng trọn vẹn ngày vui này nhé!"),

    # 8. Pavé bring it all to Pavé
    ("TalkSNpc_USen/pck/SP_pck.msbt.json", "006",
     "Mang tất cả về {TAG:0e000000030002000300}Pavé{TAG:0e00000003000200ffff}!",
     "Mang hết dâng lên cho {TAG:0e000000030002000300}Pavé{TAG:0e00000003000200ffff} nào!"),

    # 10. Gracie vacation home
    ("TalkSNpc_USen/grf/SP_grf_Spot_WherearenOrder.msbt.json", "003_01",
     "nhà là tất cả về.",
     "này có gì đặc biệt."),

    # 11. Resetti service
    ("TalkSNpc_USen/mol/SP_mol_FieldTidying.msbt.json", "001_01",
     "dịch vụ là tất cả về.",
     "hoạt động thế nào."),

    # 13. Lazy hear all about
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeD_RumorP_Favorite.msbt.json", "032_01",
     "tất cả về",
     "tường tận về"),
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeD_RumorP_Favorite.msbt.json", "032_105",
     "tất cả về chuyện này",
     "tường tận mọi chuyện"),

    # 16. Lazy Halloween spirit
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeF_Halloween.msbt.json", "101",
     "và đó là điều Halloween là tất cả về!",
     "và đó mới đúng là tinh thần của ngày lễ Halloween chứ!"),
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeF_Halloween.msbt.json", "102",
     "đó không phải là tất cả về những nỗi sợ hãi—có cả kẹo nữa!",
     "đâu chỉ toàn những trò dọa ma dọa quỷ—còn có cả kẹo ngon nữa chứ!"),

    # 18. Lazy life perspective
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeD_RumorP_Action.msbt.json", "126_02",
     "Cuộc sống là tất cả về phối cảnh,",
     "Cuộc sống quan trọng nhất là góc nhìn thôi mà,"),

    # 19. Lazy birthday parties
    ("TalkNNpc_USen/B1_Bo/GEvent/BO_GEvent_BirthdayN_H.msbt.json", "005",
     "Họ là tất cả về bánh và quà!",
     "Cứ có bánh kem với quà là tuyệt nhất rồi!"),

    # 20. Lazy tell me all about it
    ("TalkNNpc_USen/B1_Bo/React/BO_React_Missing7.msbt.json", "001_01",
     "Nói cho tớ biết TẤT CẢ về nó!",
     "Kể cho tớ nghe tường tận mọi chuyện đi!"),

    # Sisterly
    ("TalkNNpc_USen/G4_An/Free/AN_FreeD_RumorP_Favorite.msbt.json", "031_04",
     "Chị là tất cả về",
     "Chị mê nhất món"),
    ("TalkNNpc_USen/G4_An/Approach/AN_ApproachE_WelcomeMigrants.msbt.json", "004",
     "Chị là tất cả về sự rung cảm chị em mình đang có bây giờ.",
     "Chị cực kỳ kết cái không khí chị em mình đang có bây giờ."),

    # Smug
    ("TalkNNpc_USen/B4_Zk/React/ZK_React_First_Stranger.msbt.json", "204",
     "Tôi là tất cả về {TAG:0e0087000800020000cd}và nấu món ngon nhất thế giới  {TAG:0e0087000300020000cd}và",
     "Sở trường của tôi là {TAG:0e0087000800020000cd}và nấu món {TAG:0e0087000300020000cd}ngon nhất thế giới và"),

    # Jock
    ("TalkNNpc_USen/B2_Ha/React/HA_React_First_Stranger.msbt.json", "302_02",
     "Tớ là tất cả về một số {TAG:0e0087000600020000cd}, vì vậy tớ cá là chúng tớ sẽ là những đồng đội tuyệt vời!",
     "Tớ cực kỳ đam mê môn {TAG:0e0087000600020000cd}, nên chắc chắn tụi mình sẽ là đồng đội ăn ý lắm đấy!"),

    # Peppy
    ("TalkNNpc_USen/G2_Ge/Free/GE_FreeC_FurnitureN_Genre.msbt.json", "017",
     "Tớ TẤT CẢ về ánh sáng theo tâm trạng.",
     "Tớ mê nhất trần đời mấy kiểu ánh sáng chill chill này đấy."),
    ("TalkNNpc_USen/G2_Ge/Free/GE_FreeA_ClothesP.msbt.json", "011",
     "một biểu tượng thời trang là tất cả về!",
     "phong thái đỉnh cao của một biểu tượng thời trang!"),
    ("TalkNNpc_USen/G2_Ge/Approach/GE_ApproachE_MainSeq.msbt.json", "101_01",
     "Tớ nghe thấy TẤT CẢ về những gì cậu đang làm",
     "Tớ đã nghe tường tận mọi chuyện cậu làm"),
    ("TalkNNpc_USen/G2_Ge/Approach/GE_ApproachE_MainSeq.msbt.json", "101_02",
     "Tớ nghe thấy TẤT CẢ về những gì cậu đang làm",
     "Tớ đã nghe tường tận mọi chuyện cậu làm"),
    ("TalkNNpc_USen/G2_Ge/React/GE_React_NewYear_Chinese.msbt.json", "004",
     "Vậy là tớ TẤT CẢ về phần tiếp theo của",
     "Nên tớ cực kỳ hóng phần tiếp theo của"),
    ("TalkNNpc_USen/G2_Ge/React/GE_React_First_Stranger.msbt.json", "002_01",
     "Cậu đã nghe TẤT CẢ về cậu rồi,",
     "Tớ đã nghe danh cậu từ lâu lắm rồi đấy nhé,"),
    ("TalkNNpc_USen/G2_Ge/React/GE_React_First_Stranger.msbt.json", "202_01",
     "Cậu đã nghe TẤT CẢ về cậu rồi,",
     "Tớ đã nghe danh cậu từ lâu lắm rồi đấy nhé,"),
    ("TalkNNpc_USen/G2_Ge/Spot/GE_Spot_Camp.msbt.json", "502_02",
     "Tớ sẽ nói với tớ bạn bè tất cả về {TAG:0e006e0008000000}",
     "Tớ sẽ kể cho bạn bè nghe tường tận về {TAG:0e006e0008000000}"),

    # Snowman
    ("TalkObj_USen/OBJ_Snowman.msbt.json", "065",
     "Tôi đã nghe tất cả về mùa hè,",
     "Ta đã nghe kể tường tận về mùa hè,"),
]

success = 0
failed = 0
for filepath, label, old_text, new_text in FIXES:
    if safe_replace(filepath, label, old_text, new_text):
        success += 1
    else:
        failed += 1

print(f"\nAll about remediations: {success} succeeded, {failed} failed.")
