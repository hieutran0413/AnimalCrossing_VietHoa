#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/clean_last_idioms_inversions.py
Fixes remaining MT idioms and pronoun inversions across Cranky elder, Rescue app, and dive fish.
"""

import json
import re

BASE_DIR = "/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/translated"

ITEMS = {
    # 1: KO_React_Anger [105]
    ("TalkNNpc_USen/B3_Ko/React/KO_React_Anger.msbt.json", "105"): (
        "{TAG:0e00640000000000}{TAG:0e0028001200040000cd0000}Trời đất quỷ thần ơi! {TAG:0e000a0002000000}Thật không thể hiểu\n"
        "nổi lũ nhóc các cháu. {TAG:0e000a0002000000}Bác không thèm nói nữa!{TAG:0e0028000100040000cd0000}{TAG:0f0064000000} "
    ),

    # 2: SYS_PhoneApp2 [012]
    ("TalkSys_USen/SYS_PhoneApp2.msbt.json", "012"): (
        "{TAG:0e00640005000000}Bực mình thật đấy! {TAG:0e000a00000002001e00}Tôi chẳng thể hiểu nổi\n"
        "đầu đuôi cái tín hiệu này ra làm sao. {TAG:0e000a0002000000}Trông\n"
        "giống như chữ viết tay của em trai tôi {TAG:0e006e0000000000}{TAG:0f0064000500}"
    ),

    # 3: SYS_PhoneApp2 [063_03]
    ("TalkSys_USen/SYS_PhoneApp2.msbt.json", "063_03"): (
        "{TAG:0e00640005000000}Anh họ của tôi {TAG:0e000a0001000000}luôn nói\n"
        "{TAG:0e000a0002000000}\"cần hai người để rối rắm\" {TAG:0e000a0001000000}thay vì\n"
        "\"hai người để khiêu vũ tango.\" {TAG:0e00000004000000}Tôi đã cố gắng sửa cho nó, {TAG:0e000a0001000000}nhưng không\n"
        "ăn thua gì. {TAG:0e000a00000002002800}Nó chẳng biết tí gì về\n"
        "khiêu vũ HOẶC toán học cả.\n"
        "Nó cũng hay nói {TAG:0e000a0001000000}\"đập trúng đầu con ốc sên\" thay vì \"đóng đinh trúng phóc\",\n"
        "nhưng tôi nghĩ là nó cố ý đấy. {TAG:0e000a0002000000}{TAG:0e000a00000002002800}Thằng bé thích chơi trò Đập ốc sên mà.{TAG:0f0064000500}"
    ),

    # 4: BO_HotelGuest [005_03]
    ("TalkNNpc_USen/B1_Bo/HotelGuest/BO_HotelGuest.msbt.json", "005_03"): (
        "{TAG:0e0028000d00040000cd0000}Hmmm{TAG:0e006e0000000000}{TAG:0e000a0002000000} Cậu có vẻ ngoài giống\n"
        "một người mới đến đây.{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Ngoại hình của tớ cũng y hệt thế luôn!{TAG:0e000a0002000000} Tớ cũng\n"
        "đến thăm đảo nè.{TAG:0e000a0001000000}{TAG:0e0028000600040000cd0000} Khám phá xung quanh và\n"
        "ở tại khách sạn.{TAG:0e00000004000000}{TAG:0e0028003700040000cd0000}Cuộc khám phá của tớ đang tiến triển rất thong thả\n"
        "và nhẹ nhàng.{TAG:0e000a0002000000} Có người sẽ bảo là đi với \"tốc độ rùa bò\",{TAG:0e000a0001000000}\n"
        "{TAG:0e0028001200040000cd0000}nhưng tớ nghĩ là nên đối xử nhẹ nhàng với loài rùa chứ!"
    ),

    # 5: GE_Quest_Delivery_After [105]
    ("TalkNNpc_USen/G2_Ge/Quest/GE_Quest_Delivery_After.msbt.json", "105"): (
        "{TAG:0e0028001400040000cd0000}Thật sao?!{TAG:0e000a00000002003c00} Tớ đã rất háo hức\n"
        "muốn nghe về chuyện đó đấy!{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}À mà thôi. Miễn là nó đã quay trở về\n"
        "đúng nơi thuộc về, thì mọi thứ\n"
        "đều tuyệt vời ông mặt trời!"
    ),

    # 6: KO_FreeB_ItemP [103]
    ("TalkNNpc_USen/B3_Ko/Free/KO_FreeB_ItemP.msbt.json", "103"): (
        "{TAG:0e0028001b00040000cd0000}Nhìn cháu kìa,{TAG:0e000a0002000000} bắt đủ mọi loại\n"
        "côn trùng luôn,{TAG:0e000a0002000000} {TAG:0e006e0003000000}!{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Dạo này dường như lúc nào bác cũng thấy cháu\n"
        "chạy loanh quanh với chiếc vợt trong tay{TAG:0e000a0002000000} suốt cả ngày.\n"
        "{TAG:0e0028000700040000cd0000}Chắc bác cũng phải cố gắng bắt kịp cháu thôi,{TAG:0e000a0002000000} {TAG:0e006e0005000000}!{TAG:0e0028000600040000cd0000}"
    ),

    # 7: KO_FreeD_RumorP_Action [155]
    ("TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "155"): (
        "{TAG:0e0028000000040000cd0000}Hôm qua bác thấy cháu đang cặm cụi nhổ rau củ\n"
        "lên khỏi mặt đất đấy.{TAG:0e000a0002000000} {TAG:0e0028000200040000cd0000}Trông có vẻ\n"
        "bội thu ra phết đấy chứ!{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}Bác thậm chí còn định chạy qua\n"
        "giúp cháu một tay, nhưng cái lưng già lại bảo không.{TAG:0e000a00000002002800}\n"
        "{TAG:0e0028001200040000cd0000}Thông cảm cho ông già này nhé nhóc!"
    ),

    # 8: KO_FreeE_Event [108]
    ("TalkNNpc_USen/B3_Ko/Free/KO_FreeE_Event.msbt.json", "108"): (
        "Ngày Hội Đồ Chơi là ngày mai rồi! {TAG:0e000a0003000000}{TAG:0e0028003600040000cd0000}Khà, chẳng quan trọng\n"
        "bác bao nhiêu tuổi rồi—bác vẫn luôn thấy\n"
        "háo hức như thường.\n"
        "{TAG:0e0028000700040000cd0000}Bác rất mong được nhìn thấy nét mặt\n"
        "của cháu khi cháu thấy món quà bác tặng trong\n"
        "buổi đổi quà đấy, {TAG:0e006e0006000000}!"
    ),

    # 9: SYS_Get_DiveFish [DiveFish_02842]
    ("TalkSys_USen/SYS_Get_DiveFish.msbt.json", "DiveFish_02842"): (
        "Bắt được một con {TAG:0e00320000000400000103cd}hải sâm! {TAG:0e000a00000002000a00}Trông nó cứ núng na núng nính."
    ),
}

def clean_all():
    for (rel_path, label), new_dst in ITEMS.items():
        fp = f"{BASE_DIR}/{rel_path}"
        d = json.load(open(fp, "r", encoding="utf-8"))
        for e in d["entries"]:
            if e["label"] == label:
                src_tags = re.findall(r'\{TAG:[^}]+\}', e.get("src", ""))
                dst_tags = re.findall(r'\{TAG:[^}]+\}', new_dst)
                if src_tags != dst_tags:
                    print(f"Warning: tag mismatch in {rel_path} [{label}]:\nSRC: {src_tags}\nDST: {dst_tags}")
                e["dst"] = new_dst
                break
        with open(fp, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
        print(f"Cleaned {rel_path} [{label}]")

if __name__ == "__main__":
    clean_all()
