#!/usr/bin/env python3
"""
tools/master_clean_talksnpc_and_idioms.py

Master Special NPC (TalkSNpc_USen) & Global Idiom Purifier:
1. Fix 'take it off your hands' (lấy ra khỏi tay -> nhận lại giúp bạn / thu nhận lại)
2. Fix 'dock my boat' (thôi thuyền cập bến -> Ối chà chà! / Trời đất ơi!)
3. Fix 'I'm your guy' (em là chàng trai của mình -> cứ để việc đó cho tớ)
4. Purge all romantic / inappropriate 'anh - em' across TalkSNpc_USen:
   - owl (Blathers): tôi - bạn / cậu / nhà thám hiểm (0 anh, 0 em)
   - gul (Gulliver): tôi/ta - bạn / nhóc
   - mnc (Niko): tớ - cậu
   - alw (Wardell): tôi - cậu
   - tak (Lottie): tôi/mình - bạn/cậu
   - rco (Tom Nook): tôi/chúng tôi - cậu
   - sza (Isabelle): tôi/mình - mọi người
5. Sweep all 11 archives for remaining literal idiom blunders
"""

import os
import sys
import glob
import json
import re

REPO_ROOT = "/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa"
TRANSLATED_DIR = os.path.join(REPO_ROOT, "translated")

safe_anh = ['tiếng anh', 'nước anh', 'người anh', 'anh đào', 'anh hùng', 'anh em', 'bánh', 'cạnh', 'chanh', 'thanh', 'manh', 'lạnh', 'mảnh', 'mạnh', 'nhanh', 'tranh', 'gianh', 'ngành', 'hành', 'gánh', 'rãnh', 'cánh', 'dành', 'hãnh', 'lánh', 'đành', 'chánh']
safe_em = ['xem', 'đem', 'thèm', 'kèm', 'nếm', 'hẻm', 'rèm', 'nem', 'tem', 'kém', 'hèm', 'chém', 'nhem', 'lem', 'ghem', 'anh em']

def clean_idioms_global(dst, src):
    # 1. Take it off your hands
    if "off your hands" in src.lower():
        dst = re.sub(r'lấy nó ra khỏi tay bạn', 'nhận lại món đó giúp bạn', dst)
        dst = re.sub(r'lấy những thứ này ra khỏi tay bạn', 'thu nhận lại những món này từ bạn', dst)
        dst = re.sub(r'lấy nó ra khỏi tay cậu', 'thu nhận lại món đó từ bạn', dst)
        dst = re.sub(r'lấy cái đó\s*lén lút phần nhỏ ra khỏi tay', 'nhận lại linh kiện nhỏ bé này từ bạn', dst)
        dst = re.sub(r'lấy chúng\s*lén lút bộ phận nhỏ ra khỏi tay', 'nhận lại những linh kiện nhỏ bé này từ bạn', dst)
        dst = re.sub(r'ra khỏi tay bạn', 'từ bạn', dst)
        dst = re.sub(r'ra khỏi tay', 'từ bạn', dst)

    # 2. Dock my boat! (Gulliver exclamation)
    if "dock my boat" in src.lower():
        dst = re.sub(r'Thôi thuyền của tớ cập bến nhé!', 'Ối chà chà, trời đất ơi!', dst)
        dst = re.sub(r'thuyền của tớ cập bến', 'trời đất ơi', dst)

    # 3. I'm your guy!
    if "i'm your guy" in src.lower():
        dst = re.sub(r'em là chàng trai của mình!', 'cứ để việc đó cho tớ nhé!', dst)
        dst = re.sub(r'tôi là chàng trai của bạn', 'cứ để việc đó cho tôi', dst)

    # 4. In hot water (gặp rắc rối)
    if "in hot water" in src.lower():
        dst = re.sub(r'trong nước nóng', 'gặp rắc rối to', dst)

    # 5. Cold feet (chùn bước)
    if "cold feet" in src.lower():
        dst = re.sub(r'chân lạnh', 'chùn bước', dst)

    # 6. Wild goose chase (công dã tràng / mò kim đáy bể)
    if "wild goose chase" in src.lower():
        dst = re.sub(r'đuổi ngỗng hoang', 'công dã tràng', dst)

    # 7. Hang in there (cố lên / kiên trì nhé)
    if "hang in there" in src.lower():
        dst = re.sub(r'treo ở đó', 'cố gắng kiên trì nhé', dst)

    # 8. Time flies (thời gian trôi nhanh quá)
    if "time flies" in src.lower():
        dst = re.sub(r'thời gian bay', 'thời gian trôi nhanh như tên bắn', dst)

    return dst

