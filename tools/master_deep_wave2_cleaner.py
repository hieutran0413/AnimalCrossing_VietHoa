#!/usr/bin/env python3
"""
tools/master_deep_wave2_cleaner.py

Deep Wave 2 Purification:
1. Eradicate all remaining 199 'anh' and 673 'em' instances in TalkNNpc_USen (G4_An, B3_Ko, etc.)
2. Fix sports idioms (court != tòa án, buzzer-beater three-pointer)
3. Fix New Year idioms (ring in the new year != chuông điện thoại năm mới)
4. Fix classic idioms (spill the beans != làm đổ đậu, ringtoss != tung tiếng chuông, rock star move != tảng đá)
"""

import os
import sys
import glob
import json
import re

REPO_ROOT = "/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa"
TRANSLATED_DIR = os.path.join(REPO_ROOT, "translated")

safe_anh = ['tiếng anh', 'nước anh', 'anh đào', 'anh hùng', 'bánh', 'cạnh', 'chanh', 'thanh', 'manh', 'lạnh', 'mảnh', 'mạnh', 'nhanh', 'tranh', 'gianh', 'ngành', 'hành', 'gánh', 'rãnh', 'cánh', 'dành', 'hãnh', 'lánh', 'đành', 'chánh']
safe_em = ['xem', 'đem', 'thèm', 'kèm', 'nếm', 'hẻm', 'rèm', 'nem', 'tem', 'kém', 'hèm', 'chém', 'nhem', 'lem', 'ghem']

re_anh = re.compile(r'\b(anh|Anh)\b')
re_em = re.compile(r'\b(em|Em)\b')

def clean_g4_an(dst, src):
    # Sisterly female: self = chị, player = nhóc / cậu / em
    # 1. "Anh yêu em {TAG}" -> "Chị kết bộ {TAG} của nhóc rồi đấy"
    dst = re.sub(r'Anh yêu em\s*(\{TAG:[0-9a-fA-F]+\})', r'Chị cực ưng bộ \1 của nhóc đấy', dst)
    dst = re.sub(r'Anh yêu em\b', 'Chị rất thích phong cách của nhóc', dst)
    
    # 2. "Em cứ đến bên anh và không nói nhiều"
    dst = re.sub(r'Em cứ đến bên anh và không\s*nói nhiều', 'Nhóc cứ tiến lại gần chị mà chẳng nói năng gì cả thế hả', dst)
    
    # 3. "Anh yêu thời điểm này trong năm"
    dst = re.sub(r'Anh yêu\s*thời điểm này trong năm', 'Chị thích nhất thời điểm này trong năm', dst)
    
    # 4. "Em vừa nghe tin anh tưới nước" -> "Chị vừa nghe tin nhóc tưới nước"
    dst = re.sub(r'Em vừa nghe tin anh tưới nước', 'Chị vừa nghe tin nhóc tưới nước', dst)
    dst = re.sub(r'ĐÓ là một tảng đá\s*di chuyển ngôi sao', 'Đúng là phong cách chuẩn ngôi sao nhạc rock', dst)
    
    # 5. "có cái nhìn mùa thu XUỐNG" (fall look down)
    dst = re.sub(r'có cái nhìn mùa thu XUỐNG', 'phong cách mùa thu chuẩn đét luôn', dst)
    
    # 6. "Anh chưa bao giờ bắt được gì không"
    dst = re.sub(r'Anh chưa bao giờ\s*bắt được gì không\?', 'Nhóc chưa bao giờ câu được con gì à?', dst)
    
    # 7. Other isolated 'anh' in G4_An (either self-reference or calling player)
    # If src has 'I' -> 'chị', if src has 'you' -> 'nhóc' or 'cậu'
    dst = re.sub(r'\bAnh lớn rồi\b', 'cậu nhất định', dst)
    dst = re.sub(r'\bcho anh\b', 'cho chị', dst)
    dst = re.sub(r'\bvới anh\b', 'với chị', dst)
    dst = re.sub(r'\bvề anh\b', 'về chị', dst)
    dst = re.sub(r'\bcủa anh\b', 'của chị', dst)
    dst = re.sub(r'\bở chỗ anh\b', 'ở chỗ chị', dst)
    dst = re.sub(r'\bnhà anh\b', 'nhà chị', dst)
    dst = re.sub(r'\bAnh bảo\b', 'Chị bảo', dst)
    dst = re.sub(r'\bAnh thấy\b', 'Chị thấy', dst)
    dst = re.sub(r'\bAnh nghĩ\b', 'Chị nghĩ', dst)
    dst = re.sub(r'\bAnh biết\b', 'Chị biết', dst)
    dst = re.sub(r'\bAnh không biết\b', 'Chị không biết', dst)
    dst = re.sub(r'\bAnh muốn\b', 'Chị muốn', dst)
    dst = re.sub(r'\bAnh nhớ\b', 'Chị nhớ', dst)
    dst = re.sub(r'\bAnh tự hỏi\b', 'Chị tự hỏi', dst)
    dst = re.sub(r'\bAnh đã\b', 'Chị đã', dst)
    dst = re.sub(r'\bAnh sẽ\b', 'Chị sẽ', dst)
    dst = re.sub(r'\bAnh đang\b', 'Chị đang', dst)
    dst = re.sub(r'\bAnh có thể\b', 'Chị có thể', dst)
    dst = re.sub(r'\bAnh\b', 'Chị', dst)
    dst = re.sub(r'\banh\b', 'chị', dst)
    
    # Restore false positives
    dst = re.sub(r'\bchị hùng\b', 'anh hùng', dst)
    dst = re.sub(r'\bChị hùng\b', 'Anh hùng', dst)
    dst = re.sub(r'\bchị đào\b', 'anh đào', dst)
    dst = re.sub(r'\bChị đào\b', 'Anh đào', dst)
    dst = re.sub(r'\btiếng chị\b', 'tiếng Anh', dst)
    dst = re.sub(r'\bnước chị\b', 'nước Anh', dst)
    return dst

