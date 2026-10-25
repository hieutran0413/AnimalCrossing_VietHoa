import json, os, re

def check_tags(src, dst):
    t_src = re.findall(r'\{TAG:[^}]+\}', src)
    t_dst = re.findall(r'\{TAG:[^}]+\}', dst)
    return t_src == t_dst

# Direct fixes for otg
otg_fixes = {
    ("TalkSNpc_USen/otg/SP_otg_03_WherearenTutorials.msbt.json", "201"):
        "{TAG:0e0028002400040000cd0000}Mừng bạn quay lại!{TAG:0e000a00000002002800} {TAG:0e0028002600040000cd0000}Mọi chuyện với vị khách hàng đầu tiên của chúng ta diễn ra thế nào rồi? {TAG:0e000a0002000000}Kể hết cho tôi nghe đi, {TAG:0e006e0001000000}!",

    ("TalkSNpc_USen/otg/SP_otg_10_WherearenEvent_Party.msbt.json", "102"):
        "{TAG:0e0028002200040000cd0000}Mừng bạn quay lại!{TAG:0e000a00000002002800} Cuộc gọi vừa rồi là để hỏi về dịch vụ nhà nghỉ dưỡng của chúng ta đấy.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Người gọi đã nhìn thấy bức ảnh chụp căn nhà do chính bạn thiết kế,{TAG:0e000a0002000000} và họ muốn đặt ngay một căn cho riêng mình! {TAG:0e0028003600040000cd0000}Mấy bức ảnh của bạn đúng là tạo hiệu ứng tích cực ghê gớm luôn!",

    ("TalkSNpc_USen/otg/SP_otg_10_WherearenEvent_Party.msbt.json", "301"):
        "{TAG:0e0028002200040000cd0000}Mừng bạn quay lại!{TAG:0e000a00000002002800} {TAG:0e0028002400040000cd0000}Gửi bạn khoản tiền công {TAG:0e000000030002000100}{TAG:0e005a002c0002000000}{TAG:0e00000003000200ffff} nhé!",

    ("TalkSNpc_USen/otg/SP_otg_04_WherearenEvent.msbt.json", "021"):
        "{TAG:0e0028002200040000cd0000}Mừng bạn quay lại!{TAG:0e000a00000002002800} Mọi chuyện bên đó diễn ra thế nào rồi?",

    ("TalkSNpc_USen/otg/SP_otg_04_WherearenEvent.msbt.json", "051"):
        "{TAG:0e0028000700040000cd0000}Mừng bạn quay lại!{TAG:0e000a0002000000}{TAG:0e0028000600040000cd0000} Tôi đã xem bức ảnh bạn vừa chụp rồi nhé.{TAG:0e000a00000002002800} Bức ảnh đã được tải lên ứng dụng {TAG:0e000000030002000100}Happy Home Network {TAG:0e00000003000200ffff}rồi đấy! {TAG:0e0028003100040000cd0000}Bức ảnh cho tôi thấy rõ bạn muốn làm nổi bật điều gì trong căn nhà nghỉ dưỡng.{TAG:0e00000004000000}{TAG:0e0028000400040000cd0000}Bạn làm xuất sắc lắm!{TAG:0e000a00000002002800}{TAG:0e0028002600040000cd0000} Nhân tiện, việc trao đổi với khách hàng diễn ra suôn sẻ chứ?{TAG:0e000a00000002002800} Có vấn đề gì cần báo lại không?",

    ("TalkSNpc_USen/otg/SP_otg_04_WherearenEvent.msbt.json", "081"):
        "{TAG:0e0028002200040000cd0000}Mừng bạn quay lại!{TAG:0e000a00000002002800} {TAG:0e0028000000040000cd0000}Mọi chuyện thế nào rồi?{TAG:0e000a00000002001e00}{TAG:0e0028002500040000cd0000} Tôi đoán là giờ bạn đã khá quen tay với công việc rồi đúng không?",

    ("TalkSNpc_USen/otg/SP_otg_04_WherearenEvent.msbt.json", "101"):
        "{TAG:0e0028000700040000cd0000}Mừng bạn quay lại!{TAG:0e000a00000002002800} {TAG:0e0028000200040000cd0000}Tôi vừa mải ngắm nghía bức ảnh bạn chụp căn nhà nghỉ dưỡng vừa rồi đấy!",

    ("TalkSNpc_USen/otg/SP_otg_04_WherearenEvent.msbt.json", "121"):
        "{TAG:0e0028002400040000cd0000}Mừng bạn quay lại!{TAG:0e000a00000002002800} Có vẻ mọi chuyện đều diễn ra rất êm đẹp nhỉ!",

    ("TalkSNpc_USen/otg/SP_otg_04_WherearenEvent.msbt.json", "161"):
        "{TAG:0e0028000700040000cd0000}Mừng bạn quay lại!{TAG:0e000a0002000000} Tôi đang đợi bạn đây!{TAG:0e000a00000002002800} Mau vào đây ngồi nghỉ một lát nào!",

    ("TalkSNpc_USen/otg/SP_otg_04_WherearenEvent.msbt.json", "211"):
        "{TAG:0e0028002400040000cd0000}Mừng bạn quay lại!{TAG:0e000a0002000000} Chuyến đi thế nào rồi?",

    ("TalkSNpc_USen/otg/SP_otg_04_WherearenEvent.msbt.json", "261"):
        "{TAG:0e0028000700040000cd0000}Mừng bạn quay lại!{TAG:0e000a00000002002800}{TAG:0e0028000000040000cd0000} Hy vọng bạn đã có một khoảng thời gian thật tuyệt vời ngoài đó!",

    ("TalkSNpc_USen/otg/SP_otg_04_WherearenEvent.msbt.json", "321"):
        "{TAG:0e0028000700040000cd0000}Mừng bạn quay lại!{TAG:0e000a00000002002800} {TAG:0e0028002500040000cd0000}Giờ thì bạn đã hoàn toàn thuần thục công việc rồi nhỉ?",

    ("TalkSNpc_USen/otg/SP_otg_04_WherearenEvent.msbt.json", "621"):
        "{TAG:0e0028002200040000cd0000}Mừng bạn quay lại!{TAG:0e000a00000002002800} {TAG:0e0028002400040000cd0000}Đây là tiền công hôm nay của bạn nhé!",

    ("TalkSNpc_USen/otg/SP_otg_04_WherearenEvent.msbt.json", "631"):
        "{TAG:0e0028002200040000cd0000}Mừng bạn quay lại!{TAG:0e000a00000002002800} {TAG:0e0028002400040000cd0000}Gửi bạn {TAG:0e005a002c0002000000} tiền công xứng đáng cho một công việc tuyệt vời nhé!"
}

