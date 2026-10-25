#!/usr/bin/env python3
import json
import os
import re
import sys
from collections import Counter

TRANSLATED_DIR = "/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/translated"

stats = Counter()

def clean_bug_mistranslations(dst, src):
    old_dst = dst
    if re.search(r'\bbugs?\b', src, re.I):
        dst = re.sub(r'\bbộ sưu tập\s+((?:\{TAG:[^}]+\}\s*)*)lỗi\b', r'bộ sưu tập \1côn trùng', dst, flags=re.I)
        dst = re.sub(r'\báp phích\s+lỗi\b', 'áp phích côn trùng', dst, flags=re.I)
        dst = re.sub(r'\btriển lãm\s+lỗi\b', 'triển lãm côn trùng', dst, flags=re.I)
        dst = re.sub(r'\bkhu trưng bày\s+lỗi\b', 'khu trưng bày côn trùng', dst, flags=re.I)
        dst = re.sub(r'\bmô hình\s+lỗi\b', 'mô hình côn trùng', dst, flags=re.I)
        dst = re.sub(r'\blồng\s+lỗi\b', 'lồng nhốt bọ', dst, flags=re.I)
        dst = re.sub(r'\blỗi thuốc\b', 'bọ vò viên', dst, flags=re.I)
        dst = re.sub(r'\bchấp nhận\s+lỗi\b', 'tiếp nhận côn trùng', dst, flags=re.I)
        dst = re.sub(r'\bnhận quyên góp\s+lỗi\b', 'nhận quyên góp côn trùng', dst, flags=re.I)
        dst = re.sub(r'\bchào\s+đến\s+lỗi\b', 'chào hỏi mấy chú bọ', dst, flags=re.I)
        dst = re.sub(r'\bnói chuyện với\s+(?:một số\s+)?lỗi\b', 'nói chuyện với mấy chú bọ', dst, flags=re.I)
        dst = re.sub(r'\bmua bất kỳ lỗi nào\b', 'mua lại mọi con bọ', dst, flags=re.I)
        dst = re.sub(r'\bbất kỳ lỗi nào\b', 'bất kỳ con bọ nào', dst, flags=re.I)
        dst = re.sub(r'\bmọi lỗi\b', 'mọi con bọ', dst, flags=re.I)
        dst = re.sub(r'\bbắt\s+lỗi\b', 'bắt sâu bọ', dst, flags=re.I)
        dst = re.sub(r'\bsăn\s+lỗi\b', 'săn bọ', dst, flags=re.I)
        dst = re.sub(r'\bloại\s+lỗi\b', 'loài bọ', dst, flags=re.I)
        dst = re.sub(r'\bnhững\s+lỗi\b', 'những con bọ', dst, flags=re.I)
        dst = re.sub(r'\bcác\s+lỗi\b', 'các loài bọ', dst, flags=re.I)
        dst = re.sub(r'\bnhiều\s+lỗi\b', 'nhiều sâu bọ', dst, flags=re.I)
        dst = re.sub(r'\bvề\s+lỗi\b', 'về sâu bọ', dst, flags=re.I)
        dst = re.sub(r'\blà\s+lỗi\b', 'là một con bọ', dst, flags=re.I)
        dst = re.sub(r'\bcon\s+lỗi\b', 'con bọ', dst, flags=re.I)
        dst = re.sub(r'\bmột\s+lỗi\b', 'một con bọ', dst, flags=re.I)
        dst = re.sub(r'\bcó\s+lỗi\b', 'có sâu bọ', dst, flags=re.I)
        dst = re.sub(r'\bsự hiện diện của rất nhiều lỗi\b', 'sự hiện diện của rất nhiều côn trùng', dst, flags=re.I)
        dst = re.sub(r'\bmặc dù lỗi là nguyên nhân của tôi\b', 'dù côn trùng là nỗi khiếp sợ của tôi', dst, flags=re.I)
        dst = re.sub(r'\bChắc là có lỗi\b', 'Chắc là côn trùng rồi', dst, flags=re.I)
        dst = re.sub(r'hoặc\s+lỗi, tôi cho là', 'hoặc sâu bọ, tôi cho là', dst, flags=re.I)
        dst = re.sub(r'(\{TAG:[^}]+\})lỗi(\{TAG:[^}]+\})', r'\1côn trùng\2', dst, flags=re.I)
        dst = re.sub(r'(?<!xin\s)(?<=[,;.!?:])\s*lỗi\b', ' côn trùng', dst, flags=re.I)
        dst = re.sub(r'(?<!xin\s)\blỗi(?=[,;.!?:])', 'côn trùng', dst, flags=re.I)
        
    return dst, old_dst != dst

