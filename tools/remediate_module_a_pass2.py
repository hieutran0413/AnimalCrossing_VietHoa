import json, os, re

def check_tags(src, dst):
    t_src = re.findall(r'\{TAG:[^}]+\}', src)
    t_dst = re.findall(r'\{TAG:[^}]+\}', dst)
    return t_src == t_dst

fixes = {
    ("TalkObj_USen/OBJ_Snowman.msbt.json", "110"):
        "Này, lắng nghe nhé—để cảm ơn bạn đã nặn ra tôi, tôi muốn chia sẻ bí quyết chế tạo một món đồ đặc biệt.{TAG:0e00000004000000}Khoan{TAG:0e006e0000000000} Chờ đã{TAG:0e006e0000000000} Bạn chưa từng thử làm đồ {TAG:0e000000030002000100}DIY{TAG:0e00000003000200ffff} bao giờ sao? Ý tôi là, chưa từng làm dù chỉ một lần ấy hả?!{TAG:0e00000004000000}Chà, thế thì rắc rối đấy{TAG:0e006e0000000000}{TAG:0e000a0001000000} Ngay cả khi tôi dạy bạn công thức này, bạn cũng chẳng biết bắt đầu từ đâu{TAG:0e006e0000000000}{TAG:0e00000004000000}Tôi nghe nói bên {TAG:0e000000030002000100}Văn phòng Dân cư{TAG:0e00000003000200ffff} có mở một {TAG:0e000000030002000100}buổi hướng dẫn DIY{TAG:0e00000003000200ffff} rất hay đấy. Họ sẽ chỉ dạy cho bạn mọi điều cần biết.{TAG:0e000a0002000000} Hãy mau qua tham gia lớp học đó ngay đi. Rồi bạn sẽ biết cách tự làm đồ {TAG:0e000000030002000100}DIY{TAG:0e00000003000200ffff} thôi!",

    ("TalkObj_USen/OBJ_Snowman.msbt.json", "111"):
        "Này, lắng nghe nhé—để cảm ơn bạn đã nặn ra tôi, tôi muốn chia sẻ bí quyết chế tạo một món đồ đặc biệt.{TAG:0e00000004000000}Khoan{TAG:0e006e0000000000} Chờ đã{TAG:0e006e0000000000} Bạn chưa từng thử làm đồ {TAG:0e000000030002000100}DIY{TAG:0e00000003000200ffff} bao giờ sao? Ý tôi là, chưa từng làm dù chỉ một lần ấy hả?!{TAG:0e00000004000000}Tôi nghe nói bên {TAG:0e000000030002000100}Văn phòng Dân cư{TAG:0e00000003000200ffff} có mở một {TAG:0e000000030002000100}buổi hướng dẫn DIY{TAG:0e00000003000200ffff} rất hay đấy. Mau qua tham gia lớp học đó ngay giúp tôi đi nhé!{TAG:0e000a0001000000} Hãy trở thành chữ {TAG:0e000000030002000100}Y{TAG:0e00000003000200ffff} trong {TAG:0e000000030002000100}DIY{TAG:0e00000003000200ffff} nào!",

    ("TalkObj_USen/OBJ_Snowman.msbt.json", "112"):
        "Tặng bạn một {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}bông tuyết lớn{TAG:0e00000003000200ffff} để cảm ơn bạn đã nặn ra tôi này!{TAG:0e00000004000000}Đây là một vật phẩm cực kỳ hiếm đấy nhé. Bạn sẽ cần đến nó cho công thức DIY đặc biệt của tôi đấy!",

    ("TalkObj_USen/OBJ_Snowman.msbt.json", "201_03"):
        "Thật tốt khi bạn dành chút thời gian trò chuyện cùng người tuyết địa phương khi mùa đông sắp kết thúc{TAG:0e006e0000000000}{TAG:0e00000004000000}Hòn đảo này thật tuyệt vời! Tôi hy vọng mùa đông năm sau lại có ai đó nặn ra tôi ở đây!",

    ("TalkObj_USen/OBJ_Snowman.msbt.json", "202_02"):
        "Hãy tưởng tượng một người tuyết tuyệt tác đến mức ngay cả vị khách từ đảo khác cũng không thể kìm lòng mà dừng bước trò chuyện cùng anh ấy{TAG:0e006e0000000000}{TAG:0e00000004000000}Chà, không cần phải tưởng tượng nữa đâu,{TAG:0e000a0002000000} vì điều đó đang xảy ra ngay lúc này, và người tuyết đó chính là tôi đây!\nCảm ơn bạn đã dừng chân ghé lại nhé!",

    ("TalkObj_USen/OBJ_RcoMachine.msbt.json", "027"):
        "{TAG:0e000000030002000100}{TAG:0e007d00000002000000}{TAG:0e00000003000200ffff} {TAG:0e000000030002000100}Công thức DIY{TAG:0e00000003000200ffff} có giá là {TAG:0e000000030002000100}{TAG:0e005a002800020000cd}{TAG:0e00000003000200ffff}.{TAG:0e00000004000000}Bạn đã sở hữu công thức này rồi. Bạn có chắc chắn muốn dùng Miles để đổi lấy nó không?",

    ("TalkObj_USen/OBJ_RcoMachine.msbt.json", "028"):
        "{TAG:0e000000030002000100}{TAG:0e007d00000002000000}{TAG:0e00000003000200ffff} {TAG:0e000000030002000100}Công thức DIY{TAG:0e00000003000200ffff} có giá là {TAG:0e000000030002000100}{TAG:0e005a002800020000cd}{TAG:0e00000003000200ffff}.{TAG:0e000a0002000000} Bạn có muốn dùng Miles để đổi lấy nó không?",

    ("TalkObj_USen/OBJ_RcoMachine.msbt.json", "030"):
        "Cần phải cài đặt một ứng dụng đặc biệt trên NookPhone trước khi bạn có thể đổi lấy {TAG:0e000000030002000100}Công thức DIY{TAG:0e00000003000200ffff}.{TAG:0e00000004000000}Vui lòng tham gia {TAG:0e000000030002000100}buổi hướng dẫn DIY{TAG:0e00000003000200ffff}\ntại Văn phòng Dân cư để nhận ứng dụng này.",

    ("TalkObj_USen/OBJ_RcoMachine.msbt.json", "534"):
        "Amiibo này có thể dùng để mời\n{TAG:0e000000030002000300}Cece {TAG:0e00000003000200ffff}hoặc{TAG:0e000000030002000300} Viché {TAG:0e00000003000200ffff}tới khu cắm trại.{TAG:0e00000004000000}Bạn muốn mời ai nào?",

    ("Dialog_USen/DIALOG_Msg.msbt.json", "5057"):
        "{TAG:0e000000030002000100}Thiết Kế Tùy Chỉnh và Đảo Mộng Chiêm Bao{TAG:0e00000003000200ffff}{TAG:0e00000004000000}Các thiết kế tùy chỉnh có thể được lưu vào\n{TAG:0e000000030002000100}từng Đảo Mộng Chiêm Bao{TAG:0e00000003000200ffff} riêng biệt so với các thiết kế trên đảo của bạn.{TAG:0e00000004000000}{TAG:0e000000030002000000}Nếu bạn xóa Đảo Mộng Chiêm Bao, các thiết kế đã lưu tại đó cũng sẽ bị xóa theo.{TAG:0e00000003000200ffff}{TAG:0e00000004000000}Nhấn {TAG:0e000000030002000100}\ue0a2{TAG:0e00000003000200ffff} để {TAG:0e000000030002000100}sao chép thiết kế tùy chỉnh sang{TAG:0e00000003000200ffff} từ hòn đảo của bạn.{TAG:0e00000004000000}{TAG:0e000000030002000000}Bạn không thể mang thiết kế từ Đảo Mộng Chiêm Bao về lại hòn đảo quê nhà của mình.{TAG:0e00000003000200ffff}{TAG:0e00000004000000}Hãy thỏa sức thể hiện sự sáng tạo! Nhập những thiết kế yêu thích và trang hoàng Đảo Mộng Chiêm Bao của bạn thật lộng lẫy nhé!{TAG:0e00000004000000}{TAG:0e000000030002000000}Tạo Thiết Kế Trên Đảo Mộng Chiêm Bao{TAG:0e00000003000200ffff}\nQuy tắc Cộng đồng áp dụng cho tất cả các thiết kế tùy chỉnh. Bạn có thể xem chi tiết các quy tắc này trên trang web của Nintendo.{TAG:0e00000004000000}{TAG:0e000000030002000000}Hãy nhớ luôn tôn trọng người khác khi chơi trực tuyến nhé.{TAG:0e00000003000200ffff}",

    ("Dialog_USen/DIALOG_Msg.msbt.json", "5091"):
        "{TAG:0e000000030002000000}Dịch Vụ Cứu Hộ{TAG:0e00000003000200ffff}\nHãy sử dụng dịch vụ này trong tình huống khẩn cấp trên đảo khi đường đi của bạn bị chặn và bạn bị mắc kẹt!{TAG:0e00000004000000}Bạn sẽ được đưa về một địa điểm an toàn như nhà của bạn hoặc Văn phòng Dân cư.\n{TAG:0e000000030002000000}Thông thường bạn sẽ cần Nook Miles để sử dụng dịch vụ này.{TAG:0e00000003000200ffff}"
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
                print(f"[ERROR TAG MISMATCH] {rel_path} : {label}")
                print(f"  SRC: {re.findall(r'\{TAG:[^}]+\}', src)}")
                print(f"  NEW: {re.findall(r'\{TAG:[^}]+\}', new_dst)}")
                continue
            item['dst'] = new_dst
            applied += 1
            break
    with open(full_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Applied {applied} / {len(fixes)} fixes in pass 2.")
