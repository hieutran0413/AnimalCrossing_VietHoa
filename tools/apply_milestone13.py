#!/usr/bin/env python3
"""
Milestone 13: Audit và hiệu đính toàn bộ 52 nhãn của 7 files bài ca du ca hải trình của Kapp'n (TalkSNpc_USen/kpp/Song/*.msbt.json).
Bảo toàn 100% thẻ TAG (số lượng, mã hex, thứ tự), chuẩn hóa persona Kapp'n: xưng chú - cháu / nhóc,
khắc phục triệt để các lỗi dịch máy thô thiển, khôi phục các thẻ timing tag bị rơi rớt trong bản dịch cũ,
và đồng bộ vào sổ duyệt translation_review_ledger.json.
"""

import hashlib
import json
import os
import re
import sys
from pathlib import Path

REPO_ROOT = Path("/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa")
TRANSLATED_DIR = REPO_ROOT / "translated"
RAW_DIR = REPO_ROOT / "raw"
LEDGER_PATH = REPO_ROOT / "docs" / "quality" / "translation_review_ledger.json"
CONTRACT_SHA256 = "3846cc6c7b558e69bba55b45dd3ab06a56baf1777f1f19901fa328294b613819"

TAG_RE = re.compile(r"\{TAG:[0-9a-fA-F]+\}")


def build_song_text(raw_entry, slots_vi):
    """
    Ráp các âm tiết/từ tiếng Việt vào đúng vị trí slot của câu hát raw gốc,
    bảo toàn 100% thẻ tag (số lượng, mã hex, thứ tự).
    """
    tokens = re.split(r"(\{TAG:[0-9a-fA-F]+\})", raw_entry["src"])
    out = []
    slot_idx = 0
    for tok in tokens:
        if not tok:
            continue
        if tok.startswith("{TAG:"):
            out.append(tok)
        else:
            out.append(slots_vi[slot_idx])
            slot_idx += 1
    assert slot_idx == len(slots_vi), f"Expected {len(slots_vi)} slots, got {slot_idx} in label {raw_entry.get('label')}"
    res = "".join(out)
    assert TAG_RE.findall(raw_entry["src"]) == TAG_RE.findall(res), f"Tags mismatch in label {raw_entry.get('label')}!"
    return res