def clean_exclamations(dst, src):
    old_dst = dst
    # Why, as exclamation
    if re.search(r'\bWhy,\s+', src):
        dst = re.sub(r'^(\s*(?:\{TAG:[^}]+\}\s*)*)Tại sao,\s*', r'\1Ô kìa, ', dst)
        dst = re.sub(r'([.!?]\s*(?:\{TAG:[^}]+\}\s*)*)Tại sao,\s*', r'\1Ô kìa, ', dst)
        dst = re.sub(r'Tại sao, xin chào', 'Ô kìa, xin chào', dst, flags=re.I)
        dst = re.sub(r'Tại sao, vâng', 'Ồ, vâng', dst, flags=re.I)
        dst = re.sub(r'Tại sao, tất nhiên', 'Ồ, dĩ nhiên', dst, flags=re.I)
        dst = re.sub(r'Tại sao,\s*', 'Chà, ', dst)
    # What on earth
    if re.search(r'\bwhat\s+on\s+earth\b', src, re.I):
        dst = re.sub(r'cái gì trên trái đất', 'cái quái gì thế này', dst, flags=re.I)
        dst = re.sub(r'CÁI GÌ TRÊN TRÁI ĐẤT', 'CÁI QUÁI GÌ THẾ NÀY', dst)
        dst = re.sub(r'trên trái đất', 'trên đời', dst, flags=re.I)
    # Shoot. (exclamation)
    if re.search(r'\bShoot[.,!]', src):
        dst = re.sub(r'^(\s*(?:\{TAG:[^}]+\}\s*)*)Bắn\.\s*', r'\1Tiếc quá! ', dst)
        dst = re.sub(r'([.!?]\s*(?:\{TAG:[^}]+\}\s*)*)Bắn\.\s*', r'\1Tiếc quá! ', dst)
        dst = re.sub(r'\bBắn\.\s*', 'Tiếc quá! ', dst)
    # You bet
    if re.search(r'\bYou bet\b', src, re.I):
        dst = re.sub(r'Bạn cá là mình đấy!', 'Chắc chắn rồi ạ!', dst, flags=re.I)
        dst = re.sub(r'Cháu cá là bác đang say mê!', 'Bác hào hứng quá chừng luôn đấy!', dst, flags=re.I)
        dst = re.sub(r'cậu cá là', 'chắc chắn là', dst, flags=re.I)
        dst = re.sub(r'bạn cá là', 'chắc chắn là', dst, flags=re.I)
    # Let me see / Let's see
    if re.search(r'\blet(?:\'s|\s+me)\s+see\b', src, re.I):
        dst = re.sub(r'Hãy xem nào\.', 'Để xem nào.', dst, flags=re.I)
    # Catch your eye
    if re.search(r'catch(?:es)?\s+your\s+eye', src, re.I):
        dst = re.sub(r'Nếu có gì hay thì hãy cho tụi em biết nhé mắt của mình!\s*(\.\.\.mắt ạ!)', r'Nếu có món nào vừa mắt thì mình cứ bảo với tụi em nhé! ...nhé ạ!', dst)
        dst = re.sub(r'Bộ xương già nào bắt được\s+mắt của cậu', 'Có bộ hóa thạch nào lọt vào mắt xanh của cậu không', dst, flags=re.I)
        dst = re.sub(r'Có phải thứ gì đó của tôi đã bắt được bạn\?', 'Có món đồ nào của tôi lọt vào mắt xanh của bạn không?', dst, flags=re.I)
    # Pull leg
    if re.search(r'pull(?:in\'|ing)\s+(?:me|my|your)\s+leg', src, re.I):
        dst = re.sub(r'Em đang kéo chân chú và chú\s+thót tim', 'Cháu đang trêu chú đấy à', dst, flags=re.I)
        dst = re.sub(r'kéo chân tôi', 'trêu tôi', dst, flags=re.I)
        dst = re.sub(r'kéo chân bạn', 'trêu bạn', dst, flags=re.I)
        dst = re.sub(r'kéo chân tớ', 'trêu tớ', dst, flags=re.I)
        dst = re.sub(r'kéo chân cậu', 'trêu cậu', dst, flags=re.I)
        dst = re.sub(r'kéo chân bác', 'trêu bác', dst, flags=re.I)
        dst = re.sub(r'kéo chân cháu', 'trêu cháu', dst, flags=re.I)
        dst = re.sub(r'kéo chân', 'trêu chọc', dst, flags=re.I)
    if re.search(r'pullin\'\s+my\s+antlers', src, re.I):
        dst = re.sub(r'kéo gạc của tôi à\?', 'trêu tôi đấy à?', dst, flags=re.I)
    return dst, old_dst != dst

