import json, os, re

# Process poo directory
poo_dir = 'translated/TalkSNpc_USen/poo'
poo_count = 0
for root, dirs, files in os.walk(poo_dir):
    for f in files:
        if not f.endswith('.msbt.json'): continue
        p = os.path.join(root, f)
        with open(p, 'r', encoding='utf-8') as jf:
            data = json.load(jf)
        entries = data.get('entries', data) if isinstance(data, dict) else data
        modified = False
        for item in entries:
            dst = item.get('dst', '')
            orig_dst = dst
            # Replace romance and MT glitches in Harriet
            dst = re.sub(r'Anh chỉ thích niềm đam mê cháy bỏng mà em đặt ra', 'Chị rất mê nhiệt huyết và niềm đam mê cháy bỏng mà em dồn vào', dst)
            dst = re.sub(r'đang làm việc cho em đấy, em yêu', 'rất hợp với cưng đấy, cưng à', dst)
            dst = re.sub(r'Ôi em yêu!', 'Ôi cưng ơi!', dst)
            dst = re.sub(r'Chào mừng em yêu!', 'Chào mừng cưng nhé!', dst)
            dst = re.sub(r'Tất nhiên rồi em yêu!', 'Tất nhiên rồi cưng ơi!', dst)
            dst = re.sub(r'Nói đi em yêu', 'Này cưng à', dst)
            dst = re.sub(r'hiểu rồi, em yêu', 'hiểu rồi, cưng à', dst)
            dst = re.sub(r'em yêu, nhưng', 'cưng à, nhưng', dst)
            dst = re.sub(r'em yêu, Chị', 'cưng à, chị', dst)
            dst = re.sub(r'nhé em yêu!', 'nhé cưng à!', dst)
            dst = re.sub(r'xem hết đi em yêu!', 'ghé xem hết đi nhé, cưng!', dst)
            dst = re.sub(r'thế nào em yêu\?', 'thế nào hả cưng?', dst)
            dst = re.sub(r'em yêu\.', 'cưng à.', dst)
            dst = re.sub(r'em yêu,', 'cưng à,', dst)
            if dst != orig_dst:
                item['dst'] = dst
                modified = True
                poo_count += 1
        if modified:
            with open(p, 'w', encoding='utf-8') as jf:
                json.dump(data, jf, ensure_ascii=False, indent=2)

print(f"Cleaned {poo_count} strings in Harriet (poo).")

# Process grf directory
grf_dir = 'translated/TalkSNpc_USen/grf'
grf_count = 0
for root, dirs, files in os.walk(grf_dir):
    for f in files:
        if not f.endswith('.msbt.json'): continue
        p = os.path.join(root, f)
        with open(p, 'r', encoding='utf-8') as jf:
            data = json.load(jf)
        entries = data.get('entries', data) if isinstance(data, dict) else data
        modified = False
        for item in entries:
            dst = item.get('dst', '')
            orig_dst = dst
            # Replace Gracie glitches
            dst = re.sub(r'tủ quần áo không cửa ngăn đối với một kẻ trộm cắp thành tích quá mức', 'kho chứa đồ của một tên trộm tham lam', dst)
            dst = re.sub(r'Em biết gì không, em yêu\? Tôi ngưỡng mộ nó\.', 'Cưng biết sao không, cưng ơi? Tôi mê mẩn nó mất rồi.', dst)
            dst = re.sub(r'Anh yêu niềm đam mê của em, em yêu', 'Tôi rất mê niềm đam mê đó của cưng đấy, cưng à', dst)
            dst = re.sub(r'Em vượt qua rồi em yêu!', 'Cưng vượt qua bài kiểm tra rồi đó, cưng à!', dst)
            dst = re.sub(r'Kế hoạch của bạn cho thời gian còn lại là gì ngày của em thế, em yêu\?', 'Kế hoạch cho phần còn lại trong ngày của cưng là gì thế, người đẹp?', dst)
            dst = re.sub(r'Được rồi em yêu, Anh hiểu rồi', 'Được rồi cưng à, tôi hiểu rồi', dst)
            dst = re.sub(r'Cảm ơn em rất nhiều, em yêu\.', 'Cảm ơn cưng rất nhiều nhé, người đẹp.', dst)
            dst = re.sub(r'Anh sẽ đến bên em bất cứ khi nào anh cần bất cứ điều gì khác!', 'Tôi sẽ lại tìm đến cưng bất cứ khi nào cần thêm điều gì nhé!', dst)
            dst = re.sub(r'Em yêu, căn phòng đó', 'Cưng à, căn phòng đó', dst)
            dst = re.sub(r'em yêu', 'cưng à', dst)
            dst = re.sub(r'Anh yêu', 'Tôi mê', dst)
            if dst != orig_dst:
                item['dst'] = dst
                modified = True
                grf_count += 1
        if modified:
            with open(p, 'w', encoding='utf-8') as jf:
                json.dump(data, jf, ensure_ascii=False, indent=2)

print(f"Cleaned {grf_count} strings in Gracie (grf).")