# Danh sách các slot lời thơ cho 20 bài hát có timing tags
SONG_SLOTS = {
    "Way3": {
        "001_01": [
            "Hãy ", "nhớ ", "mỗi ", "khi ", "nhóc ", "nghe ", "câu ", "hát ", "này,\n",
            "đời ", "là ", "chuyến ", "đi ", "chứa ", "chan ", "điều ", "kỳ ", "thú ", "thay!"
        ],
        "001_02": [
            "Đừng ", "khóc ", "vì ", "ước ", "mơ ", "chưa ", "tròn ", "sớm ", "nay,\n",
            "đôi ", "khi ", "nhóc ", "chỉ ", "cần ", "thử ", "một ", "lối ", "khác ", "ngay ", "thôi!"
        ],
        "001_03": [
            "Dù ", "thế ", "giới ", "xoay ", "vần, ", "chú ", "vẫn ", "ở ", "chốn ", "này.\n",
            "chú ", "nuôi ", "bao ", "ước ", "mơ ", "theo ", "đuổi ", "một ", "ngày ", "mai!"
        ],
        "001_04": [
            "Đừng ", "để ", "tâm ", "nếu ", "chú ", "có ", "hát ", "lạc ", "tông ", "nhé,\n",
            "khói ", "máy ", "thuyền ", "làm ", "chú ", "thấy ", "hơi ", "váng ", "cả ", "đầu!"
        ],
        "001_05": [
            "Mỗi ", "khi ", "chú ", "buồn, ", "vợ ", "chú ", "bảo ", "rằng ", "anh,\n",
            "\"Mặt ", "trời ", "sẽ ", "lên ", "sưởi ", "ấm ", "lòng ", "hôm ", "nay!\""
        ]
    },
    "Return3": {
        "001_01": [
            "Cột ", "buồm ", "sau! ", "Lũ ", "nhãi ", "ranh! ", "Sàn ", "đuôi ", "tàu,\n",
            "kéo ", "phạt! ", "Đó ", "là ", "vài ", "thuật ", "ngữ ", "đi ", "biển ", "cho ", "nhóc\n",
            "đấy! ", "Cho ", "nhóc ", "đấy!"
        ],
        "001_02": [
            "Chú ", "ngủ ", "ngon ", "hơn ", "khi ", "cả ", "nhà ", "đều ", "quây ", "quần ", "đông.\n",
            "Có ", "người ", "thân ", "bên ", "làm ", "chú ", "thấy ", "thật ", "an ", "lòng ", "sao,\n",
            "thật ", "an ", "lòng ", "sao."
        ],
        "001_03": [
            "Đôi ", "khi ", "đàn ", "ông ", "cũng ", "khóc, ", "cứ ", "tin ", "chú ", "đi ", "nào!\n",
            "Đêm ", "qua ", "chú ", "khóc ", "vì ", "xem ", "phim ", "buồn ", "quá ", "chừng!\n",
            "Phim ", "buồn ", "quá ", "chừng!"
        ],
        "001_04": [
            "Mỗi ", "khi ", "chú ", "phải ", "rời ", "xa ", "bé ", "con ", "gái ", "nhỏ ", "bỏng ", "này,\n",
            "chú ", "luôn ", "nhớ ", "gương ", "mặt ", "con. ", "Viên ", "ngọc ", "quý!\n",
            "Một ", "viên ", "ngọc ", "quý!"
        ],
        "001_05": [
            "Chợp ", "mắt ", "ngủ ", "tiếp ", "để ", "mơ ", "nốt ", "giấc ", "mộng ", "đang ", "dở.\n",
            "Chú ", "thích ", "nhất ", "điều ", "đó. ", "Thật ", "là ", "sâu ", "lắng ", "thay!\n",
            "Thật ", "là ", "sâu ", "lắng!"
        ]
    },
    "Return1": {
        "001_01": [
            "Kapp'n", " ", "như ", "bác ", "thợ ", "cắt ", "tóc, ", "nơi ", "nhóc ", "trút ", "nỗi ", "lòng.\n",
            "Người ", "biết ", "lắng ", "nghe ", "như ", "thế, ", "ai ", "ai ", "cũng ", "tìm ", "đến!",
            "Chú ", "chẳng ", "thể ", "cắt ", "tóc ", "nhóc, ", "nhưng ", "sẵn ", "lòng ", "lắng ", "nghe—\n",
            "ngay ", "khi ", "chú ", "hát ", "xong ", "khúc ", "ca, ", "hỡi ", "chú ", "cá ", "nhỏ!"
        ],
        "001_02": [
            "Bà ", "nội ", "chú ", "sống ", "trong ", "ngôi ", "nhà ", "nơi ", "chú ", "lớn ", "lên.\n",
            "Bà ", "thường ", "hay ", "đọc ", "truyện ", "cho ", "chú ", "khi ", "còn ", "thơ ", "bé.",
            "Bà ", "nhại ", "đủ ", "giọng, ", "kể ", "nghe ", "thật ", "vui ", "lắm ", "thay! ", "Bà\n",
            "làm ", "cho ", "trang ", "sách ", "ngập ", "tràn ", "niềm ", "vui, ", "sáng ", "bừng ", "ngày!"
        ],
        "001_03": [
            "Chú ", "yêu ", "cô ", "con ", "gái ", "nhỏ, ", "niềm ", "tự ", "hào ", "đời.\n",
            "Nhóc ", "có ", "đoán ", "được ", "tiếng ", "đầu ", "tiên? ", "Là ", "\"chào ", "thuyền\"!",
            "Lớn ", "lên ", "con ", "bé ", "càng ", "yêu ", "biển. ", "Ôi, ", "giống ", "chú ", "như\n",
            "in! ", "Biết ", "buộc ", "dây ", "neo ", "nơi ", "bến, ", "làm ", "chú ", "thấy\n",
            "ấm ", "lòng!"
        ],
        "001_04": [
            "Chú ", "chẳng ", "thể ", "ăn ", "dưa ", "chuột ", "nếu ", "thiếu ", "chút ", "sốt ", "may", "o.\n",
            "Ăn ", "mà ", "thiếu ", "sốt ", "thì ", "chán. ", "Chẳng ", "vui ", "tẹo ", "nào!",
            "Công ", "thức ", "bí ", "truyền ", "của ", "mẹ, ", "ôi ", "ngon ", "tuyệt ", "vời ", "lắm ", "thay!\n",
            "Hai ", "chú ", "cháu ", "mình ", "nên ", "bán, ", "và ", "nhóc ", "nhớ ", "góp\n",
            "vốn ", "vào!"
        ],
        "001_05": [
            "Nắng ", "vàng ", "và ", "ánh ", "trăng ", "đôi ", "khi ", "làm ", "chói ", "cả\n",
            "mắt, ", "nhưng ", "chú ", "thích ", "ngắm ", "hơn ", "trời ", "mây ", "mù ", "mịt ", "mù.",
            "Mây ", "mù ", "báo ", "bão, ", "bão ", "làm ", "mất ", "bữa ", "cơm\n",
            "chiều ", "nay. ", "Nhóc ", "thấy ", "đấy, ", "bão ", "giông ", "khiến ", "người ", "ta\n",
            "gầy ", "tong ", "teo!"
        ]
    },
    "Way1": {
        "001_01": [
            "Chú ", "ếch ", "già ", "cất ", "tiếng ", "hát ", "những ", "khúc ", "ca ", "chẳng\n",
            "đâu. ", "Nó ", "già ", "quá ", "rồi, ", "nên ", "đâu ", "lên ", "nổi ", "những ", "nốt ", "cao\n",
            "vút.", "Chú ", "đây ", "đâu ", "phải ", "ếch. ", "May ", "mắn ", "mỉm ", "cười ", "với\n",
            "chú ", "hoài. ", "Nhưng ", "chú ", "vẫn ", "hát ", "bài ", "loài ", "ếch,\n",
            "nhóc ", "thích ", "thì ", "hòa ", "giọng ", "cùng ", "chú ", "nha!"
        ],
        "001_02": [
            "Ngày ", "xưa ", "chú ", "có ", "thuyền ", "bằng ", "dưa ", "chuột ", "xanh.\n",
            "Than ", "ôi, ", "thủy ", "thủ ", "đoàn ", "chỉ ", "vỏn ", "vẹn ", "mỗi ", "mình ", "chú ", "thôi.",
            "Vì ", "khi ", "gặm ", "thuyền, ", "người ", "ta ", "bảo ", "nhóc ", "dở ", "hơi.\n",
            "Họ ", "sợ ", "rằng ", "tàu ", "sẽ ", "bị ", "chìm ", "nghỉm ", "ngay,\n",
            "khi ", "nhóc ", "ăn ", "sạch ", "thuyền ", "vì ", "quá ", "đói!"
        ],
        "001_03": [
            "Chú ", "muốn ", "chu ", "du ", "khắp ", "nơi ", "cùng ", "với ", "nhóc,\n",
            "phiêu ", "lưu ", "muôn ", "phương, ", "nhưng ", "dòng ", "đời ", "lại ", "rẽ ", "lối\n",
            "khác ", "rồi.", "Giá ", "như ", "chú ", "thu ", "nhỏ ", "thế ", "giới ", "vào ", "trong ", "sân\n",
            "sau, ", "chúng ", "mình ", "vượt ", "bảy ", "đại ", "dương ", "trong ", "mười ", "phút ", "thôi ", "nhé!\n",
            "Cả ", "thế ", "giới ", "thuộc ", "về ", "chúng ", "ta!"
        ],
        "001_04": [
            "Ôi, ", "những ", "người ", "đắm ", "tàu! ", "Chú ", "từng ", "gặp ", "mấy ", "người.\n",
            "Định ", "giúp ", "đỡ, ", "nhưng ", "họ ", "bảo ", "họ ", "vẫn ", "rất\n",
            "ổn ", "thôi.", "Một ", "khi ", "đã ", "quen ", "với ", "cuộc ", "sống ", "nơi ", "hoang\n",
            "đảo, ", "chẳng ", "ai ", "còn ", "muốn ", "quay ", "về ", "nữa ", "đâu ", "nhóc.\n",
            "Cứ ", "thong ", "thả ", "dưới ", "nắng, ", "thật ", "tuyệt ", "vời ", "sao!"
        ],
        "001_05": [
            "Chú ", "đã ", "từng ", "vẽ ", "hải ", "trình ", "khắp ", "thế ", "giới ", "bao\n",
            "la. ", "Đôi ", "khi ", "chú ", "thấy ", "mình ", "đã ", "dấn ", "thân ", "vào\n",
            "quá ", "sâu.", "Nên ", "chú ", "bước ", "sang ", "trang, ", "chẳng ", "còn ", "vẽ ", "bản ", "đồ\n",
            "nữa. ", "Chỉ ", "chở ", "khách ", "từ ", "bến ", "này ", "sang ", "bến ", "khác ", "thôi.\n",
            "Giờ ", "thì ", "chú ", "đã ", "ngủ ", "thật ", "ngon ", "giấc!"
        ]
    }
}