def clean_game_terms(dst, src):
    old_dst = dst
    # Vaulting pole
    if re.search(r'\bvaulting\s+pole\b', src, re.I):
        dst = re.sub(r'cột vòm mơ ước', 'sào nhảy mơ ước', dst, flags=re.I)
        dst = re.sub(r'Công thức cực Vaulting', 'Công thức Sào nhảy', dst, flags=re.I)
        dst = re.sub(r'cây cột vòm', 'cây sào nhảy', dst, flags=re.I)
        dst = re.sub(r'cột vòm', 'sào nhảy', dst, flags=re.I)
        dst = re.sub(r'cột nhảy', 'sào nhảy', dst, flags=re.I)
        dst = re.sub(r'mái vòm cột', 'sào nhảy', dst, flags=re.I)
    # DIY recipe vs cooking
    if re.search(r'\bDIY\s+recipes?\b', src, re.I):
        dst = re.sub(r'DIY\s+công thức nấu ăn', 'công thức DIY', dst, flags=re.I)
        dst = re.sub(r'công thức nấu ăn DIY', 'công thức DIY', dst, flags=re.I)
        dst = re.sub(r'công thức nấu ăn', 'công thức DIY', dst, flags=re.I)
    # Fossil
    if re.search(r'\bTHIS\s+FOSSIL\b', src):
        dst = re.sub(r'HÓA ĐÁ', 'HÓA THẠCH', dst)
    # Assess fossils
    if re.search(r'\bassess(?:ed)?\s+fossils?\b', src, re.I):
        dst = re.sub(r'đánh giá đúng hóa thạch', 'giám định hóa thạch', dst, flags=re.I)
        dst = re.sub(r'chính thức đánh giá hóa thạch', 'hóa thạch đã được giám định chính thức', dst, flags=re.I)
        dst = re.sub(r'đúng rồi\s+đánh giá hóa thạch', 'hóa thạch đã qua giám định', dst, flags=re.I)
    # Turnip / Stalk market
    if re.search(r'\bStalk\s+Market\b', src, re.I):
        dst = re.sub(r'thị trường củ cải', 'Chợ Turnip', dst, flags=re.I)
    # Miles / Nook Miles
    if re.search(r'\bNook\s+Miles?\b|\bMiles?\b', src):
        dst = re.sub(r'Chương trình số dặm Nook', 'Chương trình Nook Miles', dst, flags=re.I)
        dst = re.sub(r'Chương trình Dặm Nook', 'Chương trình Nook Miles', dst, flags=re.I)
        dst = re.sub(r'Dặm Nook', 'Nook Miles', dst)
        dst = re.sub(r'dặm Nook', 'Nook Miles', dst)
        dst = re.sub(r'Nook\s+Dặm', 'Nook Miles', dst)
    # Bells
    if re.search(r'\bBells\?', src):
        dst = re.sub(r'Chuông\?', 'Bells?', dst)
    if re.search(r'Withdraw\s+Bells', src, re.I):
        dst = re.sub(r'Rút chuông', 'Rút Bells', dst, flags=re.I)
    return dst, old_dst != dst

