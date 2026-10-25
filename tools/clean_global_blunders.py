#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/clean_global_blunders.py
Fixes notorious MT glitches:
1. STR_Common [1834]: "chị em có khả năng" -> "Tiệm may Chị Em Able"
2. SYS_PhoneApp2 [2002]: Resetti Rescue Service MT idioms ("sắc sảo bánh quy", "Người gầy đây", "thô bạo xung quanh các cạnh")
3. DIALOG_Region [Item_01004]: "chào đón anh tôi vào" -> "nghênh đón Ngài vào nhà ban phúc lành"
"""

import json
import re

BASE_DIR = "/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/translated"

# 1. STR_Common.msbt.json
fp1 = f"{BASE_DIR}/String_USen/STR_Common.msbt.json"
d1 = json.load(open(fp1, "r", encoding="utf-8"))
for e in d1["entries"]:
    if e["label"] == "1834":
        e["dst"] = "Tiệm may Chị Em Able"
        print("Updated STR_Common [1834] to 'Tiệm may Chị Em Able'")
with open(fp1, "w", encoding="utf-8") as f:
    json.dump(d1, f, ensure_ascii=False, indent=2)

# 2. SYS_PhoneApp2.msbt.json
fp2 = f"{BASE_DIR}/TalkSys_USen/SYS_PhoneApp2.msbt.json"
d2 = json.load(open(fp2, "r", encoding="utf-8"))
for e in d2["entries"]:
    if e["label"] == "2002":
        new_dst = (
            "{TAG:0e00640005000000}Hế hế. Thấy có gì khang khác không? {TAG:0e000a00000002001e00}"
            "Tôi đoán là chú em sẽ nhận ra mà.{TAG:0e00000004000000}"
            "Ừ, {TAG:0e000a0002000000}chú em nhanh nhạy thật đấy, {TAG:0e006e0001000000}.{TAG:0e00000004000000}"
            "Chuyện thực ra là thế này.{TAG:0e000a0002000000} "
            "{TAG:0e000000030002000300}Rese{TAG:0e00000003000200ffff}{TAG:0e006e0000000000} "
            "Ý tôi là, tổng đài viên dịch vụ hiện đang bận chút việc riêng trong lúc này.{TAG:0e00000004000000}"
            "Tôi đang trực thay cậu ấy. {TAG:0e000a0002000000}Cứ xem tôi như giáo viên dạy thay nếu muốn.{TAG:0e00000004000000}"
            "Tôi không phải kiểu chuột chũi quý tộc gì cho cam, nên thông cảm nhé nếu tôi ăn nói hơi cộc cằn một chút.{TAG:0e00000004000000}"
            "Giờ thì, {TAG:0e000a0001000000}khụ khụ{TAG:0e006e0000000000}{TAG:0f0064000500}"
        )
        src_tags = re.findall(r'\{TAG:[^}]+\}', e["src"])
        new_tags = re.findall(r'\{TAG:[^}]+\}', new_dst)
        assert src_tags == new_tags, f"Tag mismatch in SYS_PhoneApp2:\n{src_tags}\n{new_tags}"
        e["dst"] = new_dst
        print("Updated SYS_PhoneApp2 [2002]")
with open(fp2, "w", encoding="utf-8") as f:
    json.dump(d2, f, ensure_ascii=False, indent=2)

# 3. DIALOG_Region.msbt.json
fp3 = f"{BASE_DIR}/Dialog_USen/DIALOG_Region.msbt.json"
d3 = json.load(open(fp3, "r", encoding="utf-8"))
for e in d3["entries"]:
    if e["label"] == "Item_01004":
        new_dst = (
            "Sự kiện: {TAG:0e000000030002000100}Shōgatsu (Ngày đầu năm mới){TAG:0e00000003000200ffff}\n"
            "Theo truyền thống Nhật Bản, vị thần năm mới\n"
            "Toshigami-sama sẽ ghé thăm từng ngôi nhà vào ngày mùng một\n"
            "đầu năm để ban phước lành. Kadomatsu giống như\n"
            "cây nêu chỉ đường nghênh đón Ngài vào nhà."
        )
        src_tags = re.findall(r'\{TAG:[^}]+\}', e["src"])
        new_tags = re.findall(r'\{TAG:[^}]+\}', new_dst)
        assert src_tags == new_tags, f"Tag mismatch in DIALOG_Region:\n{src_tags}\n{new_tags}"
        e["dst"] = new_dst
        print("Updated DIALOG_Region [Item_01004]")
with open(fp3, "w", encoding="utf-8") as f:
    json.dump(d3, f, ensure_ascii=False, indent=2)

print("All global blunders cleanly resolved!")
