#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/clean_last_4_deep_idioms.py
Fixes:
1. SP_alp_Amiibo [101]: "sự chia rẽ nhạt nhẽo" (lickety-split) -> "nhanh như chớp"
2. SP_mol_FieldTidying [014_04]: "chia rẽ qua Bells" (forked over) -> "đã thanh toán hết Bells"
3. SP_owl_Comment_Fish [Fish_02239]: "sân cỏ" (turf) / "ký tự char" (char fish) -> "địa bàn" / "con cá hồi char"
4. AN_Spot_Museum_Fish [002_02]: "sân cỏ của họ hoặc lướt sóng" (turf or surf) -> "địa bàn hay vùng biển của chúng"
"""

import json
import re

BASE_DIR = "/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/translated"

ITEMS = {
    ("TalkSNpc_USen/alp/SP_alp_Amiibo.msbt.json", "101"): [
        ("Tôi đang chạy đua với sự chia rẽ nhạt nhẽo!", "Tôi đang phóng qua đó nhanh như chớp đây!")
    ],
    ("TalkSNpc_USen/mol/SP_mol_FieldTidying.msbt.json", "014_04"): [
        ("Nhưng {TAG:0e0073000000020000cd} rồi\nchia rẽ qua Bells cho\nngày, vì vậy bạn không phải trả một khoản nào!",
         "Nhưng {TAG:0e0073000000020000cd} đã thanh toán\nhết Bells cho ngày hôm nay rồi,\nnên bạn không phải trả một xu nào cả!")
    ],
    ("TalkSNpc_USen/owl/SP_owl_Comment_Fish.msbt.json", "Fish_02239"): [
        ('"sân cỏ" của họ từ những người khác.', '"địa bàn" của mình trước những kẻ khác.'),
        ("một ký tự {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}char {TAG:0e00000003000200ffff} lớn như",
         "một con {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}cá hồi char {TAG:0e00000003000200ffff} to lớn như"),
    ],
    ("TalkNNpc_USen/G4_An/Spot/AN_Spot_Museum_Fish.msbt.json", "002_02"): [
        ("như mình đang xâm chiếm sân cỏ của họ {TAG:0e006e0000000000}{TAG:0e000a0002000000}hoặc lướt sóng!",
         "như mình đang xâm phạm địa bàn của chúng {TAG:0e006e0000000000}{TAG:0e000a0002000000}hay vùng biển của chúng vậy!")
    ],
}

def clean():
    for (rel_path, label), reps in ITEMS.items():
        fp = f"{BASE_DIR}/{rel_path}"
        d = json.load(open(fp, "r", encoding="utf-8"))
        for e in d["entries"]:
            if e["label"] == label:
                dst = e["dst"]
                for old_s, new_s in reps:
                    assert old_s in dst, f"Not found in {rel_path}: {old_s}"
                    dst = dst.replace(old_s, new_s)
                
                src_tags = re.findall(r'\{TAG:[^}]+\}', e.get("src", ""))
                dst_tags = re.findall(r'\{TAG:[^}]+\}', dst)
                if src_tags:
                    assert src_tags == dst_tags, f"Tag mismatch in {rel_path}"
                e["dst"] = dst
                break
        with open(fp, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
        print(f"Cleaned {rel_path} [{label}]")

if __name__ == "__main__":
    clean()