def clean_personas(dst, src, rel_path):
    old_dst = dst
    parts = rel_path.split(os.sep)
    personality_dir = parts[1] if len(parts) > 1 else ""
    
    # Cranky Ko
    if "_Ko" in personality_dir:
        dst = re.sub(r'\bAnh nợ em một lần\b', 'Bác nợ nhóc một lần', dst, flags=re.I)
        dst = re.sub(r'\bNói về điều đó\b', 'Nhân tiện thì', dst, flags=re.I)
        dst = re.sub(r'\bCó vẻ như em là gương mặt duy nhất\b', 'Có vẻ như cháu là gương mặt duy nhất', dst, flags=re.I)
        dst = re.sub(r'\bMong em mang theo ô\b', 'Mong cháu mang theo ô', dst, flags=re.I)
        dst = re.sub(r'\bNày anh cậu\b', 'Này nhóc', dst, flags=re.I)
        dst = re.sub(r'\bchào em\b', 'chào nhóc', dst, flags=re.I)
        dst = re.sub(r'\bnhé em\b', 'nhé nhóc', dst, flags=re.I)
        dst = re.sub(r'\bem nhé\b', 'nhóc nhé', dst, flags=re.I)
        dst = re.sub(r'\bcho em\b', 'cho cháu', dst, flags=re.I)
        dst = re.sub(r'\bvới em\b', 'với cháu', dst, flags=re.I)
        dst = re.sub(r'\bcủa em\b', 'của cháu', dst, flags=re.I)
        dst = re.sub(r'\bnày em\b', 'này nhóc', dst, flags=re.I)
        dst = re.sub(r'\bCác em giờ đã giỏi quá rồi\b', 'Lũ nhóc các cháu giờ sướng quá rồi', dst, flags=re.I)

    # Snooty Ot
    elif "_Ot" in personality_dir:
        dst = re.sub(r'\bem có vẻ khỏe nhỉ\b', 'bạn có vẻ khỏe nhỉ', dst, flags=re.I)
        dst = re.sub(r'\bcho em\b', 'cho bạn', dst, flags=re.I)
        dst = re.sub(r'\bvới em\b', 'với bạn', dst, flags=re.I)
        dst = re.sub(r'\bcủa em\b', 'của bạn', dst, flags=re.I)
        dst = re.sub(r'\bem nhé\b', 'bạn nhé', dst, flags=re.I)
        dst = re.sub(r'\bchào em\b', 'chào bạn', dst, flags=re.I)
        dst = re.sub(r'\bnày em\b', 'này bạn', dst, flags=re.I)

    # Friend-tier (Bo, Ha, Ge, Fu)
    elif any(k in personality_dir for k in ["_Bo", "_Ha", "_Ge", "_Fu"]):
        dst = re.sub(r'\bNày anh cậu đi bộ\b', 'Này bạn đồng hành đi dạo', dst, flags=re.I)
        dst = re.sub(r'\bNày anh cậu\b', 'Này cậu bạn', dst, flags=re.I)
        dst = re.sub(r'\bEm có cần anh không\b', 'Cậu có cần tớ giúp gì không', dst, flags=re.I)
        dst = re.sub(r'\blại là em đây\b', 'lại là cậu à', dst, flags=re.I)
        dst = re.sub(r'\bchào anh\b', 'chào cậu', dst, flags=re.I)
        dst = re.sub(r'\bchào em\b', 'chào cậu', dst, flags=re.I)
        dst = re.sub(r'\banh nhé\b', 'cậu nhé', dst, flags=re.I)
        dst = re.sub(r'\bem nhé\b', 'cậu nhé', dst, flags=re.I)
        dst = re.sub(r'\bnhé anh\b', 'nhé cậu', dst, flags=re.I)
        dst = re.sub(r'\bnhé em\b', 'nhé cậu', dst, flags=re.I)
        dst = re.sub(r'\bnày anh\b', 'này cậu', dst, flags=re.I)
        dst = re.sub(r'\bnày em\b', 'này cậu', dst, flags=re.I)
        dst = re.sub(r'\bAnh đã đi cả chặng đường này để gặp em, nhưng em hoàn toàn kiệt sức\b', 'Cậu cất công đến thăm tớ thế này, vậy mà tớ lại kiệt sức mất rồi', dst, flags=re.I)
        dst = re.sub(r'\bEm đang ngủ thiếp đi\b', 'Tớ đang ngủ thiếp đi', dst, flags=re.I)

    return dst, old_dst != dst

def main():
    apply_changes = "--apply" in sys.argv
    print(f"Mode: {'APPLY CHANGES' if apply_changes else 'DRY RUN (preview only)'}")
    
    modified_files = 0
    total_strings_changed = 0

    for root, dirs, files in os.walk(TRANSLATED_DIR):
        for f in files:
            if not f.endswith(".json"): continue
            p = os.path.join(root, f)
            rel_path = os.path.relpath(p, TRANSLATED_DIR)
            with open(p, "r", encoding="utf-8") as fp:
                try: data = json.load(fp)
                except Exception: continue
            
            file_changed = False
            for e in data.get("entries", []):
                dst = e.get("dst", "")
                src = e.get("src", "")
                if not dst: continue
                
                orig = dst
                dst, ch1 = clean_bug_mistranslations(dst, src)
                if ch1: stats["bug_fixes"] += 1
                dst, ch2 = clean_exclamations(dst, src)
                if ch2: stats["exclamation_fixes"] += 1
                dst, ch3 = clean_game_terms(dst, src)
                if ch3: stats["term_fixes"] += 1
                dst, ch4 = clean_personas(dst, src, rel_path)
                if ch4: stats["persona_fixes"] += 1
                
                if dst != orig:
                    e["dst"] = dst
                    file_changed = True
                    total_strings_changed += 1
            
            if file_changed:
                modified_files += 1
                if apply_changes:
                    with open(p, "w", encoding="utf-8") as fp:
                        json.dump(data, fp, ensure_ascii=False, indent=2)

    print(f"\nCompleted! Files modified: {modified_files}")
    print(f"Total strings changed: {total_strings_changed}")
    print("\nDetailed stats:")
    for k, v in stats.items():
        print(f"  {k}: {v}")

if __name__ == "__main__":
    main()
