import os, sys, json
sys.path.insert(0, "/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/tools")
from translation_review import check_tags

REPO_ROOT = "/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa"

# 7 exact replacements preserving 100% tags
UPDATES = {
    ("translated/TalkNNpc_USen/G4_An/GEvent/AN_GEvent_BirthdayN_H.msbt.json", "030"):
        "{TAG:0e0028001b00040000cd0000}CHỊ BIẾT NGAY em sẽ mang món gì đó thật tuyệt\n"
        "đến tặng chị mà. {TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000}Em mang cho chị\n"
        "{TAG:0e00320002000000}{TAG:0e007d00000002000000} đấy ư!",

    ("translated/TalkNNpc_USen/G4_An/GEvent/AN_GEvent_BirthdayN_H.msbt.json", "073"):
        "{TAG:0e0028002000040000cd0000}Ủa. {TAG:0e000a0002000000}Chị chưa thấy em quanh đây\n"
        "bao giờ. {TAG:0e0028002400040000cd0000}Chị là {TAG:0e006e000a000000}. {TAG:0e000a0002000000}Rất vui\n"
        "được gặp em, {TAG:0e006e0005000000}.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Em đến đúng lúc lắm đấy.\n"
        "{TAG:0e000a0002000000}Và lúc đó là lúc nào á?{TAG:0e000a0004000000} {TAG:0e0028000300040000cd0000}ĐÓ LÀ{TAG:0e000a0002000000} SINH NHẬT{TAG:0e000a0002000000}\n"
        "CHỊ,{TAG:0e000a00000002002800} lúc này chứ lúc nào!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Vậy nên, cứ ở lại chung vui nhé{TAG:0e000a0002000000} nếu em thích.{TAG:0e000a00000002002800}\n"
        "{TAG:0e0028003600040000cd0000}Và tin chị đi, {TAG:0e000a0002000000}em sẽ thích mê cho coi.",

    ("translated/TalkNNpc_USen/G4_An/Conv/AN_Conv_GE.msbt.json", "106"):
        "{TAG:0e0028001500040000cd0000}Chị em mình sẽ làm một tờ tạp chí! {TAG:0e000a0002000000}Chị\n"
        "sẽ cho cả thế giới thấy đảo {TAG:0e006e0008000000}\n"
        "hot đến mức nào!{TAG:0e0028000100040002cd0000}{TAG:0e00000004000000}{TAG:0e0014000300020008cd}{TAG:0e0028002500040000cd0000}Được rồi, {TAG:0e006e0003000000}, {TAG:0e0014000200020006cd}{TAG:0e000a0002000000}em sẽ là\n"
        "biên tập viên của chị. {TAG:0e000a0002000000}{TAG:0e0014000200020007cd}{TAG:0e0028000700040000cd0000}{TAG:0e000a0002000000}Còn {TAG:0e006e001f00020000cd},\n"
        "{TAG:0e0028002000040002cd0000}{TAG:0e000a0002000000}em sẽ là nhiếp ảnh gia của chị.{TAG:0e0028000100040002cd0000}{TAG:0e00000004000000}{TAG:0e0014000200020008cd}Số báo đầu tiên sẽ viết về\n"
        "ngôi sao trẻ triển vọng nhất đảo {TAG:0e006e0008000000}{TAG:0e006e0000000000}\n"
        "{TAG:0e0028001700040000cd0000}{TAG:0e000a00000002003c00}LÀ CHỊ ĐÂY!{TAG:0e0028000100040000cd0000}{TAG:0e0028000100040002cd0000}",

    ("translated/TalkNNpc_USen/G4_An/Quest/AN_Quest_Delivery_After.msbt.json", "515"):
        "{TAG:0e0028001c00040000cd0000}Em mở gói quà của chị ra rồi á? {TAG:0e000a0002000000}Món quà\n"
        "XIN LỖI của chị đấy? {TAG:0e000a00000002002800}{TAG:0e0028000b00040000cd0000}Món mà chị nhờ em mang đi\n"
        "làm hòa đấy ư?!{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Trời đất, chị giao nhầm người rồi. {TAG:0e000a0002000000}Có khi\n"
        "chị nên tự gói lại rồi đích thân đi đưa cho xong,\n"
        "{TAG:0e006e0005000000}.",

    ("translated/TalkNNpc_USen/G4_An/Quest/AN_Quest_Delivery_End.msbt.json", "005"):
        "{TAG:0e0028003700040000cd0000}Chị biết chứ, chị biết mà. {TAG:0e000a0002000000}CHỊ VỪA MỚI lấy lại được món\n"
        "{TAG:0e007d00000002000000} của mình về{TAG:0e006e0000000000}{TAG:0e000a0002000000}\n"
        "{TAG:0e0028000600040000cd0000}nhưng chị nghĩ em nên giữ lấy nó thì hơn!",

    ("translated/TalkNNpc_USen/G4_An/React/AN_React_FirstV_Stranger.msbt.json", "001_02"):
        "{TAG:0e0028002500040000cd0000}CHỊ NGHE NÓI đảo mình có khách ghé thăm.{TAG:0e000a0002000000} Chắc là em rồi!{TAG:0e000a00000002002800} {TAG:0e0028002400040000cd0000}Chào\n"
        "em, chị là {TAG:0e006e000a000000}.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Em tên là {TAG:0e006e0003000000}, nếu chị\n"
        "nhớ không nhầm. {TAG:0e000a0002000000}Chị gọi đúng tên chứ?{TAG:0e00000004000000}{TAG:0e0028003200040000cd0000}À thì, phòng trường hợp mấy cái thùng các-tông này\n"
        "chưa nói lên điều đó, {TAG:0e000a0002000000}thì chị mới dọn đến đây thôi.{TAG:0e000a00000002002800} {TAG:0e0028000700040000cd0000}Ngày đầu tiên luôn đấy,\n"
        "thật sự luôn! {TAG:0e000a0002000000}Bất ngờ chưa?{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Sau khi chị dọn dẹp xong đống thùng này\n"
        "thì em ghé chơi nhé.{TAG:0e000a00000002002800} {TAG:0e0028001200040000cd0000}Còn\n"
        "bây giờ chị phải tập trung xử lý cho xong cái đã.",

    ("translated/TalkNNpc_USen/G4_An/React/AN_React_Talkative.msbt.json", "001"):
        "{TAG:0e0028000f00040000cd0000}Áa! {TAG:0e000a0002000000}CHỊ VỪA MỚI nhớ ra là có việc\n"
        "chị phải đi làm ngay bây giờ!{TAG:0e00000004000000}Chị phải đi làm đây! {TAG:0e000a0002000000}Để sau này chị em mình\n"
        "nói chuyện tiếp nhé, {TAG:0e006e0005000000}!"
}

