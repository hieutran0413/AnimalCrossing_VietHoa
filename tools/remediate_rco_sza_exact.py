import json, os, re

def check_tags(src, dst):
    t_src = re.findall(r'\{TAG:[^}]+\}', src)
    t_dst = re.findall(r'\{TAG:[^}]+\}', dst)
    return t_src == t_dst

exact_fixes = {
    ("TalkSNpc_USen/sza/SP_sza_50_IslandEvaluation.msbt.json", "033"):
        "{TAG:0e0028002900040000cd0000}Tôi đã xem qua một số báo cáo\nđề cập đến sự dư thừa {TAG:0e000000030002000100}cây xanh{TAG:0e00000003000200ffff} trên đảo của chúng ta.\n{TAG:0e0028000b00040000cd0000}Rõ ràng là đã có một vài\nsự cố người dân bị lạc trong\nrừng và lo sợ điều tồi tệ nhất{TAG:0e006e0000000000}\n{TAG:0e0028000f00040000cd0000}Như việc bỏ lỡ chương trình\nTV yêu thích chẳng hạn!{TAG:0e00000004000000}{TAG:0e0028003400040000cd0000}Hiện tại,{TAG:0e000a0001000000} tôi cũng yêu quý cây cối nhiều như cậu vậy,\nnhưng nếu cư dân cảm thấy hòn đảo\nbây giờ {TAG:0e000000030002000100}quá um tùm rậm rạp{TAG:0e00000003000200ffff},{TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000} chúng ta cần phải lắng nghe ý kiến của họ.",

    ("TalkSNpc_USen/rco/SP_rco_Spot_WherearenOrder.msbt.json", "003_01"):
        "{TAG:0e0028001400040000cd0000}Xin chào, xin chào!{TAG:0e000a0002000000} Tôi phải thừa nhận là tôi\nthực sự rất mong chờ điều này đấy.{TAG:0e000a0002000000}\n{TAG:0e0028002200040000cd0000}Chúng ta bắt đầu thôi nhỉ, hm?",

    ("TalkSNpc_USen/rco/SP_rco_00_Common.msbt.json", "000_01"):
        "{TAG:0e0028000200040000cd0000}Xin chào, xin chào! Đây là {TAG:0e000000030002000100}quầy\ntư vấn xây dựng{TAG:0e00000003000200ffff}!{TAG:0e000a00000002002800}{TAG:0e0028002600040000cd0000} Tôi có thể giúp gì\ncho cậu nào, hm?",

    ("TalkSNpc_USen/rco/SP_rco_Spot_WherearenMainField.msbt.json", "002_003"):
        "{TAG:0e0028002400040000cd0000}Xin chào, xin chào!{TAG:0e000a0002000000} Thật tuyệt khi được gặp lại\ncậu.{TAG:0e000a0002000000} {TAG:0e0028000600040000cd0000}Đây, món này dành cho cậu nhé!",

    ("TalkSNpc_USen/rco/SP_rco_14_CoordinateNpcHouse.msbt.json", "991"):
        "{TAG:0e0028002200040000cd0000}Xin chào, xin chào!{TAG:0e000a0002000000} Cảm ơn cậu rất nhiều vì\nđã ghé qua, {TAG:0e006e0001000000}.{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Lý do tôi gọi cậu lúc nãy là vì\ntôi có một ý tưởng muốn trao đổi với cậu\nvề chuyện nhà cửa của mọi người trên đảo đấy.",

    ("TalkSNpc_USen/rco/GEvent/SP_rco_GEvent_Countdown.msbt.json", "111"):
        "{TAG:0e0028000200040000cd0000}Xin chào, xin chào!{TAG:0e000a0002000000} Và chào mừng cậu đến với\n{TAG:0e006e0008000000}!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Hôm nay là ngày diễn ra sự kiện\nĐếm Ngược chào năm mới hoành tráng của chúng ta.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Tôi đang bán các món đồ tiệc tùng để làm không khí\nthêm phần sôi động, khi nào rảnh cậu ghé xem qua nhé, hm?",

    ("TalkSNpc_USen/PublicAnnouncement/SP_PublicAnnouncement_01_Sza.msbt.json", "002"):
        "{TAG:0e0028000200040000cd0000}Chào buổi tối mọi người!{TAG:0e000a00000002002800}{TAG:0e0028000000040000cd0000} Tôi lên sóng\nvới bản tin đêm muộn đây!{TAG:0e000a0004000000}{TAG:0e0028002e00040000cd0000} Hy vọng\ntôi có thể hoàn thành tốt bản tin này mà không ngủ gật{TAG:0e006e0000000000}",

    ("TalkSNpc_USen/PublicAnnouncement/SP_PublicAnnouncement_EventStart.msbt.json", "FireworksStart"):
        "{TAG:0e00640008000000}Xin chào, xin chào!{TAG:0e000a00000002001e00} Thông báo nhanh—\n{TAG:0e000000030002000100}lễ hội pháo hoa{TAG:0e000a0001000000}{TAG:0e00000003000200ffff} đã bắt đầu rồi đấy!{TAG:0e000a00080004002c010000}{TAG:0f0064000800}",

    ("TalkSNpc_USen/PublicAnnouncement/SP_PublicAnnouncement_EventStart.msbt.json", "FireworksStart_00"):
        "{TAG:0e00640008000000}Xin chào, xin chào!{TAG:0e000a00000002001e00} Tôi rất mong cậu sẽ tham gia\n{TAG:0e000000030002000100}lễ hội pháo hoa{TAG:0e00000003000200ffff} cùng mọi người nhé. Đang diễn ra\nngay lúc này đấy. Vâng, vâng!{TAG:0e000a00080004002c010000}{TAG:0f0064000800}",

    ("TalkSNpc_USen/PublicAnnouncement/SP_PublicAnnouncement_EventStart.msbt.json", "HalloweenStart"):
        "{TAG:0e00640008000000}Xin chào, xin chào!{TAG:0e000a00000002001e00} Sự kiện {TAG:0e000000030002000100}Halloween{TAG:0e00000003000200ffff} đã\nchính thức bắt đầu rồi nhé. {TAG:0e000a0002000000}Vâng, vâng!{TAG:0f0064000800}{TAG:0e000a0007000400b4000000}",

    ("TalkSNpc_USen/PublicAnnouncement/SP_PublicAnnouncement_EventStart.msbt.json", "HalloweenStart_00"):
        "{TAG:0e00640008000000}Xin chào, xin chào!{TAG:0e000a00000002001e00} Sự kiện {TAG:0e000000030002000100}Halloween{TAG:0e00000003000200ffff} đang\ndiễn ra vô cùng sôi nổi{TAG:0e006e0000000000}và náo nhiệt đấy!{TAG:0f0064000800}{TAG:0e000a0007000400b4000000}",

    ("TalkSNpc_USen/sza/SP_sza_0_common.msbt.json", "000_06"):
        "{TAG:0e0028000700040000cd0000}Chúc Mừng Năm Mới Sinh Nhật\ntới cậu nhé,{TAG:0e000a0001000000} {TAG:0e006e0001000000}!{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Hừm{TAG:0e006e0000000000}{TAG:0e0028001f00040000cd0000}Tôi vừa định chơi chữ một chút,\nnhưng nghe có vẻ không ổn lắm nhỉ?{TAG:0e000a0004000000}\n{TAG:0e0028000b00040000cd0000}Để tôi nói lại nhé{TAG:0e006e0000000000}\n{TAG:0e0028000700040000cd0000}Chúc mừng năm mới, {TAG:0e006e0001000000},{TAG:0e000a0002000000}\n{TAG:0e0028001600040000cd0000}VÀ chúc mừng sinh nhật cậu nữa nhé!{TAG:0e00000004000000}{TAG:0e0028000300040000cd0000}Tôi cảm thấy thật may mắn khi được chia sẻ một phần\ncủa cả hai ngày đặc biệt này cùng cậu.{TAG:0e00000004000000}{TAG:0e0028002000040000cd0000}{TAG:0e000a0002000000}Thực ra,{TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000} sao chúng ta không đặt mục tiêu\nsẽ dành nhiều thời gian bên nhau hơn nữa\ntrong năm tới nhỉ!"
}

applied = 0
for (rel_path, label), new_dst in exact_fixes.items():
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

print(f"Applied {applied} / {len(exact_fixes)} exact fixes in rco/sza/PA.")
