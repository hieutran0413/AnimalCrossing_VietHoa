#!/usr/bin/env python3
"""
tools/remediate_rco_plot_master.py

Sửa triệt để 11 câu thoại của Tom Nook (rco) bị dịch sai plot -> âm mưu / cốt truyện,
housing kit -> bộ vỏ / bộ housing, dặm -> điểm Nook Miles, xưng tôi - gọi cậu.
"""

import os, sys, json
REPO_ROOT = "/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa"
sys.path.insert(0, os.path.join(REPO_ROOT, "tools"))
from translation_review import check_tags

UPDATES = {
    # 01: SP_rco_00_Common:017
    ("translated/TalkSNpc_USen/rco/SP_rco_00_Common.msbt.json", "017"):
        "{TAG:0e0028000700040000cd0000}Vâng, vâng! Tuyệt vời quá!{TAG:0e000a0004000000}{TAG:0e0028000000040000cd0000} Giờ bước\n"
        "tiếp theo{TAG:0e000a0001000000}{TAG:0e0028000200040000cd0000} là cậu hãy ra ngoài và\n"
        "chọn cho mình một lô đất mới nhé.",

    # 02: SP_rco_05_MigrantsQuest:042_01
    ("translated/TalkSNpc_USen/rco/SP_rco_05_MigrantsQuest.msbt.json", "042_01"):
        "{TAG:0e0028002900040000cd0000}Sau khi dựng {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}bộ dựng nhà {TAG:0e00000003000200ffff}cho một lô đất, cậu nhớ kiểm tra danh sách đồ đạc cần chuẩn bị cho lô đất đó nữa nhé.{TAG:0e0028000200040000cd0000}",

    # 03: SP_rco_05_MigrantsQuest:106
    ("translated/TalkSNpc_USen/rco/SP_rco_05_MigrantsQuest.msbt.json", "106"):
        "{TAG:0e0028000000040000cd0000}Nhân tiện, tôi dự định sẽ thông báo cho cả đảo biết về cư dân chuyển đến hoặc chuyển đi trong các buổi phát thanh hằng ngày.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Tuy nhiên, ngay khi biết ai sẽ dọn vào ngôi nhà nào, tôi sẽ gắn thông tin lên biển báo của lô đất đó. {TAG:0e0028000200040000cd0000}Nếu tò mò, cậu cứ ghé qua biển báo mà xem nhé!",

    # 04: SP_rco_05_MigrantsQuest:152_02
    ("translated/TalkSNpc_USen/rco/SP_rco_05_MigrantsQuest.msbt.json", "152_02"):
        "{TAG:0e0028000000040000cd0000}Nhân tiện, tôi dự định sẽ thông báo cho cả đảo biết về cư dân chuyển đến hoặc chuyển đi trong các buổi phát thanh hằng ngày.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Tuy nhiên, ngay khi biết ai sẽ dọn vào ngôi nhà nào, tôi sẽ gắn thông tin lên biển báo của lô đất đó. {TAG:0e0028000200040000cd0000}Nếu tò mò, cậu cứ ghé qua biển báo mà xem nhé!",

    # 05: SP_rco_05_MigrantsQuest:202_01
    ("translated/TalkSNpc_USen/rco/SP_rco_05_MigrantsQuest.msbt.json", "202_01"):
        "{TAG:0e0028000300040000cd0000}Nhờ có cậu mà các lô đất đã sẵn sàng, và chúng ta có thể tiến hành xây dựng cũng như chào đón những cư dân mới rồi!",

    # 06: SP_rco_06_Office:204
    ("translated/TalkSNpc_USen/rco/SP_rco_06_Office.msbt.json", "204"):
        "{TAG:0e0028000d00040000cd0000}Tôi rất muốn nói lời cảm ơn sự hợp tác nhiệt tình của cậu, {TAG:0e000a0002000000}{TAG:0e0028000b00040000cd0000}nhưng e là túi đồ của cậu đang đầy quá rồi! {TAG:0e0028000000040000cd0000}Tôi cần đưa cho cậu một {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}bộ dựng nhà{TAG:0e00000003000200ffff} để chọn một lô đất, {TAG:0e000a0001000000}nên hãy quay lại nói chuyện{TAG:0e0028000200040000cd0000} sau khi dọn bớt chỗ trống nhé, hm?",

    # 07: SP_rco_06_Office:205_02
    ("translated/TalkSNpc_USen/rco/SP_rco_06_Office.msbt.json", "205_02"):
        "{TAG:0e0028000200040000cd0000}Cảm ơn cậu rất nhiều!{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Tôi sẽ trao ngay {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}bộ dựng nhà{TAG:0e00000003000200ffff}{TAG:0e000a0001000000} cần thiết cho cậu. Cậu hãy dùng nó để chọn một lô đất cho ngôi nhà mới nhé, {TAG:0e006e0001000000}.{TAG:0e0028000200040000cd0000}",

    # 09: SP_rco_07_IslandDevelopment:407_01
    ("translated/TalkSNpc_USen/rco/SP_rco_07_IslandDevelopment.msbt.json", "407_01"):
        "{TAG:0e0028000200040000cd0000}Cậu sẽ cần một {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}bộ dựng nhà{TAG:0e00000003000200ffff}{TAG:0e000a0001000000} để dành sẵn một lô đất cho ngôi nhà của họ. {TAG:0e000a0002000000}Hãy quay lại gặp tôi khi túi đồ của cậu có chỗ trống nhé!",

    # 10: SP_rco_07_IslandDevelopment:503
    ("translated/TalkSNpc_USen/rco/SP_rco_07_IslandDevelopment.msbt.json", "503"):
        "{TAG:0e0028000000040000cd0000}{TAG:0e0028003100040000cd0000}Hmmmm{TAG:0e006e0000000000} Việc này khiến tôi phải suy nghĩ đây.{TAG:0e000a0003000000} {TAG:0e0028000d00040000cd0000}Chúng ta không thể đoán trước được khi nào có người muốn dọn tới đây.{TAG:0e00000004000000}Nhưng nếu cứ đợi có người tới mới vội vã đi tìm lô đất thì làm ăn chắp vá quá{TAG:0e006e0000000000}{TAG:0e000a0003000000}{TAG:0e0028001e00040000cd0000}{TAG:0e000a0003000000}{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}{TAG:0e000a0002000000}A! Đúng rồi, tất nhiên rồi!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Như một phần của kế hoạch {TAG:0e000000030002000100}cải thiện cơ sở hạ tầng{TAG:0e00000003000200ffff}, chúng ta sẽ quy hoạch sẵn các lô đất từ trước và mở bán chúng!{TAG:0e0028000200040000cd0000} {TAG:0e0028003700040000cd0000}Tôi sẽ phải thu một khoản phí dịch vụ nhỏ, nhưng{TAG:0e000a0002000000}{TAG:0e0028002900040000cd0000} nếu có người mua dọn vào, tôi sẽ thưởng điểm Nook Miles hậu hĩnh cho cậu!{TAG:0e0028000200040000cd0000}{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0001000000}, tôi rất hy vọng có thể tiếp tục trông cậy vào sự giúp đỡ của cậu.",

    # 11: SP_rco_20_PhoneCall:002_01
    ("translated/TalkSNpc_USen/rco/SP_rco_20_PhoneCall.msbt.json", "002_01"):
        "{TAG:0e00640005000000}Tuyệt vời! Tôi rất nhẹ nhõm khi biết mọi việc đều đang diễn ra đúng theo kế hoạch.{TAG:0e00000004000000}Cậu nhớ kiểm tra chiếc {TAG:0e000000030002000100}thùng đồ{TAG:0e00000003000200ffff} đặt trước lô đất của mỗi căn nhà nhé. Ở đó sẽ ghi các món đồ cần chuẩn bị cho lô đất đó. Đồ nội thất thì hãy đặt vào trong {TAG:0e000000030002000100}thùng{TAG:0e00000003000200ffff}, còn đồ ngoại thất thì hãy bày xung quanh lô đất. Chúng ta muốn xung quanh nhà trông thật đẹp đẽ và ngăn nắp đúng không nào, hm?{TAG:0f0064000500}"
}

def main():
    print(f"Validating and applying {len(UPDATES)} Tom Nook plot fixes...")
    errors = 0
    by_file = {}
    for (rel_path, label), new_dst in UPDATES.items():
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

    print("ALL 11 TOM NOOK ENTRIES PASSED check_tags 100%!")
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
                f.write("\n")
    print(f"Successfully applied {applied} remediations across {len(by_file)} files.")

if __name__ == "__main__":
    main()
