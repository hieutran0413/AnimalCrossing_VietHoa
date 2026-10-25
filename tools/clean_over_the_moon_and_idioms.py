#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/clean_over_the_moon_and_idioms.py
Cleans literal translations of 'over the moon', 'elephant in the room', 'ice breaker', and 'Turkey Day'.
"""

import json
import os
import re

BASE_DIR = "/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/translated"

SUBSTRINGS = {
    # 1: SP_boc_HotelGuest [201_01]
    ("TalkSNpc_USen/boc/SP_boc_HotelGuest.msbt.json", "201_01"): [
        ("Tớ như đang ở trên mặt trăng\nquán trọ ổn thế này thôi, chỉ có",
         "Được ở trong một quán trọ tuyệt vời\nthế này làm tớ vui sướng khôn xiết, chỉ có"),
    ],

    # 2: SP_szo_Spot_WherearenOrder [002]
    ("TalkSNpc_USen/szo/SP_szo_Spot_WherearenOrder.msbt.json", "002"): [
        ("Tôi ở trên mặt trăng rồi!", "Tôi vui mừng khôn xiết!"),
    ],

    # 3: SP_ows_Spot_WherearenGarden [104_01]
    ("TalkSNpc_USen/ows/SP_ows_Spot_WherearenGarden.msbt.json", "104_01"): [
        ("Tớ chỉ đơn giản là bay lên trên mặt trăng để ngắm nhìn\nnhững loại thay đổi cậu thực hiện!",
         "Tớ cực kỳ háo hức muốn ngắm nhìn\nnhững đổi thay do chính tay cậu tạo nên!"),
    ],

    # 4: SP_seo_word [043]
    ("TalkSNpc_USen/seo/SP_seo_word.msbt.json", "043"): [
        ("Bạn phải tự hỏi tại sao mọi người luôn\nphớt lờ con voi trong phòng.",
         "Cậu có bao giờ thắc mắc tại sao người ta luôn\nlảng tránh vấn đề sờ sờ ngay trước mắt không."),
    ],

    # 5: OT_FreeD_RumorOP_Action [139]
    ("TalkNNpc_USen/G3_Ot/Free/OT_FreeD_RumorOP_Action.msbt.json", "139"): [
        ("Tôi chắc chắn là họ đang ở trên mặt trăng!", "Tôi tin chắc là họ đã vui sướng đến nhường nào!"),
    ],

    # 6: OT_ApproachC_Sell [004]
    ("TalkNNpc_USen/G3_Ot/Approach/OT_ApproachC_Sell.msbt.json", "004"): [
        ("Tôi ở trên mặt trăng!", "Tôi vui mừng khôn xiết!"),
    ],

    # 7: OT_ApproachC_Want [113]
    ("TalkNNpc_USen/G3_Ot/Approach/OT_ApproachC_Want.msbt.json", "113"): [
        ("Tôi như đang ở trên mặt trăng!", "Tôi vui sướng khôn xiết!"),
    ],

    # 8: OT_ApproachG_Easter [010]
    ("TalkNNpc_USen/G3_Ot/Approach/OT_ApproachG_Easter.msbt.json", "010"): [
        ("Hiện tại tôi đang ở trên mặt trăng!", "Lúc này tôi thực sự hạnh phúc vô cùng!"),
    ],

    # 9: OT_Quest_CatchFishInsect_End [033]
    ("TalkNNpc_USen/G3_Ot/Quest/OT_Quest_CatchFishInsect_End.msbt.json", "033"): [
        ("Cậu đang ở trên mặt trăng đây cậu yêu!", "Tôi vui sướng khôn xiết, cưng à!"),
    ],

    # 10: OT_React_Receive_Easter [021]
    ("TalkNNpc_USen/G3_Ot/React/OT_React_Receive_Easter.msbt.json", "021"): [
        ("Hiện tại tôi đang ở trên mặt trăng!", "Lúc này tôi thực sự hạnh phúc vô cùng!"),
    ],

    # 11: OT_React_MoveOut [204]
    ("TalkNNpc_USen/G3_Ot/React/OT_React_MoveOut.msbt.json", "204"): [
        ("Tôi chắc chắn là bạn đang ở trên mặt trăng!", "Tôi chắc là cậu đang vui mừng khôn xiết!"),
    ],

    # 12: ZK_FreeD_RumorOP_Favorite [180_05]
    ("TalkNNpc_USen/B4_Zk/Free/ZK_FreeD_RumorOP_Favorite.msbt.json", "180_05"): [
        ("Công cụ phá băng của tôi luôn là", "Tuyệt chiêu bắt chuyện của tôi luôn là"),
    ],

    # 13: GE_HotelGuest [2201_03]
    ("TalkNNpc_USen/G2_Ge/HotelGuest/GE_HotelGuest.msbt.json", "2201_03"): [
        ("Tớ đang ở trên mặt trăng!", "Tớ vui sướng muốn phát điên lên được!"),
    ],

    # 14: LifeSupport_sza [102]
    ("System_USen/LifeSupport/LifeSupport_sza.msbt.json", "102"): [
        ("Ngày Gà Tây được tổ chức", "Ngày Lễ Tạ Ơn được tổ chức"),
    ],
}

def clean():
    total = 0
    errors = []
    for (rel_path, label), reps in SUBSTRINGS.items():
        fp = os.path.join(BASE_DIR, rel_path)
        d = json.load(open(fp, "r", encoding="utf-8"))
        found = False
        for e in d["entries"]:
            if e["label"] == label:
                found = True
                dst = e["dst"]
                for old_s, new_s in reps:
                    if old_s in dst:
                        dst = dst.replace(old_s, new_s)
                    else:
                        errors.append(f"Not found in {rel_path} [{label}]: {repr(old_s)}")
                e["dst"] = dst
                total += 1
                break
        if not found:
            errors.append(f"Label {label} not found in {rel_path}")
        else:
            with open(fp, "w", encoding="utf-8") as f:
                json.dump(d, f, ensure_ascii=False, indent=2)

    print(f"Updated {total} entries.")
    if errors:
        print("ERRORS:")
        for err in errors:
            print("  ", err)
    else:
        print("All idioms cleanly updated without errors!")

if __name__ == "__main__":
    clean()