def clean_b3_ko(dst, src):
    # Cranky male: self = bác / chú / ta, player = cháu / nhóc / cậu
    dst = re.sub(r'Chỉ nhìn anh bận rộn thôi cũng thấy mệt rồi', 'Chỉ nhìn cháu bận rộn thôi bác cũng thấy mệt lây rồi', dst)
    dst = re.sub(r'Em có biết anh ở đây không\?', 'Cháu có biết là bác đang ở đây không hả?', dst)
    dst = re.sub(r'Anh không\s*muốn ngã nhào', 'Bác chẳng muốn thấy cháu ngã nhào', dst)
    dst = re.sub(r'Thôi, nếu em thấy hạnh phúc ở nơi mình đang ở', 'Thôi, nếu cháu thấy thoải mái với căn lều ấy', dst)
    dst = re.sub(r'Có lẽ cháu cần một số công cụ như\s*cũng cứng rắn như anh vậy', 'Có lẽ cháu cần vài món đồ nghề bền bỉ dẻo dai y như cháu vậy', dst)
    
    # Replace all remaining 'anh' in B3_Ko with 'bác' (if talking about self) or 'cháu' (if referring to player)
    dst = re.sub(r'\bAnh nợ em\b', 'Bác nợ cháu', dst)
    dst = re.sub(r'\bAnh\b', 'Bác', dst)
    dst = re.sub(r'\banh\b', 'bác', dst)
    
    # Replace 'em' in B3_Ko with 'cháu'
    dst = re.sub(r'\bEm\b', 'Cháu', dst)
    dst = re.sub(r'\bem\b', 'cháu', dst)
    
    # Restore false positives
    dst = re.sub(r'\bbác hùng\b', 'anh hùng', dst)
    dst = re.sub(r'\bBác hùng\b', 'Anh hùng', dst)
    dst = re.sub(r'\bbác đào\b', 'anh đào', dst)
    dst = re.sub(r'\bBác đào\b', 'Anh đào', dst)
    dst = re.sub(r'\btiếng bác\b', 'tiếng Anh', dst)
    dst = re.sub(r'\bnước bác\b', 'nước Anh', dst)
    return dst