def clean_snpc(dst, src, rel):
    # Special NPCs persona harmonization
    # Blathers (owl)
    if "/owl/" in rel:
        dst = re.sub(r'\bGiá như anh có thể\b', 'Giá như tôi có thể', dst)
        dst = re.sub(r'\banh\b', 'tôi', dst)
        dst = re.sub(r'\bAnh\b', 'Tôi', dst)
        dst = re.sub(r'\bem\b', 'cậu', dst)
        dst = re.sub(r'\bEm\b', 'Cậu', dst)

    # Brewster (cfl)
    elif "/cfl/" in rel:
        dst = re.sub(r'\banh\b', 'tôi', dst)
        dst = re.sub(r'\bAnh\b', 'Tôi', dst)
        dst = re.sub(r'\bem\b', 'quý khách', dst)
        dst = re.sub(r'\bEm\b', 'Quý khách', dst)

    # Gulliver (gul)
    elif "/gul/" in rel:
        dst = re.sub(r'\bthủy thủ em\b', 'thủy thủ nhí', dst)
        dst = re.sub(r'\banh\b', 'tôi', dst)
        dst = re.sub(r'\bAnh\b', 'Tôi', dst)
        dst = re.sub(r'\bem\b', 'bạn', dst)
        dst = re.sub(r'\bEm\b', 'Bạn', dst)

    # Niko (mnc) - Happy Home Paradise
    elif "/mnc/" in rel:
        dst = re.sub(r'\bTụi em nhé\?\b', 'Bọn mình đi thôi nhé?', dst)
        dst = re.sub(r'\bEm thích nó!\b', 'Tớ thích lắm!', dst)
        dst = re.sub(r'\bem\b', 'tớ', dst)
        dst = re.sub(r'\bEm\b', 'Tớ', dst)
        dst = re.sub(r'\banh\b', 'cậu', dst)
        dst = re.sub(r'\bAnh\b', 'Cậu', dst)

    # Wardell (alw)
    elif "/alw/" in rel:
        dst = re.sub(r'\bem\b', 'cậu', dst)
        dst = re.sub(r'\bEm\b', 'Cậu', dst)
        dst = re.sub(r'\banh\b', 'tôi', dst)
        dst = re.sub(r'\bAnh\b', 'Tôi', dst)

    # Lottie (tak)
    elif "/tak/" in rel:
        dst = re.sub(r'\bem\b', 'cậu', dst)
        dst = re.sub(r'\bEm\b', 'Cậu', dst)
        dst = re.sub(r'\banh\b', 'mình', dst)
        dst = re.sub(r'\bAnh\b', 'Mình', dst)

    # Restore legitimate words
    dst = re.sub(r'\b(tôi|mình|tớ) hùng\b', 'anh hùng', dst)
    dst = re.sub(r'\b(Tôi|Mình|Tớ) hùng\b', 'Anh hùng', dst)
    dst = re.sub(r'\b(tôi|mình|tớ) đào\b', 'anh đào', dst)
    dst = re.sub(r'\b(Tôi|Mình|Tớ) đào\b', 'Anh đào', dst)
    dst = re.sub(r'\btiếng (tôi|mình|tớ)\b', 'tiếng Anh', dst)
    dst = re.sub(r'\bnước (tôi|mình|tớ)\b', 'nước Anh', dst)
    dst = re.sub(r'\bngười (tôi|mình|tớ)\b', 'người Anh', dst)
    return dst

def run_snpc_and_idiom_sweep():
    print("=== BẮT ĐẦU CHIẾN DỊCH QUÉT SẠCH TALKSNPC & THÀNH NGỮ TOÀN CẦU ===")
    files = glob.glob(os.path.join(TRANSLATED_DIR, "**/*.msbt.json"), recursive=True)
    mod_files = set()
    fixed_count = 0

    for fpath in files:
        rel = os.path.relpath(fpath, TRANSLATED_DIR)
        with open(fpath, "r", encoding="utf-8") as fp:
            data = json.load(fp)
        mod = False
        is_snpc = "TalkSNpc_USen" in fpath

        for e in data.get("entries", []):
            dst = e.get("dst", "")
            src = e.get("src", "")
            old_dst = dst

            # 1. Clean idioms everywhere
            dst = clean_idioms_global(dst, src)

            # 2. Clean TalkSNpc specifically
            if is_snpc:
                dst = clean_snpc(dst, src, rel)

            if dst != old_dst:
                e["dst"] = dst
                mod = True
                fixed_count += 1

        if mod:
            with open(fpath, "w", encoding="utf-8") as fp:
                json.dump(data, fp, ensure_ascii=False, indent=2)
            mod_files.add(fpath)

    print(f"Hoàn thành: Đã sửa {fixed_count} câu thoại trong {len(mod_files)} tệp.")

if __name__ == "__main__":
    run_snpc_and_idiom_sweep()
