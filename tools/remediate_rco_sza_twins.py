import json, os, re

def check_tags(src, dst):
    t_src = re.findall(r'\{TAG:[^}]+\}', src)
    t_dst = re.findall(r'\{TAG:[^}]+\}', dst)
    return t_src == t_dst

fixes = {
    ("TalkSNpc_USen/sza/SP_sza_50_IslandEvaluation.msbt.json", "033"):
        "{TAG:0e0028002900040000cd0000}Tôi đã xem qua một số báo cáo đề cập đến sự dư thừa {TAG:0e000000030002000100}cây xanh{TAG:0e00000003000200ffff} trên đảo của chúng ta.{TAG:0e000a0002000000} {TAG:0e0028000b00040000cd0000}Rõ ràng là đã có vài trường hợp người dân bị lạc trong rừng và lo sợ điều tồi tệ nhất{TAG:0e006e0000000000} {TAG:0e0028000f00040000cd0000}Như việc bỏ lỡ chương trình TV yêu thích chẳng hạn!{TAG:0e00000004000000}{TAG:0e0028003400040000cd0000}Hiện tại,{TAG:0e000a0001000000} tôi cũng yêu quý cây cối nhiều như cậu vậy, nhưng nếu cư dân cảm thấy hòn đảo đang {TAG:0e000000030002000100}quá um tùm rậm rạp{TAG:0e00000003000200ffff},{TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000} chúng ta cần phải lắng nghe ý kiến của họ.",

    ("TalkSNpc_USen/sza/SP_sza_50_IslandEvaluation.msbt.json", "803_01"):
        "{TAG:0e0028000000040000cd0000}Tất nhiên là chúng ta không thể bỏ quên {TAG:0e000000030002000100}môi trường tự nhiên{TAG:0e00000003000200ffff} rồi.{TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000} Tôi rất mong được cậu chung tay tạo nên một hòn đảo thật tươi đẹp.",

    ("TalkSNpc_USen/sza/SP_sza_50_IslandEvaluation.msbt.json", "903_03"):
        "{TAG:0e0028003100040000cd0000}{TAG:0e006400090002000bcd}{TAG:0e000000030002000100}\"Tôi rất mong chờ chuyến thăm vào Chủ nhật của mình.{TAG:0e000a0002000000} Khi nào đầu gối của bà Joan đỡ hơn,{TAG:0e000a0001000000} sẽ thật tuyệt nếu đưa bà cùng đi với tôi!\"{TAG:0e00000003000200ffff}{TAG:0f0064000900}",

    ("TalkSNpc_USen/rcm/SP_rcm_Spot_WherearenGarden.msbt.json", "002"):
        "{TAG:0e0028000600040000cd0000}Xin chào, xin chào!{TAG:0e000a00000002002800} Căn nhà nghỉ dưỡng tiến triển đến đâu rồi ạ?{TAG:0e000a0002000000} Đã sẵn sàng chưa vậy ạ?",

    ("TalkSNpc_USen/rcm/SP_rcm_Spot_WherearenGarden.msbt.json", "002_01"):
        "{TAG:0e0028000600040000cd0000}Xin chào, xin chào!{TAG:0e000a00000002002800} Căn nhà nghỉ dưỡng tiến triển đến đâu rồi ạ?{TAG:0e000a0002000000} Đã sẵn sàng chưa vậy ạ?",

    ("TalkSNpc_USen/rcm/SP_rcm_Spot_WherearenGarden.msbt.json", "003_03"):
        "Xin lỗi cậu nhé! {TAG:0e000a0002000000}{TAG:0e0028000b00040000cd0000}Nhưng cháu thấy trong phòng hơi bừa bộn một chút.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Cháu sẽ ở đây cùng anh trai,{TAG:0e000a0002000000} nên rất mong có thêm {TAG:0e0028000600040000cd0000}không gian để hai đứa thoải mái bay nhảy ạ!",

    ("TalkSNpc_USen/rcm/SP_rcm_Spot_WherearenGarden.msbt.json", "101"):
        "{TAG:0e0028002400040000cd0000}Xin chào, xin chào!{TAG:0e000a0002000000} Cháu là {TAG:0e000000030002000300}Timmy{TAG:0e00000003000200ffff} đây ạ!{TAG:0e000a00000002002800} {TAG:0e0028002600040000cd0000}Cháu có thể giúp gì cho cậu không ạ?",

    ("TalkSNpc_USen/rct/SP_rct_Spot_WherearenGarden.msbt.json", "002"):
        "{TAG:0e0028000600040000cd0000}Xin chào, xin chào!{TAG:0e000a00000002002800} Mọi việc tiến triển thế nào rồi ạ?{TAG:0e000a0002000000} ...nào rồi ạ?",

    ("TalkSNpc_USen/rct/SP_rct_Spot_WherearenGarden.msbt.json", "002_01"):
        "{TAG:0e0028000600040000cd0000}Xin chào, xin chào!{TAG:0e000a00000002002800} Mọi việc tiến triển thế nào rồi ạ?{TAG:0e000a0002000000} ...nào rồi ạ?",

    ("TalkSNpc_USen/rct/SP_rct_Spot_WherearenGarden.msbt.json", "101"):
        "{TAG:0e0028002400040000cd0000}Xin chào, xin chào!{TAG:0e000a0002000000} Cháu là {TAG:0e000000030002000300}Tommy{TAG:0e00000003000200ffff} đây ạ!{TAG:0e000a00000002002800} {TAG:0e0028002600040000cd0000}Cậu cần cháu giúp gì không ạ? ...không ạ?",

    ("TalkSNpc_USen/rco/SP_rco_Spot_WherearenOrder.msbt.json", "003_01"):
        "{TAG:0e0028001400040000cd0000}Xin chào, xin chào!{TAG:0e000a0002000000} Tôi phải thừa nhận là tôi thực sự rất mong chờ điều này đấy.",

    ("TalkSNpc_USen/rco/SP_rco_Spot_WherearenOrder.msbt.json", "003_04"):
        "{TAG:0e0028001400040000cd0000}Xin chào, xin chào!{TAG:0e000a0002000000} Có vẻ tôi lại được tin tưởng giao phó cho đôi bàn tay tài hoa của cậu rồi!",

    ("TalkSNpc_USen/rco/SP_rco_00_Common.msbt.json", "000_01"):
        "{TAG:0e0028000200040000cd0000}Xin chào, xin chào! Đây là quầy tư vấn xây dựng và nhà ở tại {TAG:0e000000030002000100}Văn phòng Dân cư{TAG:0e00000003000200ffff}. Cậu cần tôi hỗ trợ việc gì nào?",

    ("TalkSNpc_USen/rco/SP_rco_00_Common.msbt.json", "1101"):
        "{TAG:0e0028002200040000cd0000}Xin chào, xin chào!{TAG:0e000a0002000000} Tôi đoán là cậu không bỏ lỡ bản tin nửa đêm của tôi chứ, vâng, vâng?",

    ("TalkSNpc_USen/rco/SP_rco_Spot_WherearenGarden.msbt.json", "101"):
        "{TAG:0e0028002200040000cd0000}Xin chào, xin chào!{TAG:0e000a0002000000} Cậu cần tôi giúp đỡ việc gì không?",

    ("TalkSNpc_USen/rco/SP_rco_Spot_WherearenMainField.msbt.json", "002_003"):
        "{TAG:0e0028002400040000cd0000}Xin chào, xin chào!{TAG:0e000a0002000000} Thật tuyệt khi được gặp lại cậu.",

    ("TalkSNpc_USen/rco/SP_rco_14_CoordinateNpcHouse.msbt.json", "991"):
        "{TAG:0e0028002200040000cd0000}Xin chào, xin chào!{TAG:0e000a0002000000} Cảm ơn cậu rất nhiều vì đã ghé qua, {TAG:0e006e0001000000}!",

    ("TalkSNpc_USen/rco/GEvent/SP_rco_GEvent_Countdown.msbt.json", "111"):
        "{TAG:0e0028000200040000cd0000}Xin chào, xin chào!{TAG:0e000a0002000000} Và chào mừng cậu đến với {TAG:0e006e0008000000}!",

    ("TalkSNpc_USen/PublicAnnouncement/SP_PublicAnnouncement_01_Sza.msbt.json", "002"):
        "{TAG:0e0028000200040000cd0000}Chào buổi tối mọi người!{TAG:0e000a00000002002800}{TAG:0e0028000000040000cd0000} Đây là bản tin tối nay của chúng ta.",

    ("TalkSNpc_USen/PublicAnnouncement/SP_PublicAnnouncement_EventStart.msbt.json", "FireworksStart"):
        "{TAG:0e00640008000000}Xin chào, xin chào!{TAG:0e000a00000002001e00} Thông báo khẩn— {TAG:0e000000030002000100}Lễ Hội Pháo Hoa{TAG:0e00000003000200ffff} đã chính thức bắt đầu rồi!",

    ("TalkSNpc_USen/PublicAnnouncement/SP_PublicAnnouncement_EventStart.msbt.json", "FireworksStart_00"):
        "{TAG:0e00640008000000}Xin chào, xin chào!{TAG:0e000a00000002001e00} Tôi rất hy vọng cậu sẽ cùng tham gia {TAG:0e000000030002000100}Lễ Hội Pháo Hoa{TAG:0e00000003000200ffff} với mọi người nhé!",

    ("TalkSNpc_USen/PublicAnnouncement/SP_PublicAnnouncement_EventStart.msbt.json", "HalloweenStart"):
        "{TAG:0e00640008000000}Xin chào, xin chào!{TAG:0e000a00000002001e00} {TAG:0e000000030002000100}Lễ Hội Halloween{TAG:0e00000003000200ffff} đã chính thức bắt đầu rồi!",

    ("TalkSNpc_USen/PublicAnnouncement/SP_PublicAnnouncement_EventStart.msbt.json", "HalloweenStart_00"):
        "{TAG:0e00640008000000}Xin chào, xin chào!{TAG:0e000a00000002001e00} {TAG:0e000000030002000100}Lễ Hội Halloween{TAG:0e00000003000200ffff} đã chính thức bắt đầu rồi!",

    ("TalkSNpc_USen/sza/SP_sza_0_common.msbt.json", "000_06"):
        "{TAG:0e0028000700040000cd0000}Chúc mừng sinh nhật và năm mới ngập tràn niềm vui nhé,{TAG:0e000a0001000000} {TAG:0e006e0001000000}!"
}

applied = 0
for (rel_path, label), new_dst in fixes.items():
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
            applied += 1
            break
    with open(full_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Applied {applied} / {len(fixes)} fixes in rco/sza/twins.")

# Clean patronage in PublicAnnouncement
pa_dir = 'translated/TalkSNpc_USen/PublicAnnouncement'
pa_count = 0
for root, dirs, files in os.walk(pa_dir):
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
            dst = re.sub(r'Cảm ơn sự trung thành của mọi người bảo trợ', 'Nhờ sự ủng hộ nhiệt tình của tất cả mọi người', dst)
            if dst != orig_dst:
                item['dst'] = dst
                modified = True
                pa_count += 1
        if modified:
            with open(p, 'w', encoding='utf-8') as jf:
                json.dump(data, jf, ensure_ascii=False, indent=2)

print(f"Cleaned {pa_count} strings in PublicAnnouncement.")
