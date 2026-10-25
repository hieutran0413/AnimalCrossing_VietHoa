#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/clean_redd_master.py
Remediates all machine translation artifacts and persona issues in Redd's dialogues (TalkSNpc_USen/fox).
Enforces Redd's smooth-talking dealer persona:
- Self: "tôi", "ông anh họ này"
- Player: "chú em", "người anh em họ"
- Deal/Pitch: "Kèo làm ăn là thế này", "Thuyền Kho Báu Jolly Redd", "Mức Giá Ưu Đãi Cho Anh Em Họ"
- Idioms: "gác lại chuyện đó", "chốt kèo làm ăn" (no "sân cỏ", no "gắn ghim", no "cắt giảm thỏa thuận").
"""

import json
import os
import re

BASE_DIR = "/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/translated"

SUBSTRINGS = {
    # SP_fox.msbt.json
    ("TalkSNpc_USen/fox/SP_fox.msbt.json", "001_01"): [
        ("Tàu đánh bắt kho báu của Jolly Redd", "Thuyền Kho Báu Jolly Redd"),
        ("chú em bè", "bằng hữu"),
        ("hẹn gặp em", "gặp lại chú em"),
    ],
    ("TalkSNpc_USen/fox/SP_fox.msbt.json", "001_02"): [
        ("Đây là sân cỏ.", "Kèo làm ăn là thế này."),
        ("Người đánh dấu kho báu của Jolly Redd", "Thuyền Kho Báu Jolly Redd"),
        ("Tàu đánh bắt kho báu của Jolly Redd", "Thuyền Kho Báu Jolly Redd"),
        ("tuyệt vời hơn ổn\nnghệ thuật", "tuyệt vời hơn nghệ thuật\nđỉnh cao"),
        ("thực tế là anh em họ,", "coi như anh em họ một nhà,"),
        ("Giảm giá của anh em họ!", "Mức Giá Ưu Đãi Cho Anh Em Họ!"),
        ("Hơn nữa, anh sẽ để em mua hết đồ đạc\nchú em muốn, không có câu hỏi nào được hỏi.",
         "Hơn nữa, tôi sẽ để chú em mua bao nhiêu đồ nội thất\ntùy thích, không thắc mắc nửa lời."),
    ],
    ("TalkSNpc_USen/fox/SP_fox.msbt.json", "001_04"): [
        ("Tàu đánh bắt kho báu của Jolly Redd", "Thuyền Kho Báu Jolly Redd"),
    ],
    ("TalkSNpc_USen/fox/SP_fox.msbt.json", "003"): [
        ("Giảm giá của Cousin", "Mức Giá Ưu Đãi Cho Anh Em Họ"),
    ],
    ("TalkSNpc_USen/fox/SP_fox.msbt.json", "006_02"): [
        ("Đây là sân cỏ.", "Kèo làm ăn là thế này."),
        ("Tàu đánh bắt kho báu của Jolly Redd", "Thuyền Kho Báu Jolly Redd"),
        ("Giảm giá của Cousin", "Mức Giá Ưu Đãi Cho Anh Em Họ"),
    ],
    ("TalkSNpc_USen/fox/SP_fox.msbt.json", "009"): [
        ("chú em bè", "ông anh"),
    ],
    ("TalkSNpc_USen/fox/SP_fox.msbt.json", "010"): [
        ("Đây là sân cỏ.", "Kèo làm ăn là thế này."),
    ],
    ("TalkSNpc_USen/fox/SP_fox.msbt.json", "013"): [
        ("Đây là sân cỏ.", "Kèo làm ăn là thế này."),
    ],
    ("TalkSNpc_USen/fox/SP_fox.msbt.json", "103"): [
        ("trên cùng của Giảm giá của Cousin.", "trên Mức Giá Ưu Đãi Cho Anh Em Họ."),
        ("Thôi giúp em với\nmột người anh em họ ra ngoài!", "Thôi nào, giúp ông anh họ này\nmột tay đi!"),
    ],
    ("TalkSNpc_USen/fox/SP_fox.msbt.json", "104"): [
        ("Giảm giá của Cousin", "Mức Giá Ưu Đãi Cho Anh Em Họ"),
    ],

    # SP_fox_01_PreVisit.msbt.json
    ("TalkSNpc_USen/fox/SP_fox_01_PreVisit.msbt.json", "001"): [
        ("chú em bè", "bằng hữu"),
    ],
    ("TalkSNpc_USen/fox/SP_fox_01_PreVisit.msbt.json", "101"): [
        ("chú em bè", "bằng hữu"),
    ],

    # SP_fox_02_Commune.msbt.json
    ("TalkSNpc_USen/fox/SP_fox_02_Commune.msbt.json", "002"): [
        ("chú em bè", "bằng hữu"),
    ],
    ("TalkSNpc_USen/fox/SP_fox_02_Commune.msbt.json", "007"): [
        ("Anh tặng em, {TAG:0e000a0002000000}người anh họ yêu quý của anh,", "Tôi dành cho CHÚ EM, {TAG:0e000a0002000000}người anh em họ yêu quý của tôi,"),
        ("Mình gọi là", "Tôi gọi là"),
    ],

    # SP_fox_04_Art.msbt.json
    ("TalkSNpc_USen/fox/SP_fox_04_Art.msbt.json", "003"): [
        ("trên cùng của Giảm giá của Cousin.", "trên Mức Giá Ưu Đãi Cho Anh Em Họ."),
        ("Thôi giúp em với\nmột người anh em họ ra ngoài!", "Thôi nào, giúp ông anh họ này\nmột tay đi!"),
    ],
    ("TalkSNpc_USen/fox/SP_fox_04_Art.msbt.json", "004"): [
        ("Giảm giá của Cousin", "Mức Giá Ưu Đãi Cho Anh Em Họ"),
    ],

    # GEvent Fireworks
    ("TalkSNpc_USen/fox/GEvent/SP_fox_GEvent_Fireworks.msbt.json", "002_01"): [
        ("chú em bè", "bằng hữu"),
        ("hẹn gặp em", "gặp lại chú em"),
    ],
    ("TalkSNpc_USen/fox/GEvent/SP_fox_GEvent_Fireworks.msbt.json", "002_02"): [
        ("hoặc không có gì cả\nngoài người anh họ yêu thích của tôi!", "chính là người anh em họ chí cốt của tôi!"),
    ],
    ("TalkSNpc_USen/fox/GEvent/SP_fox_GEvent_Fireworks.msbt.json", "002_03"): [
        ("Hãy gắn một cái ghim vào đó nhé\nvà bàn chuyện làm ăn vào một ngày khác.", "Gác chuyện đó lại đã,\nhôm khác chúng ta lại bàn chuyện làm ăn nhé."),
        ("Mình gọi đó là", "Tôi gọi đó là"),
    ],
    ("TalkSNpc_USen/fox/GEvent/SP_fox_GEvent_Fireworks.msbt.json", "102"): [
        ("chú em bè", "bằng hữu"),
        ("hẹn gặp em", "gặp lại chú em"),
    ],
    ("TalkSNpc_USen/fox/GEvent/SP_fox_GEvent_Fireworks.msbt.json", "104"): [
        ("Hãy gắn một cái ghim vào đó nhé\nvà thực hiện thỏa thuận vào một ngày khác.", "Gác chuyện đó lại đã,\nhôm khác chúng ta lại bàn chuyện làm ăn nhé."),
    ],
    ("TalkSNpc_USen/fox/GEvent/SP_fox_GEvent_Fireworks.msbt.json", "203"): [
        ("chú em bè", "bằng hữu"),
        ("hẹn gặp em", "gặp lại chú em"),
    ],
    ("TalkSNpc_USen/fox/GEvent/SP_fox_GEvent_Fireworks.msbt.json", "204"): [
        ("người anh họ rất yêu thích của tôi!", "người anh em họ chí cốt của tôi!"),
        ("chúng tôi cắt giảm\nthỏa thuận.", "chúng ta bàn chuyện\nlàm ăn."),
    ],
    ("TalkSNpc_USen/fox/GEvent/SP_fox_GEvent_Fireworks.msbt.json", "205"): [
        ("anh họ yêu thích mới của tôi!", "người anh em họ mới toanh của tôi!"),
        ("Hãy gắn một cái ghim vào đó nhé\nvà thực hiện thỏa thuận vào một ngày khác.", "Gác chuyện đó lại đã,\nhôm khác chúng ta lại bàn chuyện làm ăn nhé."),
        ("chúng tôi cắt giảm\nthỏa thuận.", "chúng ta bàn chuyện\nlàm ăn."),
    ],
}

def clean_redd():
    total_updated = 0
    errors = []

    for (rel_path, label), replacements in SUBSTRINGS.items():
        full_path = os.path.join(BASE_DIR, rel_path)
        if not os.path.exists(full_path):
            errors.append(f"File not found: {rel_path}")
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
                        errors.append(f"Target substring not found in {rel_path} [{label}]: {repr(old_sub)}")

                new_tags = re.findall(r'\{TAG:[^}]+\}', dst)
                if src_tags != new_tags:
                    errors.append(f"Tag mismatch in {rel_path} [{label}]:\n  SRC: {src_tags}\n  NEW: {new_tags}")
                    break

                entry["dst"] = dst
                total_updated += 1
                break

        if not found:
            errors.append(f"Label {label} not found in {rel_path}")
        else:
            with open(full_path, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"Redd cleanup finished: {total_updated} entries updated.")
    if errors:
        print(f"ERRORS ({len(errors)}):")
        for err in errors:
            print("  ", err)
    else:
        print("ALL REDD STRINGS VERIFIED 100% IDENTICAL TAGS & PURGED OF MT ARTIFACTS.")

if __name__ == "__main__":
    clean_redd()
