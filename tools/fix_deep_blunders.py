import os
import json
import re

REPO_DIR = '/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/translated'

def fix_content(filepath, data):
    modified = False
    filename = os.path.basename(filepath)
    entries = data.get('entries', [])

    for e in entries:
        src = e.get('src', '')
        dst = e.get('dst', '')
        original_dst = dst

        # 1. FLOWER NAMES: MUMS (Hoa cúc)
        # Fix Caucasian mother / mothers -> hoa cúc
        if re.search(r'\bmums?\b', src, re.I):
            # Plant items, seeds, stems, cushions
            if 'bà mẹ da trắng' in dst.lower() or 'mẹ da trắng' in dst.lower():
                dst = re.sub(r'bà mẹ da trắng|mẹ da trắng', 'hoa cúc trắng', dst, flags=re.I)
            if 'bà mẹ vàng' in dst.lower() or 'mẹ vàng' in dst.lower():
                dst = re.sub(r'bà mẹ vàng|mẹ vàng', 'hoa cúc vàng', dst, flags=re.I)
            if 'bà mẹ đỏ' in dst.lower() or 'mẹ đỏ' in dst.lower():
                dst = re.sub(r'bà mẹ đỏ|mẹ đỏ', 'hoa cúc đỏ', dst, flags=re.I)
            if 'bà mẹ hồng' in dst.lower() or 'mẹ hồng' in dst.lower():
                dst = re.sub(r'bà mẹ hồng|mẹ hồng', 'hoa cúc hồng', dst, flags=re.I)
            if 'bà mẹ tím' in dst.lower() or 'mẹ tím' in dst.lower():
                dst = re.sub(r'bà mẹ tím|mẹ tím', 'hoa cúc tím', dst, flags=re.I)
            if 'bà mẹ xanh' in dst.lower() or 'mẹ xanh' in dst.lower():
                dst = re.sub(r'bà mẹ xanh|mẹ xanh', 'hoa cúc xanh lá', dst, flags=re.I)
            if 'bà mẹ' in dst.lower() and ('hoa' in src.lower() or 'plant' in filepath.lower() or 'ftr' in filepath.lower() or 'flower' in src.lower()):
                dst = re.sub(r'bà mẹ', 'hoa cúc', dst, flags=re.I)
            if 'túi mẹ' in dst.lower():
                dst = re.sub(r'túi mẹ\s+trắng', 'túi hạt hoa cúc trắng', dst, flags=re.I)
                dst = re.sub(r'túi mẹ\s+vàng', 'túi hạt hoa cúc vàng', dst, flags=re.I)
                dst = re.sub(r'túi mẹ\s+đỏ', 'túi hạt hoa cúc đỏ', dst, flags=re.I)
            if 'thân cây mẹ' in dst.lower():
                dst = re.sub(r'thân cây mẹ', 'cành hoa cúc', dst, flags=re.I)
            if 'nụ hoa mẹ' in dst.lower():
                dst = re.sub(r'nụ hoa mẹ', 'nụ hoa cúc', dst, flags=re.I)
            if 'cây mẹ' in dst.lower():
                dst = re.sub(r'cây mẹ\s+vàng', 'cây hoa cúc vàng', dst, flags=re.I)
                dst = re.sub(r'cây mẹ\s+đỏ', 'cây hoa cúc đỏ', dst, flags=re.I)
                dst = re.sub(r'cây mẹ\s+trắng', 'cây hoa cúc trắng', dst, flags=re.I)
            if 'gối mẹ' in dst.lower():
                dst = re.sub(r'gối mẹ', 'gối hoa cúc', dst, flags=re.I)
            if 'đũa mẹ' in dst.lower():
                dst = re.sub(r'đũa mẹ', 'đũa phép hoa cúc', dst, flags=re.I)
            if 'vương miện mẹ' in dst.lower():
                dst = re.sub(r'vương miện mẹ', 'vương miện hoa cúc', dst, flags=re.I)

        # 2. FLOWER NAMES: COSMOS (Hoa cánh bướm)
        if re.search(r'\bcosmos\b', src, re.I):
            dst = re.sub(r'vũ trụ đỏ', 'hoa cánh bướm đỏ', dst, flags=re.I)
            dst = re.sub(r'vũ trụ trắng', 'hoa cánh bướm trắng', dst, flags=re.I)
            dst = re.sub(r'vũ trụ vàng', 'hoa cánh bướm vàng', dst, flags=re.I)
            dst = re.sub(r'vũ trụ cam', 'hoa cánh bướm cam', dst, flags=re.I)
            dst = re.sub(r'vũ trụ hồng', 'hoa cánh bướm hồng', dst, flags=re.I)
            dst = re.sub(r'vũ trụ đen', 'hoa cánh bướm đen', dst, flags=re.I)
            dst = re.sub(r'túi vũ trụ', 'túi hạt hoa cánh bướm', dst, flags=re.I)
            dst = re.sub(r'cây vũ trụ', 'cây hoa cánh bướm', dst, flags=re.I)
            dst = re.sub(r'thân vũ trụ', 'cành hoa cánh bướm', dst, flags=re.I)
            dst = re.sub(r'nụ vũ trụ', 'nụ hoa cánh bướm', dst, flags=re.I)
            dst = re.sub(r'quạt vũ trụ', 'quạt hoa cánh bướm', dst, flags=re.I)
            dst = re.sub(r'vòi hoa sen vũ trụ', 'vòi hoa sen hoa cánh bướm', dst, flags=re.I)
            dst = re.sub(r'vương miện vũ trụ', 'vương miện hoa cánh bướm', dst, flags=re.I)
            dst = re.sub(r'vòng hoa vũ trụ', 'vòng hoa cánh bướm', dst, flags=re.I)
            dst = re.sub(r'đũa phép vũ trụ', 'đũa phép hoa cánh bướm', dst, flags=re.I)
            dst = re.sub(r'đũa vũ trụ', 'đũa phép hoa cánh bướm', dst, flags=re.I)

        # 3. FLOWER NAMES: HYACINTHS (Hoa dạ lan hương)
        if re.search(r'\bhyacinths?\b', src, re.I):
            dst = re.sub(r'vương miện lục bình', 'vương miện hoa dạ lan hương', dst, flags=re.I)
            dst = re.sub(r'đèn lục bình', 'đèn hoa dạ lan hương', dst, flags=re.I)
            dst = re.sub(r'đũa lục bình', 'đũa phép hoa dạ lan hương', dst, flags=re.I)
            dst = re.sub(r'vòng hoa lục bình', 'vòng hoa dạ lan hương', dst, flags=re.I)
            dst = re.sub(r'cây lục bình', 'cây hoa dạ lan hương', dst, flags=re.I)
            dst = re.sub(r'túi lục bình', 'túi hạt hoa dạ lan hương', dst, flags=re.I)
            dst = re.sub(r'lục bình tím', 'hoa dạ lan hương tím', dst, flags=re.I)
            dst = re.sub(r'lục bình đỏ', 'hoa dạ lan hương đỏ', dst, flags=re.I)
            dst = re.sub(r'lục bình trắng', 'hoa dạ lan hương trắng', dst, flags=re.I)
            dst = re.sub(r'lục bình vàng', 'hoa dạ lan hương vàng', dst, flags=re.I)
            dst = re.sub(r'lục bình cam', 'hoa dạ lan hương cam', dst, flags=re.I)
            dst = re.sub(r'lục bình hồng', 'hoa dạ lan hương hồng', dst, flags=re.I)
            dst = re.sub(r'lục bình xanh', 'hoa dạ lan hương xanh', dst, flags=re.I)

        # 4. FLOWER NAMES: WINDFLOWERS (Hoa phong quỳ)
        if re.search(r'\bwindflowers?\b', src, re.I):
            dst = re.sub(r'đũa hoa gió', 'đũa phép hoa phong quỳ', dst, flags=re.I)
            dst = re.sub(r'quạt hoa gió', 'quạt hoa phong quỳ', dst, flags=re.I)
            dst = re.sub(r'vương miện hoa gió', 'vương miện hoa phong quỳ', dst, flags=re.I)
            dst = re.sub(r'vòng hoa gió', 'vòng hoa phong quỳ', dst, flags=re.I)
            dst = re.sub(r'cây hoa gió', 'cây hoa phong quỳ', dst, flags=re.I)
            dst = re.sub(r'túi hoa gió', 'túi hạt hoa phong quỳ', dst, flags=re.I)
            dst = re.sub(r'hoa gió đỏ', 'hoa phong quỳ đỏ', dst, flags=re.I)
            dst = re.sub(r'hoa gió trắng', 'hoa phong quỳ trắng', dst, flags=re.I)
            dst = re.sub(r'hoa gió cam', 'hoa phong quỳ cam', dst, flags=re.I)
            dst = re.sub(r'hoa gió tím', 'hoa phong quỳ tím', dst, flags=re.I)
            dst = re.sub(r'hoa gió hồng', 'hoa phong quỳ hồng', dst, flags=re.I)
            dst = re.sub(r'hoa gió xanh', 'hoa phong quỳ xanh', dst, flags=re.I)

        # 5. TURKEY DAY (Ngày Lễ Tạ Ơn)
        if 'Turkey Day' in src:
            dst = re.sub(r'Ngày Thổ Nhĩ Kỳ', 'Ngày Lễ Tạ Ơn', dst)
            dst = re.sub(r'ngày Thổ Nhĩ Kỳ', 'ngày Lễ Tạ Ơn', dst)
            dst = re.sub(r'Thổ Nhĩ Kỳ gần đây', 'Lễ Tạ Ơn gần đây', dst)
            dst = re.sub(r'Đồ ăn ngày Thổ Nhĩ Kỳ', 'Đồ ăn Ngày Lễ Tạ Ơn', dst)
            dst = re.sub(r'Bức tường ngày Thổ Nhĩ Kỳ', 'Bức tường Ngày Lễ Tạ Ơn', dst)

        # 6. RESETTI & MOLE (Chuột chũi)
        if ('mole' in src.lower() or 'mol' in filepath.lower()) and 'nốt ruồi' in dst:
            dst = re.sub(r'sức mạnh nốt ruồi', 'sức mạnh chuột chũi', dst)
            dst = re.sub(r'ở tuổi nốt ruồi', 'ở tuổi chuột chũi', dst)
            dst = re.sub(r'của một nốt ruồi\s+ý kiến', 'ý kiến của một chú chuột chũi', dst)
            dst = re.sub(r'chăm sóc nốt ruồi dịu dàng', 'chăm sóc ân cần kiểu chuột chũi', dst)
            dst = re.sub(r'nốt ruồi đang nghỉ ngơi', 'chú chuột chũi này đang nghỉ ngơi', dst)
            dst = re.sub(r'ngay cả nốt ruồi cũng cần có không gian', 'ngay cả chuột chũi cũng cần chút không gian', dst)
            dst = re.sub(r'nốt ruồi như tôi', 'chuột chũi như tôi', dst)
            dst = re.sub(r'giống như một nốt ruồi mới', 'như một chú chuột chũi tràn trề sức sống', dst)
            dst = re.sub(r'loại nốt ruồi hiền lành', 'loài chuột chũi điềm đạm', dst)
            dst = re.sub(r'nốt ruồi khỏe mạnh là\s+nốt ruồi hạnh phúc', 'chuột chũi khỏe mạnh là chuột chũi hạnh phúc', dst)
            dst = re.sub(r'nốt ruồi luôn ở dưới lòng đất', 'chuột chũi lúc nào cũng ở dưới lòng đất', dst)
            dst = re.sub(r'kiểu người ngồi đối diện\s+nốt ruồi', 'kiểu chuột chũi thích ngồi quầy bar', dst)
            dst = re.sub(r'nốt ruồi', 'chuột chũi', dst)

        # 7. FURNITURE: STOOL -> PHÂN -> GHẾ ĐẨU
        if re.search(r'\bstool\b', src, re.I):
            if 'phân vỏ' in dst:
                dst = dst.replace('phân vỏ', 'ghế đẩu vỏ sò')
            if 'phân thấp nhão' in dst:
                dst = dst.replace('phân thấp nhão', 'ghế đẩu nấm lùn')
            if 'phân lá' in dst:
                dst = dst.replace('phân lá', 'ghế đẩu hình lá')
            dst = re.sub(r'\bphân\b', 'ghế đẩu', dst)

        # 8. ANALOG SCALE
        if 'analog kitchen scale' in src:
            dst = re.sub(r'cân nhà bếp tương tự', 'cân nhà bếp đồng hồ kim', dst)

        # 9. FABRIC CRANE -> CHIM HẠC
        if 'crane' in src.lower() and 'cần cẩu' in dst.lower():
            dst = re.sub(r'cần cẩu', 'Chim hạc', dst, flags=re.I)

        # 10. CARD SUITS IN STR_Common.msbt.json
        if filename == 'STR_Common.msbt.json':
            if e['label'] == '980_00' and 'heart' in src.lower():
                dst = re.sub(r'trái tim', 'Cơ', dst, flags=re.I)
            elif e['label'] == '980_01' and 'diamond' in src.lower():
                dst = re.sub(r'kim cương', 'Rô', dst, flags=re.I)
            elif e['label'] == '980_02' and 'spade' in src.lower():
                dst = re.sub(r'xẻng', 'Bích', dst, flags=re.I)
            elif e['label'] == '980_03' and 'club' in src.lower():
                dst = re.sub(r'câu lạc bộ', 'Tép', dst, flags=re.I)

        # 11. WALLPAPERS
        if filename == 'STR_ItemName_50_RoomWall.msbt.json':
            if 'club wall' in src.lower():
                dst = re.sub(r'tường câu lạc bộ', 'tường vũ trường', dst, flags=re.I)
            if 'concession-stand wall' in src.lower():
                dst = re.sub(r'tường khu nhượng quyền', 'tường quầy đồ ăn vặt', dst, flags=re.I)
            if 'Paradise Planning wall' in src.lower():
                dst = re.sub(r'Tường quy hoạch thiên đường', 'Tường Paradise Planning', dst, flags=re.I)

        # 12. FOSSILS
        if filename == 'STR_ItemName_34_Fossil.msbt.json':
            if 'brachio chest' in src.lower():
                dst = re.sub(r'cơ ngực', 'thân khủng long Brachiosaurus', dst, flags=re.I)

        # 13. SEA BASS BLUNDERS
        if 'sea bass' in src.lower() and 'biển âm trầm' in dst.lower():
            dst = re.sub(r'biển âm trầm', 'cá vược biển', dst, flags=re.I)

        # 14. SLANG SICK -> BỆNH HOẠN
        if 'bệnh hoạn' in dst.lower():
            if 'sick catchphrase' in src.lower():
                dst = re.sub(r'câu khẩu hiệu bệnh hoạn', 'câu cửa miệng cực chất', dst, flags=re.I)
            if 'sick drum and bass beats' in src.lower():
                dst = re.sub(r'nhịp trống và âm trầm bệnh hoạn', 'nhịp trống và tiếng bass cực bốc', dst, flags=re.I)
            if 'sick gains' in src.lower():
                dst = re.sub(r'lợi ích bệnh hoạn của tớ', 'cơ bắp đỉnh cao của tớ', dst, flags=re.I)
                dst = re.sub(r'cướp đi lợi nhuận của tớ', 'cướp đi cơ bắp của tớ', dst, flags=re.I)
            if 'sick handstand' in src.lower():
                dst = re.sub(r'trồng cây chuối một cách bệnh hoạn và nhận được\s*văn hóa ồ ạt!', 'trồng cây chuối siêu đỉnh để nâng tầm thẩm mỹ!', dst, flags=re.I)
            if 'morbidly fascinated' in src.lower():
                dst = re.sub(r'mê mẩn một cách bệnh hoạn', 'mê mẩn đến kỳ lạ', dst, flags=re.I)

        # 15. IDIOMS
        if 'SP_seo_word.msbt.json' in filename and '035' in e['label']:
            if 'khoai tây văng' in dst.lower():
                dst = re.sub(r'Làm một củ khoai tây văng cũng được', 'Làm một kẻ lười biếng nằm dài trên sofa cũng được', dst)
        if 'AN_Conv_KO.msbt.json' in filename and '024' in e['label']:
            if 'giật dây chuyền của' in dst.lower():
                dst = re.sub(r'giật dây chuyền của chị', 'trêu chọc chị', dst)
        if 'SP_owl_Comment_Fish.msbt.json' in filename and 'rule of thumb' in src.lower():
            if 'quy tắc ngón tay cái' in dst.lower():
                dst = re.sub(r'quy tắc ngón tay cái', 'theo kinh nghiệm thường thấy', dst)
        if 'SP_PublicAnnouncement_01_Sza.msbt.json' in filename and 'bids a fond farewell' in src:
            if 'đặt giá thầu' in dst.lower():
                dst = re.sub(r'đặt giá thầu\s*tạm biệt', 'gửi lời chào tạm biệt thân thương đến', dst)
        if 'SP_kpp_Song_Cancel.msbt.json' in filename and '002_04' in e['label']:
            if 'xúc phạm con mẹ ơi' in dst.lower():
                dst = re.sub(r'xúc phạm con mẹ ơi người dạy', 'xúc phạm đến người mẹ kính yêu đã dạy', dst)
        if 'SP_kpp_Song_Return1.msbt.json' in filename and '001_04' in e['label']:
            if 'Me mẹ top sec ret re ci pe' in dst:
                dst = re.sub(r'Me mẹ top sec ret re ci pe', 'Công thức bí mật của mẹ chú', dst)

        # 16. EVENT NAMES IN STR_EventName.msbt.json
        if filename == 'STR_EventName.msbt.json':
            if e['label'] == 'GyurouSyokujyo':
                dst = 'Lễ Thất Tịch (Ngưu Lang Chức Nữ)'
            elif e['label'] == 'RegionCheeseFestival':
                dst = 'Lễ hội Lăn Phô Mai'
            elif e['label'] in ('RegionBigGame', 'RegionBigGame2'):
                dst = 'Lễ hội Trận Chung Kết Siêu Cúp'
            elif e['label'] == 'DayOfTheDead':
                dst = 'Lễ hội Người đã khuất (Día de los Muertos)'
            elif e['label'] == 'RegionParisFestival':
                dst = 'Ngày Quốc khánh Pháp (14 tháng 7)'

        # 17. SUBWIN PLANT
        if filename == 'CmnSubWin.msbt.json':
            if src == 'Plant 1' and dst == 'Nhà máy 1':
                dst = 'Cây trồng 1'

        if dst != original_dst:
            e['dst'] = dst
            modified = True

    return modified

count_files = 0
for root, dirs, files in os.walk(REPO_DIR):
    for f in sorted(files):
        if f.endswith('.json'):
            path = os.path.join(root, f)
            with open(path, 'r', encoding='utf-8') as fp:
                data = json.load(fp)
            if fix_content(path, data):
                with open(path, 'w', encoding='utf-8') as fp:
                    json.dump(data, fp, ensure_ascii=False, indent=2)
                count_files += 1

print(f"Successfully processed and fixed blunders in {count_files} files!")
