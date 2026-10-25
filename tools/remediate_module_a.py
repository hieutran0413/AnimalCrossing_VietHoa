import json, os, re

def check_tags(src, dst):
    t_src = re.findall(r'\{TAG:[^}]+\}', src)
    t_dst = re.findall(r'\{TAG:[^}]+\}', dst)
    return t_src == t_dst

fixes = {
    ("String_USen/Outfit/GroupName/STR_OutfitGroupName_Tops.msbt.json", "451"):
        "{TAG:0e00320000000400000103cd}Áo hai dây cổ tim phối sơ mi",
        
    ("TalkObj_USen/OBJ_WherearenMncBox.msbt.json", "101"):
        "Các công thức DIY mới của mình đã xong rồi! Mất bao nhiêu lần thử và sai... chủ yếu là sai... nhưng nhờ có nhiều nguyên liệu nên đã giúp ích rất nhiều!{TAG:0e00000004000000}Tiếp theo, mình nghĩ mình muốn thử làm đồ DIY từ {TAG:0e000000030002000100}{TAG:0e00320000000400000403cd}đá{TAG:0e00000003000200ffff} xem sao. Mình sẽ phải cố gắng gom thật nhiều nguyên liệu mới được.",
        
    ("TalkObj_USen/OBJ_WherearenAmiiboDevice.msbt.json", "308"):
        "Bạn có thể liên hệ với {TAG:0e000000030002000300}Cece{TAG:0e00000003000200ffff} hoặc {TAG:0e000000030002000300}Viché{TAG:0e00000003000200ffff} bằng {TAG:0e000000030002000100}amiibo{TAG:0e00000003000200ffff} này. Bạn muốn liên hệ với ai?",
        
    ("TalkObj_USen/OBJ_Snowman.msbt.json", "011"):
        "Tôi nghĩ sẽ thật xứng đáng nếu chia sẻ một công thức DIY cho một nghệ nhân nặn tuyết tài hoa như bạn đấy. Để xem nào{TAG:0e006e0000000000} Tôi biết rồi! Tôi sẽ chỉ cho bạn cách làm {TAG:0e00320002000000}{TAG:0e007d00000002000000}!{TAG:0e00000004000000}Mở NookPhone của bạn lên kiểm tra nhé!",
        
    ("TalkObj_USen/OBJ_Snowman.msbt.json", "012"):
        "Đó là một công thức DIY để làm {TAG:0e00320002000000}{TAG:0e007d00000002000000} đấy!{TAG:0e000a0002000000} Nhớ kiểm tra điện thoại của bạn sau nhé!",
        
    ("TalkObj_USen/OBJ_Snowman.msbt.json", "107"):
        "Này, để cảm ơn bạn đã nặn ra tôi, tôi muốn chia sẻ cho bạn bí quyết làm một món đồ đặc biệt nhé.{TAG:0e00000004000000}Khoan đã{TAG:0e006e0000000000} Chờ chút nào{TAG:0e006e0000000000} Bạn chưa từng thử làm đồ {TAG:0e000000030002000100}DIY{TAG:0e00000003000200ffff} bao giờ sao? Ý tôi là, ngay cả một lần cũng chưa luôn ấy hả?!{TAG:0e00000004000000}Chà, thế thì căng đấy{TAG:0e006e0000000000}{TAG:0e000a0001000000} Thậm chí nếu tôi có dạy bạn công thức này, bạn cũng chẳng biết phải bắt đầu từ đâu đâu{TAG:0e006e0000000000}{TAG:0e00000004000000}Thế này nhé{TAG:0e006e0000000000}{TAG:0e000a0001000000} Tôi sẽ ghi công thức vào một tấm thiệp bưu điện. Rồi tôi sẽ gửi nó cho bạn sau.{TAG:0e00000004000000}Tôi nghe nói bên {TAG:0e000000030002000100}Văn phòng Dân cư{TAG:0e00000003000200ffff} có mở một {TAG:0e000000030002000100}buổi hướng dẫn DIY{TAG:0e00000003000200ffff} tuyệt vời lắm đấy. Họ sẽ chỉ dạy cho bạn từ A đến Z.{TAG:0e000a0002000000} Hãy mau qua tham gia lớp học đó ngay đi. Sau đó bạn có thể tự tay làm món đồ đặc biệt của tôi nhé!",
        
    ("TalkObj_USen/OBJ_Snowman.msbt.json", "108"):
        "Này, để cảm ơn bạn đã nặn ra tôi, tôi muốn chia sẻ cho bạn bí quyết làm một món đồ đặc biệt nhé.{TAG:0e00000004000000}Khoan đã{TAG:0e006e0000000000} Chờ chút nào{TAG:0e006e0000000000} Bạn chưa từng thử làm đồ {TAG:0e000000030002000100}DIY{TAG:0e00000003000200ffff} bao giờ sao? Ý tôi là, ngay cả một lần cũng chưa luôn ấy hả?!{TAG:0e00000004000000}Chao ôi{TAG:0e006e0000000000}{TAG:0e000a0001000000} Ngay cả sau khi tôi đã cất công gửi công thức làm món đồ đặc biệt cho bạn rồi đấy{TAG:0e006e0000000000}{TAG:0e00000004000000}Tôi nghe nói bên {TAG:0e000000030002000100}Văn phòng Dân cư{TAG:0e00000003000200ffff} có mở một {TAG:0e000000030002000100}buổi hướng dẫn DIY{TAG:0e00000003000200ffff} tuyệt vời lắm đấy. Họ sẽ chỉ dạy cho bạn từ A đến Z.{TAG:0e000a0002000000} Hãy mau qua tham gia lớp học đó ngay đi. Sau đó bạn có thể tự tay làm món đồ đặc biệt của tôi nhé!",
        
    ("TalkObj_USen/OBJ_Snowman.msbt.json", "110"):
        "Này, lắng nghe nhé—để cảm ơn bạn đã nặn ra tôi, tôi muốn chia sẻ cho bạn bí quyết làm một món đồ đặc biệt nhé.{TAG:0e00000004000000}Khoan đã{TAG:0e006e0000000000} Chờ chút nào{TAG:0e006e0000000000} Bạn chưa từng thử làm đồ {TAG:0e000000030002000100}DIY{TAG:0e00000003000200ffff} bao giờ sao? Ý tôi là, ngay cả một lần cũng chưa luôn ấy hả?!{TAG:0e00000004000000}Chà, thế thì căng đấy{TAG:0e006e0000000000}{TAG:0e000a0001000000} Thậm chí nếu tôi có dạy bạn công thức này, bạn cũng chẳng biết phải bắt đầu từ đâu đâu{TAG:0e006e0000000000}{TAG:0e00000004000000}Thế này nhé{TAG:0e006e0000000000}{TAG:0e000a0001000000} Tôi sẽ ghi công thức vào một tấm thiệp bưu điện. Rồi tôi sẽ gửi nó cho bạn sau.{TAG:0e00000004000000}Tôi nghe nói bên {TAG:0e000000030002000100}Văn phòng Dân cư{TAG:0e00000003000200ffff} có mở một {TAG:0e000000030002000100}buổi hướng dẫn DIY{TAG:0e00000003000200ffff} tuyệt vời lắm đấy. Họ sẽ chỉ dạy cho bạn từ A đến Z.{TAG:0e000a0002000000} Hãy mau qua tham gia lớp học đó ngay đi. Sau đó bạn có thể tự tay làm món đồ đặc biệt của tôi nhé!",
        
    ("TalkObj_USen/OBJ_Snowman.msbt.json", "111"):
        "Này, lắng nghe nhé—để cảm ơn bạn đã nặn ra tôi, tôi muốn chia sẻ cho bạn bí quyết làm một món đồ đặc biệt nhé.{TAG:0e00000004000000}Khoan đã{TAG:0e006e0000000000} Chờ chút nào{TAG:0e006e0000000000} Bạn chưa từng thử làm đồ {TAG:0e000000030002000100}DIY{TAG:0e00000003000200ffff} bao giờ sao? Ý tôi là, ngay cả một lần cũng chưa luôn ấy hả?!{TAG:0e00000004000000}Chao ôi{TAG:0e006e0000000000}{TAG:0e000a0001000000} Ngay cả sau khi tôi đã cất công gửi công thức làm món đồ đặc biệt cho bạn rồi đấy{TAG:0e006e0000000000}{TAG:0e00000004000000}Tôi nghe nói bên {TAG:0e000000030002000100}Văn phòng Dân cư{TAG:0e00000003000200ffff} có mở một {TAG:0e000000030002000100}buổi hướng dẫn DIY{TAG:0e00000003000200ffff} tuyệt vời lắm đấy. Họ sẽ chỉ dạy cho bạn từ A đến Z.{TAG:0e000a0002000000} Hãy mau qua tham gia lớp học đó ngay đi. Sau đó bạn có thể tự tay làm món đồ đặc biệt của tôi nhé!",
        
    ("TalkObj_USen/OBJ_Snowman.msbt.json", "112"):
        "Tặng bạn một {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}bông tuyết lớn{TAG:0e00000003000200ffff} để cảm ơn bạn đã hoàn thành xuất sắc tác phẩm người tuyết nhé!",
        
    ("TalkObj_USen/OBJ_Snowman.msbt.json", "201_03"):
        "Thật tốt khi bạn dành chút thời gian trò chuyện cùng người tuyết địa phương khi mùa đông sắp khép lại{TAG:0e006e0000000000}{TAG:0e000a0001000000} Có lẽ đây là lúc tôi nên chia sẻ một chút về cuộc sống của người tuyết. Bạn có muốn nghe không?",
        
    ("TalkObj_USen/OBJ_Snowman.msbt.json", "202_02"):
        "Hãy tưởng tượng một người tuyết tuyệt tác đến mức ngay cả vị khách từ hòn đảo khác cũng không thể kìm lòng mà dừng bước ghé lại trò chuyện cùng anh ấy{TAG:0e006e0000000000}{TAG:0e000a0001000000} Đúng vậy, người tuyết tuyệt tác đó chính là tôi đây!",
        
    ("TalkObj_USen/OBJ_Snowman.msbt.json", "205"):
        "Hôm nay là sinh nhật của tôi đấy. Đúng theo nghĩa đen là tôi mới sinh ra HÔM NAY luôn. Và sự quan tâm của bạn chính là món quà tuyệt vời nhất mà tôi từng nhận được.",
        
    ("TalkObj_USen/OBJ_Snowman.msbt.json", "206"):
        "Bạn biết pizza ngon đến mức nào vào ngày hôm sau sau khi để qua đêm trong tủ lạnh không? Đó chính xác là cảm giác tuyệt vời đang diễn ra ở đây này. Ngày thứ hai là một ngày vô cùng sảng khoái với tôi. Bạn có thể ôm tôi một cái nếu muốn nhé.",
        
    ("TalkObj_USen/OBJ_RcoMachine.msbt.json", "026_02"):
        "{TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}Phiếu đổi Bells{TAG:0e00000003000200ffff} của bạn đã được in ra.{TAG:0e00000004000000}Vui lòng mang phiếu này đến {TAG:0e000000030002000100}Tiệm Nook's Cranny{TAG:0e00000003000200ffff} khi bạn muốn đổi lấy Bells.",
        
    ("TalkObj_USen/OBJ_RcoMachine.msbt.json", "027"):
        "{TAG:0e000000030002000100}Công thức DIY{TAG:0e00000003000200ffff} {TAG:0e000000030002000100}{TAG:0e007d00000002000000}{TAG:0e00000003000200ffff} có giá là {TAG:0e000000030002000100}{TAG:0e005a002800020000cd}{TAG:0e00000003000200ffff}.{TAG:0e00000004000000}Bạn đã sở hữu công thức này rồi. Bạn có chắc chắn muốn dùng Miles để đổi lấy nó không?",
        
    ("TalkObj_USen/OBJ_RcoMachine.msbt.json", "028"):
        "{TAG:0e000000030002000100}Công thức DIY{TAG:0e00000003000200ffff} {TAG:0e000000030002000100}{TAG:0e007d00000002000000}{TAG:0e00000003000200ffff} có giá là {TAG:0e000000030002000100}{TAG:0e005a002800020000cd}{TAG:0e00000003000200ffff}.{TAG:0e000a0002000000} Bạn có muốn dùng Miles để đổi lấy nó không?",
        
    ("TalkObj_USen/OBJ_RcoMachine.msbt.json", "029"):
        "{TAG:0e000000030002000100}Công thức DIY{TAG:0e00000003000200ffff} của bạn đã được xuất ra thành công.",
        
    ("TalkObj_USen/OBJ_RcoMachine.msbt.json", "030"):
        "Cần phải cài đặt một ứng dụng đặc biệt trên NookPhone trước khi bạn có thể đổi lấy {TAG:0e000000030002000100}Công thức DIY{TAG:0e00000003000200ffff}.{TAG:0e00000004000000}Vui lòng tham gia {TAG:0e000000030002000100}buổi hướng dẫn DIY{TAG:0e00000003000200ffff} tại {TAG:0e000000030002000100}Văn phòng Dân cư{TAG:0e00000003000200ffff} để nhận ứng dụng này.",
        
    ("TalkObj_USen/OBJ_RcoMachine.msbt.json", "103_01"):
        "{TAG:0e000000030002000000}Thành thật xin lỗi vì Nook Stop đã tạm ngừng hoạt động cả ngày hôm qua do công trình nâng cấp tại Văn phòng Dân cư.{TAG:0e00000003000200ffff}",
        
    ("TalkObj_USen/OBJ_RcoMachine.msbt.json", "103_02"):
        "{TAG:0e000000030002000000}Chúc Mừng Năm Mới!{TAG:0e00000004000000}Thành thật xin lỗi vì Nook Stop đã tạm ngừng hoạt động cả ngày hôm qua do Văn phòng Dân cư đóng cửa nghỉ lễ.{TAG:0e00000003000200ffff}",
        
    ("TalkObj_USen/OBJ_RcoMachine.msbt.json", "534"):
        "{TAG:0e000000030002000100}Amiibo{TAG:0e00000003000200ffff} này có thể dùng để mời {TAG:0e000000030002000300}Cece{TAG:0e00000003000200ffff} hoặc {TAG:0e000000030002000300}Viché{TAG:0e00000003000200ffff} tới khu cắm trại.{TAG:0e00000004000000}Bạn muốn mời ai nào?",
        
    ("TalkObj_USen/OBJ_Sign.msbt.json", "007"):
        "Khu đất này dành riêng cho Tiệm Nook's Cranny.                            –Công ty Nook Inc.",
        
    ("TalkObj_USen/OBJ_Sign.msbt.json", "009"):
        "Khu đất này dành riêng cho Tiệm May Chị Em Able.                            –Công ty Nook Inc.",
        
    ("TalkObj_USen/OBJ_Sign.msbt.json", "031"):
        "{TAG:0e000000030002000100}Quán cà phê The Roost{TAG:0e00000003000200ffff} Mở cửa 24/7",
        
    ("Dialog_USen/DIALOG_Msg.msbt.json", "5057"):
        "{TAG:0e000000030002000100}Thiết Kế Tùy Chỉnh và Đảo Mộng Chiêm Bao{TAG:0e00000003000200ffff}{TAG:0e00000004000000}Bạn có thể tải lên các thiết kế tùy chỉnh lên Cổng Thiết Kế Tùy Chỉnh trong khi đang ghé thăm một hòn đảo trong giấc mơ.",
        
    ("Dialog_USen/DIALOG_Msg.msbt.json", "5091"):
        "{TAG:0e000000030002000000}Dịch Vụ Cứu Hộ{TAG:0e00000003000200ffff} Hãy sử dụng dịch vụ này trong tình huống khẩn cấp trên đảo (như bị mắc kẹt mà không có lối ra). Đội cứu hộ sẽ đưa bạn trở về nơi an toàn ngay lập tức.",
        
    ("System_USen/Balloon/BLN_Megaphone_SNpc.msbt.json", "skk"):
        "Cậu vừa gọi tớ đấy à?"
}

applied = 0
for (rel_path, label), new_dst in fixes.items():
    full_path = os.path.join('translated', rel_path)
    if not os.path.exists(full_path):
        print(f"File not found: {full_path}")
        continue
    with open(full_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    entries = data.get('entries', data) if isinstance(data, dict) else data
    found = False
    for item in entries:
        if item.get('label') == label:
            src = item.get('src', '')
            if not check_tags(src, new_dst):
                print(f"[ERROR TAG MISMATCH] {rel_path} : {label}")
                print(f"  SRC tags: {re.findall(r'\{TAG:[^}]+\}', src)}")
                print(f"  NEW tags: {re.findall(r'\{TAG:[^}]+\}', new_dst)}")
                continue
            item['dst'] = new_dst
            found = True
            applied += 1
            break
    if found:
        with open(full_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Successfully applied {applied} / {len(fixes)} fixes in Module A.")