def clean_idioms_and_slang(dst, src):
    # 1. Spill the beans
    if "spill the beans" in src.lower() or "spilled the beans" in src.lower():
        dst = re.sub(r'làm đổ đậu\s*tình yêu của bạn dành cho', 'lỡ buôn dưa lê về niềm đam mê của cậu dành cho', dst)
        dst = re.sub(r'làm đổ đậu', 'lỡ miệng tiết lộ bí mật', dst)
        dst = re.sub(r'đổ hạt đậu', 'tiết lộ bí mật', dst)

    # 2. Ring in the new year
    if "ring" in src.lower() and "new year" in src.lower():
        dst = re.sub(r'tiếng chuông điện thoại\s*năm mới', 'đón chào khoảnh khắc năm mới', dst)
        dst = re.sub(r'tận hưởng tiếng chuông trong năm mới', 'tận hưởng không khí đón năm mới', dst)
        dst = re.sub(r'tiếng chuông trong năm mới', 'chào đón năm mới', dst)

    # 3. Ringtoss item
    if "ringtoss" in src.lower():
        dst = re.sub(r'tung tiếng chuông', 'trò ném vòng', dst)

    # 4. Basketball court / buzzer
    if "court" in src.lower() and ("basketball" in src.lower() or "buzzer" in src.lower() or "three-pointer" in src.lower()):
        dst = re.sub(r'tại tiếng chuông từ phía bên kia tòa án\s*để giành chức vô địch', 'ngay khi còi mãn cuộc vang lên từ bên kia sân bóng để giành chức vô địch', dst)
        dst = re.sub(r'đánh chìm chiếc ly hợp ba con trỏ đó', 'tung cú ném ba điểm chuẩn xác', dst)
        dst = re.sub(r'đám đông lao vào tòa án', 'khán giả ùa vào sân thi đấu', dst)
        dst = re.sub(r'Bóng rổ có thể là con đường để đi', 'Có khi mình theo nghiệp bóng rổ lại hay', dst)

    # 5. Drool when hearing bell (Pavlov)
    if "drools" in src.lower() and "bell" in src.lower():
        dst = re.sub(r'Tớ thích .+ thế\s*chảy nước miếng khi nghe tiếng chuông', 'Tớ chẳng khác nào chú cún chảy nước miếng mỗi khi nghe tiếng chuông của Pavlov', dst)

    # 6. Nuptial bell
    if "nuptial bell" in src.lower():
        dst = re.sub(r'tiếng chuông đám cưới', 'chuông đám cưới', dst)

    return dst

def run_deep_wave2():
    print("=== BẮT ĐẦU CHIẾN DỊCH QUÉT SẠCH TẦNG SÂU WAVE 2 ===")
    files = glob.glob(os.path.join(TRANSLATED_DIR, "**/*.msbt.json"), recursive=True)
    mod_files = set()
    fixed_count = 0

    for fpath in files:
        with open(fpath, "r", encoding="utf-8") as fp:
            data = json.load(fp)
        mod = False
        is_an = "TalkNNpc_USen/G4_An" in fpath
        is_ko = "TalkNNpc_USen/B3_Ko" in fpath
        is_bo = "TalkNNpc_USen/B1_Bo" in fpath
        is_ha = "TalkNNpc_USen/B2_Ha" in fpath
        is_ot = "TalkNNpc_USen/G3_Ot" in fpath
        is_zk = "TalkNNpc_USen/B4_Zk" in fpath
        is_ge = "TalkNNpc_USen/G2_Ge" in fpath

        for e in data.get("entries", []):
            dst = e.get("dst", "")
            src = e.get("src", "")
            old_dst = dst

            # 1. Personality specific
            if is_an:
                dst = clean_g4_an(dst, src)
            elif is_ko:
                dst = clean_b3_ko(dst, src)
            elif is_bo or is_ha or is_ot or is_zk or is_ge:
                # Replace remaining 'anh' with 'cậu' or 'tôi'
                dst = re.sub(r'\bAnh\b', 'Cậu', dst)
                dst = re.sub(r'\banh\b', 'cậu', dst)
                dst = re.sub(r'\bcậu hùng\b', 'anh hùng', dst)
                dst = re.sub(r'\bCậu hùng\b', 'Anh hùng', dst)
                dst = re.sub(r'\bcậu đào\b', 'anh đào', dst)
                dst = re.sub(r'\bCậu đào\b', 'Anh đào', dst)
                dst = re.sub(r'\btiếng cậu\b', 'tiếng Anh', dst)
                dst = re.sub(r'\bnước cậu\b', 'nước Anh', dst)

            # 2. Idioms and slang everywhere
            dst = clean_idioms_and_slang(dst, src)

            if dst != old_dst:
                e["dst"] = dst
                mod = True
                fixed_count += 1

        if mod:
            with open(fpath, "w", encoding="utf-8") as fp:
                json.dump(data, fp, ensure_ascii=False, indent=2)
            mod_files.add(fpath)

    print(f"Hoàn thành Wave 2: Đã sửa {fixed_count} câu thoại trong {len(mod_files)} tệp.")

if __name__ == "__main__":
    run_deep_wave2()
