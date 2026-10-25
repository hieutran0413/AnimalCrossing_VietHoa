import os
import json
import re

REPO_DIR = '/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/translated'

def fix_file(filepath, data):
    modified = False
    filename = os.path.basename(filepath)
    entries = data.get('entries', [])

    for e in entries:
        src = e.get('src', '')
        dst = e.get('dst', '')
        original_dst = dst

        # 1. CHARACTER NAMES IN TAGS
        if '{TAG:0e000000030002000300}Flick{TAG:0e00000003000200ffff}' in src:
            dst = re.sub(r'\{TAG:0e000000030002000300\}Vuốt\{TAG:0e00000003000200ffff\}',
                         '{TAG:0e000000030002000300}Flick{TAG:0e00000003000200ffff}', dst)
        if '{TAG:0e000000030002000300}Label{TAG:0e00000003000200ffff}' in src:
            dst = re.sub(r'\{TAG:0e000000030002000300\}Nhãn(?: hiệu)?\{TAG:0e00000003000200ffff\}',
                         '{TAG:0e000000030002000300}Label{TAG:0e00000003000200ffff}', dst)
        if '{TAG:0e000000030002000300}Blathers{TAG:0e00000003000200ffff}' in src:
            dst = re.sub(r'\{TAG:0e000000030002000300\}(?:Phàn nàn|Phớt lờ|Kẻ ba hoa)\{TAG:0e00000003000200ffff\}',
                         '{TAG:0e000000030002000300}Blathers{TAG:0e00000003000200ffff}', dst)
        if '{TAG:0e000000030002000300}Kicks{TAG:0e00000003000200ffff}' in src:
            dst = re.sub(r'\{TAG:0e000000030002000300\}(?:Cú đá|Đá)\{TAG:0e00000003000200ffff\}',
                         '{TAG:0e000000030002000300}Kicks{TAG:0e00000003000200ffff}', dst)
        if '{TAG:0e000000030002000300}Zipper{TAG:0e00000003000200ffff}' in src:
            dst = re.sub(r'\{TAG:0e000000030002000300\}(?:Dây kéo|Dây Kéo)\{TAG:0e00000003000200ffff\}',
                         '{TAG:0e000000030002000300}Zipper{TAG:0e00000003000200ffff}', dst)
        if '{TAG:0e000000030002000300}Copper{TAG:0e00000003000200ffff}' in src:
            dst = re.sub(r'\{TAG:0e000000030002000300\}Đồng\{TAG:0e00000003000200ffff\}',
                         '{TAG:0e000000030002000300}Copper{TAG:0e00000003000200ffff}', dst)
        if '{TAG:0e000000030002000300}Resetti{TAG:0e00000003000200ffff}' in src:
            dst = re.sub(r'\{TAG:0e000000030002000300\}Đặt lại\{TAG:0e00000003000200ffff\}',
                         '{TAG:0e000000030002000300}Resetti{TAG:0e00000003000200ffff}', dst)
        if '{TAG:0e000000030002000300}Brewster{TAG:0e00000003000200ffff}' in src:
            dst = re.sub(r'\{TAG:0e000000030002000300\}Nhà sản xuất bia\{TAG:0e00000003000200ffff\}',
                         '{TAG:0e000000030002000300}Brewster{TAG:0e00000003000200ffff}', dst)
        if '{TAG:0e000000030002000300}Grams{TAG:0e00000003000200ffff}' in src:
            dst = re.sub(r'\{TAG:0e000000030002000300\}Gram\{TAG:0e00000003000200ffff\}',
                         '{TAG:0e000000030002000300}Grams{TAG:0e00000003000200ffff}', dst)

        # K.K. SLIDER MISTRANSLATIONS
        if 'K.K. Slider' in src or 'K.K. SLIDER' in src or 'Mr. Slider' in src:
            dst = re.sub(r'K\.K\.\s*Thanh trượt', 'K.K. Slider', dst)
            dst = re.sub(r'K\.K\.\s*TRƯỢT', 'K.K. SLIDER', dst)
            dst = re.sub(r'K\.K\.\s*Trang phục trượt', 'Trang phục K.K. Slider', dst)
            dst = re.sub(r'K\.K\.\s*Hiển thị thanh trượt', 'Show diễn của K.K. Slider', dst)
            dst = re.sub(r'Ông Trượt', 'Mr. Slider', dst)
            dst = re.sub(r'anh K\.K\.\s*Thanh trượt', 'anh K.K. Slider', dst)

        # 2. BUG-OFF AS TẮT CÔN TRÙNG
        if 'Bug-Off' in src and 'tắt côn trùng' in dst.lower():
            dst = re.sub(r'nhập\s+Tắt côn trùng', 'tham gia Hội thi Bắt sâu', dst, flags=re.I)
            dst = re.sub(r'Tắt côn trùng', 'Hội thi Bắt sâu', dst, flags=re.I)
            dst = re.sub(r'tắt côn trùng', 'Hội thi Bắt sâu', dst, flags=re.I)

        # 3. FISHING TOURNEY & CJ DIALOGUE BLUNDERS
        if 'Fishing Tourney' in src:
            dst = re.sub(r'\{TAG:0e000000030002000100\}Fishing Tourney\{TAG:0e00000003000200ffff\}',
                         '{TAG:0e000000030002000100}Giải Câu Cá{TAG:0e00000003000200ffff}', dst)
            dst = re.sub(r'the\s+\{TAG:0e000000030002000100\}Fishing Tourney\{TAG:0e00000003000200ffff\}',
                         '{TAG:0e000000030002000100}Giải Câu Cá{TAG:0e00000003000200ffff}', dst)
        if 'cuộn phim' in dst and 'reel' in src.lower():
            dst = re.sub(r'chuẩn bị cuộn phim của bạn SẴN SÀNG!', 'chuẩn bị sẵn cần câu máy!', dst)
            dst = re.sub(r'cuộn phim đã sẵn sàng', 'cần câu máy đã sẵn sàng', dst)
            dst = re.sub(r'cuộn phim', 'cần câu máy', dst)
        if 'giải đấu đang BẬT!' in dst or 'giải đấu đang bật' in dst:
            dst = re.sub(r'giải đấu đang BẬT!', 'giải đấu chính thức BẮT ĐẦU!', dst)
            dst = re.sub(r'giải đấu đang bật', 'giải đấu chính thức bắt đầu', dst)
        if 'cá lóc siêu mượt' in dst:
            dst = dst.replace('cá lóc siêu mượt', 'quà lưu niệm chủ đề cá cực chất')

        # 4. KHÓA HỌC BLUNDERS
        if 'khóa học' in dst.lower():
            # of COURSE emphasis
            dst = re.sub(r'của\s+KHÓA HỌC', 'DĨ NHIÊN', dst)
            dst = re.sub(r'CỦA\s*\{TAG:0e000a0001000000\}\s*KHÓA HỌC', 'DĨ NHIÊN', dst)
            dst = re.sub(r'KHÓA HỌC LÀ KHÔNG!', 'DĨ NHIÊN LÀ KHÔNG RỒI!', dst)
            dst = re.sub(r'KHÓA HỌC là\s+(bạn|cậu|tớ|chị|mình|em)', r'Dĩ nhiên là \1', dst)
            dst = re.sub(r'KHÓA HỌC\s+bao gồm', 'dĩ nhiên bao gồm', dst)
            dst = re.sub(r'KHÓA HỌC\s+là đồ giả', 'DĨ NHIÊN là đồ giả', dst)
            # Food course
            if 'main course' in src.lower():
                dst = re.sub(r'khóa học chính', 'món chính', dst, flags=re.I)
            if 'course meal' in src.lower() or 'courses' in src.lower():
                dst = re.sub(r'bốn khóa học', 'bốn món ăn', dst, flags=re.I)
                dst = re.sub(r'ba khóa học', 'ba món ăn', dst, flags=re.I)
                dst = re.sub(r'khóa học', 'món ăn', dst, flags=re.I)
            # Chart course
            if 'chart my own course' in src.lower():
                dst = re.sub(r'lập biểu đồ của tôi\s*khóa học riêng của mình', 'tự định hướng con đường của riêng mình', dst)

        # 5. IDIOMS
        # On the fence
        if "I'm just on the fence..." in src:
            dst = re.sub(r'Mình chỉ ở trên hàng rào\.\.\.', 'Mình vẫn đang phân vân suy nghĩ...', dst)
        # Face the music
        if 'face the music' in src.lower() and 'đối mặt với âm nhạc' in dst:
            dst = re.sub(r'hãy là người đối mặt với âm nhạc\s*dù sao thì', 'dù sao thì cũng nên tự mình gánh chịu hậu quả', dst)
        # Fingers crossed
        if 'fingers crossed' in src.lower() and 'bắt chéo ngón tay' in dst:
            dst = re.sub(r'bắt chéo ngón tay\s*ai đó ngoài kia muốn\s*nó', 'hy vọng là ai đó ngoài kia sẽ muốn mua nó', dst)
        # Eye to eye
        if 'eye to eye' in src.lower() and ('mắt đối mắt' in dst or 'thấy mắt đối mắt' in dst):
            dst = re.sub(r'thấy\s*mắt đối mắt với mọi thứ', 'có chung quan điểm về mọi thứ', dst)
            dst = re.sub(r'thấy\s*mắt đối mắt với côn trùng', 'có chung quan điểm về côn trùng', dst)
        # Hands down
        if 'hands down' in src.lower() and ('bỏ tay xuống' in dst or 'tay xuống' in dst):
            dst = re.sub(r'năm,\s*bỏ tay xuống,', 'năm, không thể bàn cãi,', dst)
            dst = re.sub(r'năm,\s*tay xuống,', 'năm, không thể bàn cãi,', dst)
        # TOTES, TOTAL, TOTALLY
        if 'I TOTES, TOTAL, TOTALLY need to' in src:
            dst = re.sub(r'TÔI TỔNG CỘNG, HOÀN TOÀN cần phải', 'CỰC KỲ, CỰC KỲ quan trọng cần phải', dst)

        # 6. CHEAT DAY & TURKEY DAY IN HA
        if filename == 'HA_FreeC_FurnitureP_Theme.msbt.json' and e['label'] == '027':
            dst = re.sub(r'Thổ Nhĩ Kỳ\s*Ngày', 'Ngày Lễ Tạ Ơn', dst)
            dst = re.sub(r'Ngày cheat tuyệt nhất trong đời\s*năm', 'Ngày xả hơi ăn uống tuyệt nhất trong năm', dst)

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
            if fix_file(path, data):
                with open(path, 'w', encoding='utf-8') as fp:
                    json.dump(data, fp, ensure_ascii=False, indent=2)
                count_files += 1

print(f"Round 4 Deep Audit: fixed blunders in {count_files} files!")