# Test tags against raw
for (rel, lbl), new_dst in UPDATES.items():
    raw_path = rel.replace("translated/", "raw/")
    with open(os.path.join(REPO_ROOT, raw_path)) as f:
        d = json.load(f)
    raw_src = None
    for e in d["entries"]:
        if e["label"] == lbl:
            raw_src = e["src"]
            break
    check_tags(raw_src, new_dst)
    print(f"[OK] {rel}:{lbl}")

# Apply to remediate_g4_an_master.py
with open(os.path.join(REPO_ROOT, "tools/remediate_g4_an_master.py"), "r") as f:
    code = f.read()

import remediate_g4_an_master
for k, v in UPDATES.items():
    remediate_g4_an_master.G4_REMEDIATIONS[k] = v

# Rewrite remediate_g4_an_master.py with updated dictionary
with open(os.path.join(REPO_ROOT, "tools/remediate_g4_an_master.py"), "w") as f:
    f.write('''#!/usr/bin/env python3
"""
tools/remediate_g4_an_master.py
"""
import os, sys, json
REPO_ROOT = "/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa"
sys.path.insert(0, os.path.join(REPO_ROOT, "tools"))
from translation_review import check_tags

G4_REMEDIATIONS = ''' + json.dumps({f"{k[0]}::{k[1]}": v for k, v in remediate_g4_an_master.G4_REMEDIATIONS.items()}, ensure_ascii=False, indent=2) + '''

def main():
    print(f"Validating and applying {len(G4_REMEDIATIONS)} Sisterly (G4_An) remediations...")
    errors = 0
    by_file = {}
    for key_str, new_dst in G4_REMEDIATIONS.items():
        rel_path, label = key_str.split("::")
        raw_path = rel_path.replace("translated/", "raw/")
        with open(os.path.join(REPO_ROOT, raw_path), "r", encoding="utf-8") as f:
            raw_data = json.load(f)
        raw_src = None
        for e in raw_data.get("entries", []):
            if e["label"] == label:
                raw_src = e.get("src", "")
                break
        try:
            check_tags(raw_src, new_dst)
        except Exception as e:
            print(f"[TAG ERROR] {rel_path}:{label} - {e}")
            errors += 1
        by_file.setdefault(rel_path, {})[label] = new_dst

    if errors > 0:
        print(f"FAILED pre-validation with {errors} errors. Aborting.")
        sys.exit(1)

    print("ALL G4_AN ENTRIES PASSED check_tags 100%!")
    applied = 0
    for rel_path, label_map in by_file.items():
        full_path = os.path.join(REPO_ROOT, rel_path)
        with open(full_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        modified = False
        for e in data.get("entries", []):
            lbl = e["label"]
            if lbl in label_map:
                e["dst"] = label_map[lbl]
                modified = True
                applied += 1
        if modified:
            with open(full_path, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
                f.write("\\n")
    print(f"Successfully applied {applied} remediations across {len(by_file)} files.")

if __name__ == "__main__":
    main()
''')
print("Updated tools/remediate_g4_an_master.py successfully.")
