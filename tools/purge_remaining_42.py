#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/purge_remaining_42.py
Fixes the remaining 42 cases of 'người Anh' with high-precision tag preservation.
"""

import json
import os
import re

BASE_DIR = "/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/translated"

SUBSTRING_REPLACEMENTS = {
    # 1: BO_FreeA_First01 [021]
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeA_First01.msbt.json", "021"): [
        ("hôm nay vết thức ăn trên người Anh!", "hôm nay chẳng có vết thức ăn nào dính trên người tớ cả!")
    ],

    # 2: BO_FreeA_AlwaysB [001]
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeA_AlwaysB.msbt.json", "001"): [
        ("bởi vì người Anh cứ nói,", "bởi vì mọi người cứ nói,")
    ],

    # 3: BO_FreeB_Seasons [103_04]
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeB_Seasons.msbt.json", "103_04"): [
        ("là người Anh cậu đen tối của", "là người anh em họ tăm tối của")
    ],

    # 4: BO_FreeA_ClothesP [204]
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeA_ClothesP.msbt.json", "204"): [
        ("Không ngon như người Anh tưởng.", "Không ngon như tưởng tượng đâu.")
    ],

    # 5: BO_FreeC_FurnitureP_Genre [999_01]
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeC_FurnitureP_Genre.msbt.json", "999_01"): [
        ("Nhà người Anh thấy lạ quá.", "Nhà của người khác trông sang trọng ghê.")
    ],

    # 6: BO_FreeD_RumorN2 [003_01]
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeD_RumorN2.msbt.json", "003_01"): [
        ("Cậu biết người Anh nói gì không,", "Cậu biết người ta hay nói gì không,")
    ],

    # 7: BO_FreeA_First02 [021]
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeA_First02.msbt.json", "021"): [
        ("hôm nay vết thức ăn trên người Anh!", "hôm nay chẳng có vết thức ăn nào dính trên người tớ cả!")
    ],

    # 8: BO_GEvent_BirthdayN_G [012]
    ("TalkNNpc_USen/B1_Bo/GEvent/BO_GEvent_BirthdayN_G.msbt.json", "012"): [
        ("Cậu biết người Anh nói quà thế nào rồi đấy", "Cậu biết người ta hay nói quà cáp thế nào rồi đấy")
    ],

    # 9: BO_React_Receive_Fireworks [101]
    ("TalkNNpc_USen/B1_Bo/React/BO_React_Receive_Fireworks.msbt.json", "101"): [
        ("Này! Đó chỉ là người Anh muốn\nxem.", "Này! Đó chính là thứ tớ muốn\nchiêm ngưỡng.")
    ],

    # 10: BO_Spot_Cafe_Amiibo [501_05]
    ("TalkNNpc_USen/B1_Bo/Spot/BO_Spot_Cafe_Amiibo.msbt.json", "501_05"): [
        ("Mùi cà phê này đập vào người Anh luôn", "Mùi cà phê này xộc thẳng vào mũi tớ luôn")
    ],

    # 11: AN_FreeC_FurnitureN_Genre [999_01]
    ("TalkNNpc_USen/G4_An/Free/AN_FreeC_FurnitureN_Genre.msbt.json", "999_01"): [
        ("Như người Anh vẫn nói,", "Như người ta vẫn nói,")
    ],

    # 12: AN_FreeB_Furniture_Theme [022]
    ("TalkNNpc_USen/G4_An/Free/AN_FreeB_Furniture_Theme.msbt.json", "022"): [
        ("Rồi người Anh sẽ nói,", "Rồi chị sẽ nói,")
    ],

    # 13: AN_FreeA_AlwaysA [011_02]
    ("TalkNNpc_USen/G4_An/Free/AN_FreeA_AlwaysA.msbt.json", "011_02"): [
        ("Đó là cách người Anh tạo ra những món ăn mới!", "Đó là cách chị tạo ra những món ăn mới!")
    ],

    # 14: AN_GEvent_Countdown [001]
    ("TalkNNpc_USen/G4_An/GEvent/AN_GEvent_Countdown.msbt.json", "001"): [
        ("như người Anh nói.", "như người ta hay nói.")
    ],

    # 15: AN_GEvent_CatchInsectFes [002]
    ("TalkNNpc_USen/G4_An/GEvent/AN_GEvent_CatchInsectFes.msbt.json", "002"): [
        ("Cậu có biết người Anh bán thuốc đuổi côn trùng như thế nào không?", "Cậu biết người ta bán thuốc đuổi côn trùng thế nào rồi đấy?")
    ],

    # 16: AN_GEvent_ChristmasEve [300_01]
    ("TalkNNpc_USen/G4_An/GEvent/AN_GEvent_ChristmasEve.msbt.json", "300_01"): [
        ("Như người Anh nói—cái", "Như người ta hay nói—cái")
    ],

    # 17: AN_GEvent_ChristmasEve [302_01]
    ("TalkNNpc_USen/G4_An/GEvent/AN_GEvent_ChristmasEve.msbt.json", "302_01"): [
        ("Như người Anh nói—cái", "Như người ta hay nói—cái")
    ],

    # 18: AN_ApproachC_Sell [002]
    ("TalkNNpc_USen/G4_An/Approach/AN_ApproachC_Sell.msbt.json", "002"): [
        ("Đúng là người Anh đang tìm kiếm", "Đúng là người chị đang cần tìm")
    ],

    # 19: AN_React_Watching_Fossil [004]
    ("TalkNNpc_USen/G4_An/React/AN_React_Watching_Fossil.msbt.json", "004"): [
        ("Thảo nào người Anh gọi họ là", "Thảo nào người ta gọi chúng là")
    ],

    # 20: AN_React_First_Acquaintance [211_01]
    ("TalkNNpc_USen/G4_An/React/AN_React_First_Acquaintance.msbt.json", "211_01"): [
        ("người Anh bảo nơi này rất đẹp", "người ta bảo nơi này rất đẹp")
    ],

    # 21: OT_FreeA_Always [102_01]
    ("TalkNNpc_USen/G3_Ot/Free/OT_FreeA_Always.msbt.json", "102_01"): [
        ("thấm vào người Anh", "thấm vào người tôi")
    ],

    # 22: OT_Conv_OT [103_b]
    ("TalkNNpc_USen/G3_Ot/Conv/OT_Conv_OT.msbt.json", "103_b"): [
        ("Cậu giống như một người Anh vậy.", "Cậu giống như một người chị gái vậy.")
    ],

    # 23: ZK_React_Happy [201]
    ("TalkNNpc_USen/B4_Zk/React/ZK_React_Happy.msbt.json", "201"): [
        ("những người Anh cậu ngầu!", "những anh bạn ngầu lòi!")
    ],

    # 24: HA_FreeC_FurnitureN_Genre [031]
    ("TalkNNpc_USen/B2_Ha/Free/HA_FreeC_FurnitureN_Genre.msbt.json", "031"): [
        ("Tớ đã có một giấc mơ rằng người Anh đã đến\ncuộc sống và đang theo đuổi tớ.", "Tớ từng mơ thấy một món đồ sống dậy rồi đuổi theo tớ ráo riết.")
    ],

    # 25: HA_FreeB_Weather [026_02]
    ("TalkNNpc_USen/B2_Ha/Free/HA_FreeB_Weather.msbt.json", "026_02"): [
        ("cho mỗi người Anh gặp.", "cho mỗi người tớ gặp.")
    ],

    # 26: HA_GEvent_CatchFishFes [107]
    ("TalkNNpc_USen/B2_Ha/GEvent/HA_GEvent_CatchFishFes.msbt.json", "107"): [
        ("suy nghĩ về những gì trên người Anh", "suy nghĩ về những gì trên người tớ")
    ],

    # 27: HA_ApproachC_Want [404]
    ("TalkNNpc_USen/B2_Ha/Approach/HA_ApproachC_Want.msbt.json", "404"): [
        ("trên người Anh chỉ có", "trên người tớ chỉ có")
    ],

    # 28: HA_Quest_VisitP_Layout [002]
    ("TalkNNpc_USen/B2_Ha/Quest/HA_Quest_VisitP_Layout.msbt.json", "002"): [
        ("Cậu đang cố làm người Anh lạc đường nên", "Cậu đang cố làm tớ bị lạc đường sao")
    ],

    # 29: HA_HotelGuest [2101_01]
    ("TalkNNpc_USen/B2_Ha/HotelGuest/HA_HotelGuest.msbt.json", "2101_01"): [
        ("Cậu biết người Anh nói thế nào rồi đấy", "Cậu biết người ta hay nói câu gì rồi đấy")
    ],

    # 30: KO_GEvent_ChristmasEve [251_02]
    ("TalkNNpc_USen/B3_Ko/GEvent/KO_GEvent_ChristmasEve.msbt.json", "251_02"): [
        ("Đừng nói với ai ngoại trừ người Anh yêu\nMột phần của Ngày đồ chơi là", "Đừng nói cho ai biết nhé, nhưng điều bác thích nhất\nở Ngày Hội Đồ Chơi là")
    ],

    # 31: KO_React_Shopping_Tailor [011]
    ("TalkNNpc_USen/B3_Ko/React/KO_React_Shopping_Tailor.msbt.json", "011"): [
        ("trên người Anh", "trên người bác")
    ],

    # 32: GE_FreeF_Fireworks [008]
    ("TalkNNpc_USen/G2_Ge/Free/GE_FreeF_Fireworks.msbt.json", "008"): [
        ("họ TẤT CẢ là người Anh yêu thích!", "TẤT CẢ đều là món tớ yêu thích nhất!")
    ],

    # 33: GE_FreeE_Snpc [021]
    ("TalkNNpc_USen/G2_Ge/Free/GE_FreeE_Snpc.msbt.json", "021"): [
        ("đó là người Anh biết", "đó là người tớ quen")
    ],

    # 34: GE_FreeA_ClothesP [101_04]
    ("TalkNNpc_USen/G2_Ge/Free/GE_FreeA_ClothesP.msbt.json", "101_04"): [
        ("Tớ chăm sóc tốt cho người Anh yêu", "Tớ chăm sóc rất kỹ cho món đồ tớ yêu thích")
    ],

    # 35: GE_GEvent_Countdown [076]
    ("TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_Countdown.msbt.json", "076"): [
        ("Cậu biết người Anh nói nó tốt hơn thế nào mà", "Cậu biết người ta nói câu đó hay thế nào mà")
    ],

    # 36: GE_ApproachC_Want [118]
    ("TalkNNpc_USen/G2_Ge/Approach/GE_ApproachC_Want.msbt.json", "118"): [
        ("người Anh nói cảm giác hồi hộp là", "người ta hay nói cảm giác hồi hộp là")
    ],

    # 37: GE_Conv_OT [002]
    ("TalkNNpc_USen/G2_Ge/Conv/GE_Conv_OT.msbt.json", "002"): [
        ("như người Anh nói, hãy săn lùng một cách thông minh", "như người ta hay nói, hãy săn lùng thật thông minh")
    ],

    # 38: GE_Quest_Sick_End [009]
    ("TalkNNpc_USen/G2_Ge/Quest/GE_Quest_Sick_End.msbt.json", "009"): [
        ("khi người Anh nói,", "khi người ta nói,")
    ],

    # 39: GE_Quest_VisitP_Layout [014]
    ("TalkNNpc_USen/G2_Ge/Quest/GE_Quest_VisitP_Layout.msbt.json", "014"): [
        ("Đến thăm nhà người Anh vui lắm", "Đến thăm nhà người khác vui lắm")
    ],

    # 40: GE_Force_Flea [003]
    ("TalkNNpc_USen/G2_Ge/Force/GE_Force_Flea.msbt.json", "003"): [
        ("Có bọ chét trên người Anh à?", "Có bọ chét trên người tớ à?")
    ],

    # 41: GE_HotelGuest [551_03]
    ("TalkNNpc_USen/G2_Ge/HotelGuest/GE_HotelGuest.msbt.json", "551_03"): [
        ("Trên người Anh không có viên kẹo", "Trên người tớ không có viên kẹo")
    ],

    # 42: GE_HotelGuest [581_01]
    ("TalkNNpc_USen/G2_Ge/HotelGuest/GE_HotelGuest.msbt.json", "581_01"): [
        ("ở mọi người Anh thấy", "với tất cả những người tớ gặp")
    ],
}

def run():
    total_fixed = 0
    errors = []

    for (rel_path, label), replacements in SUBSTRING_REPLACEMENTS.items():
        full_path = os.path.join(BASE_DIR, rel_path)
        if not os.path.exists(full_path):
            errors.append(f"Not found: {rel_path}")
            continue

        with open(full_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        found = False
        for entry in data.get("entries", []):
            if entry["label"] == label:
                found = True
                dst = entry["dst"]
                src = entry.get("src", "")
                src_tags = re.findall(r'\{TAG:[^}]+\}', src)

                for old_sub, new_sub in replacements:
                    if old_sub in dst:
                        dst = dst.replace(old_sub, new_sub)
                    else:
                        errors.append(f"Substring not found in {rel_path} [{label}]: {repr(old_sub)}")

                # Check tags
                new_tags = re.findall(r'\{TAG:[^}]+\}', dst)
                if src_tags != new_tags:
                    errors.append(f"Tag mismatch after replacement in {rel_path} [{label}]:\n  SRC: {src_tags}\n  NEW: {new_tags}")
                    break

                entry["dst"] = dst
                total_fixed += 1
                break

        if not found:
            errors.append(f"Label {label} not found in {rel_path}")
        else:
            with open(full_path, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"Fixed {total_fixed} strings in pass 2.")
    if errors:
        print(f"ERRORS ({len(errors)}):")
        for err in errors:
            print("  ", err)
    else:
        print("All 42 strings successfully updated with ZERO errors and 100% tag identity!")

if __name__ == "__main__":
    run()