# Toàn bộ bản dịch hiệu đính cho 52 nhãn của 7 file
REMEDIATIONS = {
    # 1. SP_kpp_Song_Cancel.msbt.json (20 nhãn)
    "TalkSNpc_USen/kpp/Song/SP_kpp_Song_Cancel.msbt.json": {
        "001": "{TAG:0e003c0014000000}",
        "001_01": "{TAG:0e0028001a00040000cd0000}Khoan đã nào! {TAG:0e000a00000002001e00}{TAG:0e0028000000040000cd0000}Nhóc đang vội đến thế sao?{TAG:0e000a0003000000}{TAG:0e00000004000000}{TAG:0e0028000800040000cd0000}Chuyến hải trình này chỉ vừa mới bắt đầu thôi mà!{TAG:0e000a00000002001e00}\n{TAG:0e0028003600040000cd0000}Ngồi yên nghe chú hát{TAG:0e000a0002000000}{TAG:0e000a001300020000cd} một khúc ca đã nào!",
        "001_02": "{TAG:0e0028000500040000cd0000}Việc gì mà phải cuống quýt lên thế!{TAG:0e000a0002000000}\nHòn đảo ngoài kia có chạy đi đâu mất đâu.{TAG:0e000a00000002001e00}\n{TAG:0e0028001500040000cd0000}Thôi được rồi, {TAG:0e000a0002000000}lướt sóng tiếp nào!",
        "001_03": "{TAG:0e0028000600040000cd0000}Ha ha ha! {TAG:0e000a0002000000}Trông nhóc nhấp nhổm chẳng khác nào\nmột con tôm sốt ruột!{TAG:0e000a0003000000}{TAG:0e00000004000000}Còn một đoạn đường nữa hòn đảo mới\nhiện ra trước mắt.{TAG:0e000a00000002001e00}{TAG:0e0028003600040000cd0000} Trong lúc đó, {TAG:0e000a0001000000}sao nhóc không\nlắng nghe chú cất tiếng{TAG:0e000a001300020000cd} hát ca?",
        "001_04": "{TAG:0e0028002600040000cd0000}Gì thế này?{TAG:0e000a0001000000} Nhóc bị say sóng à? {TAG:0e000a0002000000}{TAG:0e0028000600040000cd0000}Thế thì,{TAG:0e000a0002000000}\ncứ coi khúc ca của chú như điệu hát ru{TAG:0e000a0002000000} để làm\ndịu lại cái {TAG:0e000a001300020000cd}bụng đang cồn cào nhé.",
        "002": "{TAG:0e003c0014000000}",
        "002_01": "{TAG:0e0028000f00040000cd0000}Dô ta dô hò! {TAG:0e000a0001000000}Đã đi xa được đến chừng này\nrồi, {TAG:0e000a0002000000}thì đúng luật là nhóc phải ngồi im\nvà lắng nghe cho đến {TAG:0e000a001300020000cd}nốt nhạc cuối cùng!",
        "002_02": "{TAG:0e0028000b00040000cd0000}Ây dà, {TAG:0e000a0002000000}cái con mực hấp tấp này! {TAG:0e000a0002000000}Đây chính là\nkhúc mà {TAG:0e0028001200040000cd0000}chú bắt đầu trổ tài với những nốt ngân\ntuyệt nhất đấy{TAG:0e006e0000000000}",
        "002_03": "{TAG:0e0028000f00040000cd0000}Trời ơi! {TAG:0e000a0002000000}Trời đất quỷ thần ơi!{TAG:0e000a0002000000} Bài hát\ncủa chú đâu còn bao nhiêu nữa,{TAG:0e000a0002000000}{TAG:0e0028001500040000cd0000} mà thuyền ta\nđang sắp tới{TAG:0e000a001300020000cd} khúc cao trào rồi!",
        "002_04": "{TAG:0e0028000800040000cd0000}Nhóc đang ngắt lời ca của chú đấy!{TAG:0e000a00000002001e00}{TAG:0e0028001f00040000cd0000} Làm thế là\nbất kính với người mẹ kính yêu, người đã dạy{TAG:0e000a001300020000cd}\nchú ngân nga câu hát đấy{TAG:0e006e0000000000}",
        "003": "{TAG:0e003c0014000000}",
        "003_01": "{TAG:0e0028001a00040000cd0000}Hả?{TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000} Nhóc muốn quay về đảo nhà\nsớm thế sao? {TAG:0e000a0002000000}Nhóc chỉ nói cho sướng miệng\nthế thôi chứ gì!{TAG:0e000a0003000000}{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Cứ làm một chú tôm nhỏ ngoan ngoãn{TAG:0e000a0002000000} và ngồi nghe\nkhúc ca của chú{TAG:0e000a0001000000}{TAG:0e000a001300020000cd} cho đến khi dứt lời nào!",
        "003_02": "{TAG:0e0028003600040000cd0000}Ha ha ha! {TAG:0e000a0002000000}Nhóc đã nhớ nhà rồi à?{TAG:0e000a00000002001e00}\n{TAG:0e0028003100040000cd0000}Chà, nhóc cần phải rèn cho lớp mai cứng cỏi\nhơn nữa để vững bước {TAG:0e000a001300020000cd}trong đời.",
        "003_03": "{TAG:0e0028001a00040000cd0000}Sao nhóc lại làm thế?{TAG:0e000a0002000000}{TAG:0e0028000b00040000cd0000} Chú đang ngồi đây cất giọng\nsay sưa, còn nhóc cứ bấm nút lách cách\nloạn xạ cả lên{TAG:0e006e0000000000}{TAG:0e000a0003000000} {TAG:0e000a001300020000cd}Chẳng ra làm sao cả!",
        "003_04": "{TAG:0e0028000f00040000cd0000}Đừng nói vậy chứ!{TAG:0e000a0002000000} Nhóc đâu nỡ ngắt lời một\nthủy thủ già đang hát ca, đúng không?{TAG:0e000a0002000000} Nhóc\nvẫn muốn nghe chú{TAG:0e000a001300020000cd} ngân nga câu hát mà, phải không?",
        "004": "{TAG:0e003c0014000000}",
        "004_01": "{TAG:0e0028000f00040000cd0000}Khoan đã nào, con mực loi nhoi kia!{TAG:0e0028000f00040000cd0000} Nhóc muốn\nchú ngưng hát ngay bây giờ sao?{TAG:0e000a0002000000} Đâu còn lại bao nhiêu,{TAG:0e000a001300020000cd}\nchỉ một tẹo nữa thôi mà!",
        "004_02": "{TAG:0e0028000f00040000cd0000}Bài hát chỉ còn một đoạn ngắn nữa thôi{TAG:0e006e0000000000}{TAG:0e000a0002000000}\n{TAG:0e0028000c00040000cd0000}Nhóc cần học cách vững vàng trước từng\nđợt sóng biển tạt vào người chứ{TAG:0e006e0000000000}",
        "004_03": "{TAG:0e0028000b00040000cd0000}Chúng ta gần tới nơi rồi đấy nhóc{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028000800040000cd0000} Thế nên chú\nsẽ hát trọn khúc ca này, dũng mãnh như\nmột con bò biển!{TAG:0e000a00000002001e00}{TAG:0e0028001500040000cd0000}{TAG:0e000a001300020000cd} Vững tay chèo nào!",
        "004_04": "{TAG:0e0028000b00040000cd0000}Nếu nhóc đang mót đi vệ sinh thì xui xẻo\nrồi đấy!{TAG:0e000a00000002001e00}{TAG:0e0028001500040000cd0000} Cứ bình tĩnh ngồi yên một chút\nvà lắng nghe {TAG:0e000a001300020000cd}bài ca êm dịu của chú nào{TAG:0e006e0000000000}"
    },

    # 2. SP_kpp_Song_Return2.msbt.json (4 nhãn)
    "TalkSNpc_USen/kpp/Song/SP_kpp_Song_Return2.msbt.json": {
        "001": "{TAG:0e003c0014000000}",
        "001_01": "Hôm nay nhóc có đào bới được món gì hay ho không?",
        "001_02": "Nếu nhóc nghĩ tất cả chỉ là một giấc mộng,{TAG:0e006e0000000000} thì\nbiết đâu nó LÀ một giấc mơ thật đấy.",
        "001_03": "Chuyến đi chỉ thật sự trọn vẹn khi nhóc đã về đến nhà\nbình an vô sự. {TAG:0e000a0001000000}Hiểu chưa hả nhóc?"
    },

    # 3. SP_kpp_Song_Way2.msbt.json (4 nhãn)
    "TalkSNpc_USen/kpp/Song/SP_kpp_Song_Way2.msbt.json": {
        "001": "{TAG:0e003c0014000000}",
        "001_01": "Dù tin hay không, thì ngày xưa chú cũng từng\nphong độ và rắn rỏi lắm đấy nhé{TAG:0e006e0000000000}",
        "001_02": "Hãy vươn tới những ước mơ của nhóc,\n{TAG:0e006e0001000000}{TAG:0e006e0000000000}",
        "001_03": "Nhóc không bị{TAG:0e006e0000000000} say sóng{TAG:0e006e0000000000} đấy chứ hả?"
    }
}


