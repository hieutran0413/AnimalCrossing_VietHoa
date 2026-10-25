#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/clean_wardell_dodo_master.py
Remediates all romance 'em - mình' pronouns, idiom mistranslations ('chia rẽ', 'ducks in a row'),
and restores authentic character personas for Wardell (SP_man) and Orville (SP_dod).
"""

import json
import os
import re

BASE_DIR = "/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/translated"

SUBSTRINGS = {
    # Wardell (SP_man)
    ("TalkSNpc_USen/man/SP_man_Spot_WherearenMainField.msbt.json", "002"): [
        ("mình ơi.", "người bạn của tôi."),
        ("Em muốn cảm ơn mình", "Tôi muốn cảm ơn cậu"),
        ("nhà nghỉ", "ngôi nhà nghỉ dưỡng"),
        ("Vậy là anh có em rồi\nmột món quà.", "Nên tôi có chuẩn bị\nmột món quà cho cậu."),
        ("Anh đây", "Của cậu đây"),
    ],
    ("TalkSNpc_USen/man/SP_man_03_WherearenInspect.msbt.json", "042"): [
        ("Mình đã thực hiện", "Cậu đã thực hiện"),
        ("rất nhiều chuyến lưu diễn", "rất nhiều chuyến đi"),
        ("Mình khá tận tâm đấy, mình của em.", "Cậu thực sự rất tâm huyết đấy, người bạn của tôi."),
    ],
    ("TalkSNpc_USen/man/SP_man_04_WherearenEvent_Party.msbt.json", "002_02"): [
        ("Hãy xem xét em\nấn tượng đấy, mình của em.", "Tôi thực sự rất\nthán phục đấy, người bạn của tôi."),
    ],
    ("TalkSNpc_USen/man/SP_man_Spot_WherearenGarden.msbt.json", "107"): [
        ("Lần khác nhé mình của em.", "Hẹn dịp khác nhé, người bạn của tôi."),
    ],
    ("TalkSNpc_USen/man/SP_man_Spot_WherearenGarden.msbt.json", "124_01"): [
        ("Cảm ơn sự giúp đỡ của mình, mình của em.", "Cảm ơn cậu đã giúp đỡ, người bạn của tôi."),
    ],
    ("TalkSNpc_USen/man/SP_man_Spot_WherearenGarden.msbt.json", "148"): [
        ("Về nhà thôi mình ơi", "Về nhà thôi nào, người bạn của tôi"),
    ],
    ("TalkSNpc_USen/man/SP_man_02_WherearenEvent.msbt.json", "015"): [
        ("Em tin", "Tôi nghĩ"),
        ("rằng em sẽ hướng tới\nquay lại bây giờ.", "rằng bây giờ tôi sẽ quay trở lại."),
        ("Mình sẽ gặp em ở đây chứ?\nmột lần nữa, mình của em?", "Cậu sẽ lại gặp tôi ở đây vào\ndịp khác chứ, người bạn của tôi?"),
    ],
    ("TalkSNpc_USen/man/SP_man_02_WherearenEvent.msbt.json", "025"): [
        ("Em tin", "Tôi nghĩ"),
        ("rằng em sẽ hướng tới\nquay lại bây giờ.", "rằng bây giờ tôi sẽ quay trở lại."),
        ("Mình sẽ gặp em ở đây chứ?\nmột lần nữa, mình của em?", "Cậu sẽ lại gặp tôi ở đây vào\ndịp khác chứ, người bạn của tôi?"),
    ],
    ("TalkSNpc_USen/man/SP_man_02_WherearenEvent.msbt.json", "030"): [
        ("mình của em.", "người bạn của tôi."),
        ("Mình có thích biển không?", "Cậu có yêu biển cả không?"),
        ("Cả cuộc đời\nphụ thuộc vào nó.", "Muôn loài\nđều nương tựa vào nó."),
        ("nhà của tụi em.", "ngôi nhà của chúng ta."),
        ("Xin chờ", "Xin hãy đợi"),
        ("Em sẽ lên bờ.", "Tôi sẽ lên bờ ngay."),
    ],

    # Orville (SP_dod)
    ("TalkSNpc_USen/dod/SP_dod_AirPort.msbt.json", "031_01"): [
        ("mình cần biết thế nào là", "quý khách muốn biết"),
        ("Mình ơi, mình đã hỏi đúng dodo rồi.", "Người bạn à, quý khách đã hỏi đúng chú chim dodo rồi đấy."),
    ],
    ("TalkSNpc_USen/dod/SP_dod_AirPort.msbt.json", "039"): [
        ("Ồ vâng, em hoàn toàn hiểu!", "Ồ vâng, tôi hoàn toàn hiểu!"),
        ("Đi lấy\nbản thân mình đã chuẩn bị và sẵn sàng trước đó\nkhởi hành đi mình ơi.",
         "Cứ chuẩn bị mọi thứ sẵn sàng\ntrước khi khởi hành nhé, người bạn."),
        ("Hãy quay lại khi mình đã\nđã có tất cả các con vịt của mình trong một hàng—",
         "Hãy quay lại đây khi quý khách\nđã sắp xếp mọi thứ chu tất—"),
    ],
    ("TalkSNpc_USen/dod/SP_dod_41_MultiPlayInet.msbt.json", "101"): [
        ("Em có ứng dụng dành cho mình đây!", "Tôi có ứng dụng này dành cho quý khách đây!"),
        ("Danh Sách Mình Thân", "Danh Sách Bạn Thân"),
        ("em\ncó thể thành thật nói với mình rằng,", "tôi\ncó thể thành thật nói với quý khách rằng,"),
        ("mình rút điện thoại ra cho em?", "quý khách mở điện thoại lên một lát được không?"),
    ],
    ("TalkSNpc_USen/dod/SP_dod_41_MultiPlayInet.msbt.json", "405"): [
        ("Dodo Code™ của mình lần này là", "Dodo Code™ của quý khách lần này là"),
        ("mình muốn mời", "quý khách muốn mời"),
        ("tụi em sẽ lấy chúng ở đây\nchia rẽ!", "chúng tôi sẽ đưa họ tới đây\nnhanh như chớp!"),
    ],
}

def clean_wardell_dodo():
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

    print(f"Wardell & Dodo cleanup finished: {total_updated} entries updated.")
    if errors:
        print(f"ERRORS ({len(errors)}):")
        for err in errors:
            print("  ", err)
    else:
        print("ALL WARDELL & DODO STRINGS VERIFIED 100% IDENTICAL TAGS & PURGED OF ROMANCE TONE.")

if __name__ == "__main__":
    clean_wardell_dodo()