otg_applied = 0
for (rel_path, label), new_dst in otg_fixes.items():
    full_path = os.path.join('translated', rel_path)
    with open(full_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    entries = data.get('entries', data) if isinstance(data, dict) else data
    for item in entries:
        if item.get('label') == label:
            src = item.get('src', '')
            if not check_tags(src, new_dst):
                print(f"[TAG MISMATCH] {rel_path}:{label}")
                continue
            item['dst'] = new_dst
            otg_applied += 1
            break
    with open(full_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Applied {otg_applied} / {len(otg_fixes)} fixes in Lottie (otg).")

# Clean skk directory in-place
skk_dir = 'translated/TalkSNpc_USen/skk'
skk_count = 0
for root, dirs, files in os.walk(skk_dir):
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
            # Clean Cockney skunk Kicks
            dst = re.sub(r'Crikey!', 'Ái chà!', dst)
            dst = re.sub(r'Crikey,', 'Ái chà,', dst)
            dst = re.sub(r'crikey\.', 'tiếc thật đấy.', dst)
            dst = re.sub(r'Crikey', 'Ái chà', dst)
            dst = re.sub(r'Tớ e rằng cậu đã rồi đã tải lên các mục\.', 'Tớ e rằng túi đồ của cậu đã chật cứng rồi.', dst)
            dst = re.sub(r'Tại sao không lấy một nhìn xe.*', 'Sao cậu không nghía qua mấy món đồ của tớ xem sao?', dst)
            dst = re.sub(r'Cậu đang vội, cậu à\?', 'Cậu đang vội sao, người anh em?', dst)
            dst = re.sub(r'Tớ nợ cậu, cậu ạ', 'Tớ nợ cậu một ân tình đấy, người anh em', dst)
            dst = re.sub(r'Anh bỏ cuộc r.*', 'Cậu định bỏ cuộc giữa chừng đấy à?', dst)
            dst = re.sub(r'Túi của cậu đầy rồi\.', 'Túi đồ của cậu chật ních rồi đấy.', dst)
            if dst != orig_dst:
                item['dst'] = dst
                modified = True
                skk_count += 1
        if modified:
            with open(p, 'w', encoding='utf-8') as jf:
                json.dump(data, jf, ensure_ascii=False, indent=2)

print(f"Cleaned {skk_count} strings in Kicks (skk).")