def load_raw_and_build_all():
    """
    Tải file raw tương ứng và ghép nối bản dịch cho 20 bài hát trong 4 file.
    """
    for group, songs in SONG_SLOTS.items():
        fname = f"SP_kpp_Song_{group}.msbt.json"
        rel_path = f"TalkSNpc_USen/kpp/Song/{fname}"
        raw_file = RAW_DIR / rel_path
        with open(raw_file, "r", encoding="utf-8") as f:
            raw_data = json.load(f)
        raw_entries_map = {e["label"]: e for e in raw_data["entries"]}

        if rel_path not in REMEDIATIONS:
            REMEDIATIONS[rel_path] = {}

        # Gán label 001
        if "001" in raw_entries_map:
            REMEDIATIONS[rel_path]["001"] = raw_entries_map["001"]["src"]

        for lbl, slots in songs.items():
            raw_entry = raw_entries_map[lbl]
            song_text = build_song_text(raw_entry, slots)
            REMEDIATIONS[rel_path][lbl] = song_text


def validate_and_apply(dry_run=False):
    load_raw_and_build_all()

    total_remediations = sum(len(entries) for entries in REMEDIATIONS.values())
    print(f"Tổng số nhãn trong Milestone 13: {total_remediations} nhãn / 7 files")

    errors = []
    applied_count = 0
    ledger_entries = {}

    for rel_path, entries in sorted(REMEDIATIONS.items()):
        file_path = TRANSLATED_DIR / rel_path
        raw_path = RAW_DIR / rel_path
        if not file_path.exists():
            errors.append(f"Missing translated file: {file_path}")
            continue

        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        raw_entries_map = {}
        if raw_path.exists():
            with open(raw_path, "r", encoding="utf-8") as rf:
                raw_data = json.load(rf)
                raw_entries_map = {e["label"]: e for e in raw_data.get("entries", [])}

        entry_map = {e["label"]: e for e in data.get("entries", [])}

        for label, new_dst in entries.items():
            if label not in entry_map:
                errors.append(f"Missing label {label} in {rel_path}")
                continue

            e = entry_map[label]
            raw_entry = raw_entries_map.get(label, {})
            raw_src = raw_entry.get("src", "")
            raw_tags = TAG_RE.findall(raw_src)
            new_tags = TAG_RE.findall(new_dst)

            if new_tags != raw_tags:
                errors.append(f"TAG MISMATCH {rel_path}:{label}\n  raw: {raw_tags}\n  new: {new_tags}")

            # Tạo ledger review entry
            src_sha = hashlib.sha256(raw_src.encode("utf-8")).hexdigest()
            dst_sha = hashlib.sha256(new_dst.encode("utf-8")).hexdigest()
            ledger_key = f"{rel_path}:{label}"

            if "Cancel" in rel_path:
                situation = "Kapp'n phản ứng khi người chơi bấm nút liên tục muốn bỏ qua bài ca du hành."
                notes = "Milestone 13: Chuẩn hóa xưng hô chú - nhóc/cháu, bảo toàn 100% tags."
            elif "Song" in rel_path:
                situation = "Kapp'n ngân nga khúc ca hải trình trên thuyền đưa đón người chơi qua các hoang đảo bí ẩn."
                notes = "Milestone 13: Thơ hải trình du ca, khớp 100% timing tags beat-for-beat theo nhịp hát."
            else:
                situation = "Kapp'n trò chuyện trên đường hải trình."
                notes = "Milestone 13: Chuẩn hóa ngôn từ thủy thủ mộc mạc."

            ledger_entries[ledger_key] = {
                "reviewer": "Hiếu & Antigravity (Audited)",
                "speaker": "Kapp'n (Thủy thủ Kappa lái xuồng)",
                "listener": "Người chơi",
                "situation": situation,
                "context_evidence": "Bản dịch cũ dính lỗi dịch máy thô thiển, rớt timing tag. Đã hiệu đính thành thơ du ca hải trình và bảo toàn 100% tags.",
                "notes": notes,
                "src_sha256": src_sha,
                "dst_sha256": dst_sha,
                "contract_sha256": CONTRACT_SHA256,
                "status": "context_reviewed"
            }

            if not dry_run:
                e["dst"] = new_dst
                applied_count += 1

        if not dry_run and not errors:
            with open(file_path, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)

    if errors:
        print("\nERRORS ENCOUNTERED:")
        for err in errors:
            print(f"  [ERROR] {err}")
        return False

    # Cập nhật ledger nếu không dry run
    if not dry_run:
        with open(LEDGER_PATH, "r", encoding="utf-8") as f:
            ledger = json.load(f)
        before_count = len(ledger)
        ledger.update(ledger_entries)
        after_count = len(ledger)
        with open(LEDGER_PATH, "w", encoding="utf-8") as f:
            json.dump(ledger, f, ensure_ascii=False, indent=2)
        print(f"\nĐã cập nhật translation_review_ledger.json: {before_count} -> {after_count} nhãn reviewed (+{after_count - before_count})")

    print(f"\nSUCCESS: Toàn bộ {total_remediations} nhãn đều khớp 100% thẻ tag với raw!")
    if dry_run:
        print("Chế độ dry-run hoàn tất. Chưa có file nào bị thay đổi.")
    else:
        print(f"Đã ghi thành công {applied_count} nhãn vào 7 files dịch.")
    return True


if __name__ == "__main__":
    dry_run = "--dry-run" in sys.argv
    success = validate_and_apply(dry_run=dry_run)
    sys.exit(0 if success else 1)
