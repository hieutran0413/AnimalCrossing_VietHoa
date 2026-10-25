#!/usr/bin/env python3
import json, re

EXACT = {
    ('translated/TalkSNpc_USen/rco/SP_rco_16_TradeBoxTutorial.msbt.json', '009'): (
        "{TAG:0e0028000300040000cd0000}Cảm ơn cậu!{TAG:0e000a00000002002800} Vâng, vâng!{TAG:0e000a0001000000} "
        "Tôi biết mình luôn có thể trông cậy vào cậu mà, {TAG:0e006e0001000000}!{TAG:0e00000004000000}"
        "{TAG:0e0028002500040000cd0000}Vậy để tôi giải thích ngắn gọn cách thức hoạt động nhé."
    ),
    ('translated/TalkSNpc_USen/rco/SP_rco_20_PhoneCall.msbt.json', '103_01'): (
        "{TAG:0e00640005000000}Tôi biết cuộc gọi này có vẻ hơi bất ngờ vì chúng ta vừa mới gặp mặt nhau trực tiếp "
        "cách đây một lát.{TAG:0e00000004000000}Vâng, vâng!{TAG:0e000a0001000000} Tôi vừa nhớ ra một ứng dụng mà tôi "
        "nghĩ cậu nhất định nên có!{TAG:0f0064000500}"
    ),
    ('translated/TalkSNpc_USen/rco/SP_rco_20_PhoneCall.msbt.json', '151'): (
        "Ồ!{TAG:0e000000030002000300}{TAG:0e000a0002000000} Tom Nook {TAG:0e00000003000200ffff}vừa gửi cho mình "
        "một ứng dụng mới!{TAG:0e000a00000002002800}\nĐể xem chú ấy nói gì về nó nhé{TAG:0e006e0000000000}"
    ),
    ('translated/TalkSNpc_USen/rco/SP_rco_20_PhoneCall.msbt.json', '403'): (
        "{TAG:0e00640005000000}Cậu có bận không?{TAG:0e000a0002000000} Ở đây có một vị khách mà tôi rất muốn giới thiệu "
        "với cậu.{TAG:0e00000004000000}Xin lỗi vì đã làm phiền ngày của cậu,{TAG:0e000a0001000000} nhưng cậu có thể vui lòng "
        "đến {TAG:0e000000030002000100}sân bay{TAG:0e00000003000200ffff} để gặp cô ấy được không?{TAG:0f0064000500}"
    ),
    ('translated/TalkSNpc_USen/rco/SP_rco_20_PhoneCall.msbt.json', '504'): (
        "{TAG:0e00640005000000}Tôi vừa cúp máy với {TAG:0e000000030002000300}Lottie{TAG:0e00000003000200ffff}.{TAG:0e00000004000000}"
        "Nghe nói đại nhạc hội do {TAG:0e000000030002000100}Paradise Planning{TAG:0e00000003000200ffff} tài trợ đã diễn ra "
        "vô cùng tốt đẹp không gặp chút trở ngại nào, hm?{TAG:0e00000004000000}Tôi rất mừng cho mọi người bên đó.{TAG:0e000a0002000000} "
        "Dĩ nhiên rồi, tôi đã luôn hết lòng ủng hộ tất cả các cậu trong suốt thời gian qua!{TAG:0e000a0001000000} Vâng, vâng!"
        "{TAG:0e00000004000000}Ồ, và cô ấy cũng nói rằng cá nhân cậu,{TAG:0e000a0002000000} đặc biệt,{TAG:0e000a0002000000} "
        "đóng vai trò vô giá trong việc đưa sự kiện này khởi động thành công.{TAG:0e000a0002000000} Làm tốt lắm!{TAG:0f0064000500}"
    ),
    ('translated/TalkSNpc_USen/rco/SP_rco_04_DonationReward.msbt.json', '014_01'): (
        "{TAG:0e0028001a00040000cd0000}Ồ!{TAG:0e000a0002000000} Cậu còn nhớ mẫu hoa tôi vừa tặng cậu không? {TAG:0e000a0002000000}"
        "{TAG:0e0028001200040000cd0000}Tôi quên mất chưa nói với cậu điều này{TAG:0e006e0000000000}"
    ),
    ('translated/TalkSNpc_USen/rco/SP_rco_04_DonationReward.msbt.json', '015_02'): (
        "{TAG:0e000000030002000300}{TAG:0e0028002600040000cd0000}Blathers{TAG:0e00000003000200ffff}, cậu đấy à?{TAG:0e000a0004000000}"
        "{TAG:0e0028000200040000cd0000} Ồ, thật là đúng lúc quá!"
    ),
    ('translated/TalkSNpc_USen/rco/SP_rco_04_DonationReward.msbt.json', '015_06'): (
        "{TAG:0e0028001500040000cd0000}Tin được không, ông ấy sẽ đích thân đến đảo chúng ta để giúp giám định và bảo tồn "
        "các loài sinh vật bản địa đấy!"
    ),
    ('translated/TalkSNpc_USen/rco/SP_rco_04_DonationReward.msbt.json', '017'): (
        "{TAG:0e0028000300040000cd0000}Tôi biết mình luôn có thể trông cậy vào cậu mà!{TAG:0e000a0002000000}\n"
        "Cảm ơn cậu nhé!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Tôi sẽ báo cho "
        "{TAG:0e000000030002000300}Blathers {TAG:0e00000003000200ffff}biết là ông ấy có thể dọn tới ngay khi muốn."
    ),
    ('translated/TalkSNpc_USen/rco/SP_rco_04_DonationReward.msbt.json', '122'): (
        "{TAG:0e0028000d00040000cd0000}Hmm...{TAG:0e006e0000000000} Tôi e là mình không còn công thức chế tạo đặc biệt nào "
        "để tặng cậu nữa.{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}Nhưng tôi nợ cậu một ân tình, {TAG:0e000a0001000000}"
        "nên phải đền đáp cho xứng đáng.{TAG:0e000a0002000000} {TAG:0e0028000000040000cd0000}Tôi biết rồi! {TAG:0e000a0001000000}"
        "Hãy nhận chiếc{TAG:0e006e0000000000}{TAG:0e0028003500040000cd0000}{TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}"
        "rìu mỏng manh{TAG:0e00000003000200ffff} này nhé!"
    ),
    ('translated/TalkSNpc_USen/rco/SP_rco_02_Loan.msbt.json', '1201_03'): (
        "{TAG:0e0028003600040000cd0000}Bây giờ, tôi hình dung là{TAG:0e000a0001000000} khi nhà rộng hơn,{TAG:0e000a0001000000} "
        "cậu đã cất kha khá đồ vào kho chứa rồi, đúng không?{TAG:0e00000004000000}{TAG:0e0028003700040000cd0000}"
        "Thế nhưng, thoắt một cái,{TAG:0e000a0002000000} kho của cậu lại đầy ắp!{TAG:0e000a0001000000} Lúc đó chiếc ghế sofa cũ "
        "biết để vào đâu đây?{TAG:0e000a0002000000} {TAG:0e0028000d00040000cd0000}Biết để đâu bây giờ...{TAG:0e006e0000000000}"
        "{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Đó chính là vấn đề mà việc nâng cấp mở rộng kho chứa hướng tới."
        "{TAG:0e000a0002000000} Vì vậy,{TAG:0e000a0001000000} {TAG:0e0028002200040000cd0000}cứ suy nghĩ kỹ nhé, "
        "rồi cho tôi biết nếu cậu muốn tìm hiểu thêm!"
    ),
    ('translated/TalkSNpc_USen/rco/SP_rco_95_PlayerMoving.msbt.json', '1001'): (
        "{TAG:0e0028002000040000cd0000}Cậu muốn chuyển sang một hòn đảo khác sao?{TAG:0e000a0002000000}\n"
        "Tôi biết mọi người sẽ nhớ cậu nhiều lắm, {TAG:0e000a0001000000}nhưng tôi luôn ủng hộ cậu "
        "{TAG:0e000a0001000000}{TAG:0e0028000200040000cd0000}trong chuyến phiêu lưu mới này!"
    ),
    ('translated/TalkSNpc_USen/rco/SP_rco_95_PlayerMoving.msbt.json', '1004'): (
        "{TAG:0e0028000000040000cd0000}Tôi hiểu rồi.{TAG:0e000a0002000000} Trong trường hợp đó,{TAG:0e000a0001000000} "
        "tôi muốn cậu {TAG:0e0028003a00040000cd0000}lắng nghe THẬT{TAG:0e000a0001000000} kỹ cách thức chuyển nhà nhé!{TAG:0e00000004000000}"
        "{TAG:0e0028002900040000cd0000}Cậu sẽ cần một máy Nintendo Switch khác ngoài máy cậu đang dùng hiện tại.{TAG:0e000a0002000000} "
        "{TAG:0e0028000000040000cd0000}Đó sẽ là tổ ấm mới của cậu.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}"
        "Cậu cũng sẽ cần một bản sao thứ hai của trò chơi để dùng trên máy kia.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}"
        "Khởi động trò chơi {TAG:0e000000030002000200}Animal Crossing: New Horizons{TAG:0e00000003000200ffff} trên máy thứ hai.{TAG:0e00000004000000}"
        "{TAG:0e0028000000040000cd0000}Khi khởi động trò chơi trên máy thứ hai, {TAG:0e000a0001000000}hãy chọn người dùng mà cậu sẽ dùng để chơi nhân vật {TAG:0e0073000000020000cd}."
    ),
    ('translated/TalkSNpc_USen/rco/SP_rco_95_PlayerMoving.msbt.json', '1004_00_01'): (
        "Tôi hiểu rồi.{TAG:0e000a0002000000} Trong trường hợp đó,{TAG:0e000a0001000000} tôi muốn cậu {TAG:0e0028003a00040000cd0000}"
        "lắng nghe THẬT{TAG:0e000a0001000000} kỹ cách thức chuyển nhà nhé!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}"
        "Cậu sẽ cần một máy Nintendo Switch khác ngoài máy này.{TAG:0e000a0002000000} {TAG:0e0028000000040000cd0000}Đó sẽ là tổ ấm mới "
        "của {TAG:0e0073000000020000cd}.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Cậu cũng sẽ cần một bản sao thứ hai của "
        "trò chơi để dùng trên máy kia.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Khởi động trò chơi {TAG:0e000000030002000200}"
        "Animal Crossing: New Horizons{TAG:0e00000003000200ffff} trên máy thứ hai.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}"
        "Khi khởi động trò chơi trên máy thứ hai, {TAG:0e000a0001000000}hãy chọn người dùng sẽ chơi nhân vật {TAG:0e0073000000020000cd}."
    ),
    ('translated/TalkSNpc_USen/rco/SP_rco_95_PlayerMoving.msbt.json', '1009'): (
        "{TAG:0e0028002900040000cd0000}Nếu cậu tiếp tục chuyển nhà,{TAG:0e000a0002000000} {TAG:0e000000030002000100}toàn bộ các "
        "tính năng sử dụng internet{TAG:0e00000003000200ffff},{TAG:0e000a0001000000} chẳng hạn như Danh sách Bạn thân,{TAG:0e000a0002000000} "
        "{TAG:0e0028002700040000cd0000}sẽ được đặt lại về mặc định.{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}Tôi chỉ muốn "
        "chắc chắn là cậu hiểu rõ điều đó, hm?{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Chuyển sang một hệ máy chưa liên kết "
        "cùng Tài khoản Nintendo sẽ có phần giống như bắt đầu lại từ đầu ở một số phương diện đấy."
    ),
    ('translated/TalkSNpc_USen/rco/SP_rco_12_Infra_BridgeSlope.msbt.json', '402'): (
        "{TAG:0e0028000000040000cd0000}Có một vài điều cần lưu ý khi chọn vị trí xây cầu.{TAG:0e000a0002000000}"
        "{TAG:0e0028002500040000cd0000} Chúng ta muốn làm cho thật chuẩn xác mà!{TAG:0e00000004000000}"
        "{TAG:0e0028000200040000cd0000}Cách làm cũng tương tự như khi dựng lều thôi. Trước tiên, hãy nói về "
        "{TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}bộ đánh dấu vị trí cầu{TAG:0e00000003000200ffff} "
        "mà tôi đã đưa cho cậu.{TAG:0e0028002900040000cd0000}Chỉ cần tìm một vị trí thuận lợi, hướng mặt ra bờ sông, "
        "{TAG:0e0028000200040000cd0000}rồi cắm mốc xuống!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Tuy nhiên, "
        "{TAG:0e000a0002000000}{TAG:0e0028000d00040000cd0000}nếu lòng sông quá rộng hoặc quá hẹp, hoặc{TAG:0e0028000200040000cd0000} "
        "hai bên bờ không bằng phẳng, thì sẽ không thi công được đâu.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Và đó"
        "{TAG:0e006e0000000000}{TAG:0e000a0001000000}{TAG:0e0028000200040000cd0000}là toàn bộ những điều cơ bản về việc xây cầu."
    ),
    ('translated/TalkSNpc_USen/rco/GEvent/SP_rco_GEvent_Countdown.msbt.json', '106'): (
        "{TAG:0e0028000000040000cd0000}Ôi trời...{TAG:0e006e0000000000}{TAG:0e000a0002000000}Tôi không thể tặng quà "
        "cho cậu khi túi đồ của cậu đang đầy rồi.{TAG:0e000a0002000000} {TAG:0e0028000200040000cd0000}Lát nữa hãy quay lại "
        "nhận quà nhé, được chứ?"
    )
}

for (fpath, lbl), new_dst in EXACT.items():
    with open(fpath, 'r', encoding='utf-8') as f:
        d = json.load(f)
    for e in d['entries']:
        if e['label'] == lbl:
            src_tags = re.findall(r'\{TAG:[^}]+\}', e['src'])
            dst_tags = re.findall(r'\{TAG:[^}]+\}', new_dst)
            if src_tags != dst_tags:
                print(f"ERROR: tag mismatch for {fpath} [{lbl}]")
                print("  SRC:", src_tags)
                print("  DST:", dst_tags)
            e['dst'] = new_dst
    with open(fpath, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=2)

print("Exact tag update completed successfully.")
