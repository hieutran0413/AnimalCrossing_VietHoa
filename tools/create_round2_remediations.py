import json, re

with open('tools/milestone_round2_items.json') as f:
    items = json.load(f)

REMEDS = {}

# 1. calque_cut_out_for (2 items)
REMEDS[('TalkNNpc_USen/G3_Ot/HotelGuest/OT_HotelGuest.msbt.json', '591_03')] = (
    "{TAG:0e0028000700040000cd0000}Chúc mừng năm mới nhé, cưng à!{TAG:0e00000004000000}"
    "{TAG:0e0028000000040000cd0000}Chuyến đi này là một khởi đầu năm mới thật tuyệt vời.{TAG:0e000a0002000000} "
    "{TAG:0e0028002400040000cd0000}12 tháng tới chắc chắn sẽ có bộn bề việc để làm cho chúng ta đây!"
)
REMEDS[('TalkNNpc_USen/B2_Ha/OneRoom/HA_Spot_WherearenGarden.msbt.json', '140')] = (
    "{TAG:0e0028002600040000cd0000}Vậy là cậu biết bọn tớ thích gì rồi đúng không?{TAG:0e000a0001000000} "
    "Bảy chữ F ấy?{TAG:0e000a0001000000}{TAG:0e0028002100040000cd0000}Fitness, Fun, Flexing, "
    "Frolicking, Food, Friends và Fun ấy?\n{TAG:0e0028001400040000cd0000}Chữ Fun thứ hai là tớ cố tình thêm vào đấy.\n"
    "Dù sao thì cậu cũng sẽ có bộn bề\nviệc để làm đấy, {TAG:0e006e0006000000}."
)

# 2. calque_my_partner (6 items)
for lbl in ['002', '003', '004', '005']:
    REMEDS[('TalkSNpc_USen/bey/SP_bey_daily.msbt.json', lbl)] = (
        "{TAG:0e0028001b00040000cd0000}{TAG:0e000a0002000000}Thế nào! {TAG:0e000a0002000000}Làm một "
        "{TAG:0e000000030002000100}thử thách{TAG:0e00000003000200ffff} đậm chất {TAG:0e000000030002000100}thể thao dưới nước{TAG:0e00000003000200ffff}\n"
        "chứ?{TAG:0e000a0002000000} Ngay bây giờ luôn! {TAG:0e000a0002000000}Thắng đi rồi tôi sẽ bấm chuông\n"
        "REO VANG, lại còn khen bạn nức nở trên livestream nữa.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}"
        "Chưa kể cậu bạn cùng phòng của tôi còn khoái làm mấy món\n"
        "{TAG:0e000000030002000100}đồ sưu tầm {TAG:0e00000003000200ffff}xịn xò lắm nếu bạn muốn có một cái.{TAG:0e000a0002000000} Cậu ấy\n"
        "siêuuu tài năng luôn. {TAG:0e000a0001000000}Nyuk {TAG:0e000a0001000000}nyuk!"
    )
REMEDS[('TalkSNpc_USen/bey/SP_bey_daily.msbt.json', '200')] = (
    "{TAG:0e0028001400040000cd0000}Ha! {TAG:0e000a0002000000}Biết ngay là bạn sẽ cắn câu mà.{TAG:0e00000004000000}"
    "{TAG:0e0028002900040000cd0000}Phải đó, bạn chỉ cần đặt làm một món\n"
    "{TAG:0e000000030002000100}đồ sưu tầm{TAG:0e00000003000200ffff}, {TAG:0e000a0002000000}tôi sẽ mang đến cho bạn một mô hình SIÊU\n"
    "chân thực về chú cá yêu thích của bạn.\n"
    "{TAG:0e0028000200040000cd0000}Cậu bạn của tôi đúng chuẩn nghệ sĩ thực thụ, {TAG:0e000a0002000000}và\n"
    "tôi đảm bảo những mô hình này sẽ khiến\nhàng xóm của bạn phải ghen tị nổ mắt!\n"
    "{TAG:0e0028003100040000cd0000}Bình thường thì cậu ấy chỉ mải mê làm mô hình côn trùng\nnày nọ thôi, {TAG:0e000a0002000000}nhưng hễ có cá để làm mẫu là {TAG:0e000a0002000000}tác phẩm ra lò cứ phải gọi là ĐỈNH CAO!"
)
REMEDS[('TalkSNpc_USen/chy/SP_chy_daily.msbt.json', '033')] = (
    "{TAG:0e0028003200040000cd0000}Này, {TAG:0e000a0002000000}ừm,{TAG:0e000a0002000000} cảm ơn bạn vì đã đi dạo\n"
    "với tôi nhé. {TAG:0e000a0002000000}Tôi chẳng mấy khi nói chuyện với ai{TAG:0e006e0000000000}{TAG:0e000a00000002002800}"
    "{TAG:0e0028000600040000cd0000}ngoài cậu bạn cùng phòng cả.{TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}"
    "Bạn đã bao giờ tham gia thi đấu tại\n{TAG:0e000000030002000100}Hội thi Bắt sâu{TAG:0e00000003000200ffff} chưa?{TAG:0e000a0002000000}"
    "{TAG:0e0028000000040000cd0000} Tôi tính{TAG:0e006e0000000000}{TAG:0e000a0002000000}cuối tuần này sẽ đứng ra\n"
    "tổ chức một đợt trên đảo đấy.\n{TAG:0e0028000600040000cd0000}Bạn nhất định phải đăng ký tham gia nhé! "
    "{TAG:0e000a0002000000}{TAG:0e0028003b00040000cd0000}Bạn sẽ được\ncảm nhận luồng sinh khí của {TAG:0e005a001c000000}\n"
    "côn trùng thẩm thấu vào từng tấc da thịt!"
)

# 3. calque_old_bean (17 items)
REMEDS[('TalkSNpc_USen/chm/SP_chm_Spot_WherearenGarden.msbt.json', '003_01')] = (
    "{TAG:0e0028001a00040000cd0000}Khoan đã nào, cậu bạn nhỏ? Cháu\n"
    "thậm chí còn chưa bước chân vào trong nữa đấy!{TAG:0e000a0002000000}{TAG:0e0028001200040000cd0000} Ít nhất\n"
    "cũng phải ngó vào trong nhà trước chứ!"
)
REMEDS[('TalkSNpc_USen/chm/SP_chm_Spot_WherearenGarden.msbt.json', '003_02')] = (
    "{TAG:0e0028000d00040000cd0000}Ôi trời{TAG:0e006e0000000000} ừm, quả đúng vậy{TAG:0e006e0000000000}"
    "{TAG:0e0028002500040000cd0000} Ta dám chắc\nlà có hơi bị nhiều đồ đạc trong\ncăn phòng này đấy, cậu bạn nhỏ.\n"
    "{TAG:0e0028002000040000cd0000}Ôi chao, đến con kiến còn khó mà lách\nqua lọt nữa là!{TAG:0e000a0002000000}"
    "{TAG:0e0028000600040000cd0000} Cháu sẽ làm một ông già này\nvui lắm nếu bớt đi vài món đấy."
)
REMEDS[('TalkSNpc_USen/chm/SP_chm_Spot_WherearenGarden.msbt.json', '004')] = (
    "{TAG:0e0028001600040000cd0000}Tuyệt đỉnh, cậu bạn nhỏ! Ta xin gửi lời\ncảm ơn chân thành nhất đến cháu!"
)
REMEDS[('TalkSNpc_USen/chm/SP_chm_Spot_WherearenGarden.msbt.json', '017_05')] = (
    "{TAG:0e0028000700040000cd0000}Cứ thoải mái chụp bao nhiêu ảnh tùy thích nhé.{TAG:0e000a0002000000} Ngôi nhà\n"
    "này sẽ không thoăn thoắt chạy mất chỉ vì\ntia đèn flash đầu tiên đâu.\n"
    "{TAG:0e0028001400040000cd0000}Miễn là cháu đã xây đúng quy chuẩn nhé,\ncậu bạn nhỏ!"
)
REMEDS[('TalkSNpc_USen/chm/SP_chm_Spot_WherearenGarden.msbt.json', '102_01')] = (
    "{TAG:0e0028000700040000cd0000}Trời đất quỷ thần ơi, sửa sang lại sao?\n"
    "{TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000}Ta có thể phó thác tất cả cho cháu được chứ,\ncậu bạn nhỏ?"
)
REMEDS[('TalkSNpc_USen/chm/SP_chm_Spot_WherearenGarden.msbt.json', '104_01')] = (
    "{TAG:0e0028001b00040000cd0000}Aha, tinh thần nhiệt huyết thế này mới đúng là điều\n"
    "ta muốn thấy chứ!{TAG:0e000a00000002002800}{TAG:0e0028000200040000cd0000} Làm thật tốt nhé,\ncậu bạn nhỏ!"
)
REMEDS[('TalkSNpc_USen/chm/SP_chm_Spot_WherearenGarden.msbt.json', '108_01')] = (
    "{TAG:0e0028001500040000cd0000}Tuyệt cú mèo! Vậy thì ta trông cậy cả vào cháu đấy,\ncậu bạn nhỏ!"
)
REMEDS[('TalkSNpc_USen/chm/SP_chm_Spot_WherearenGarden.msbt.json', '109')] = (
    "{TAG:0e0028001c00040000cd0000}Ở chung phòng với người khác ư?{TAG:0e000a00000002003c00}{TAG:0e0028002700040000cd0000} Vô cùng\n"
    "xin lỗi cháu, cậu bạn nhỏ, nhưng ta buộc phải từ chối.{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}"
    "Rất nhiều loài côn trùng thể hiện ý thức và\nhành vi lãnh thổ cực kỳ mạnh mẽ đấy.\nCháu đã biết mẩu tin thú vị này chưa?\n"
    "{TAG:0e0028001200040000cd0000}Và dẫu vẻ ngoài thế này, lão thằn lằn già này\ncũng giữ lãnh thổ gắt gao lắm đấy,\n"
    "ta e là vậy.{TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000} Xin thứ lỗi cho ta nhé."
)
REMEDS[('TalkSNpc_USen/chm/SP_chm_Spot_WherearenGarden.msbt.json', '111_02')] = (
    "{TAG:0e0028003900040000cd0000}Ta nói cho cháu nghe điều này, cậu bạn nhỏ{TAG:0e006e0000000000} Tầm nhìn\n"
    "của ta cực kỳ, cực kỳ rộng đấy.{TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000} Ô kìa, ta\n"
    "thậm chí còn nhìn được cả phía sau lưng mình nữa kia!"
)
REMEDS[('TalkSNpc_USen/chm/SP_chm_Spot_WherearenGarden.msbt.json', '111_04')] = (
    "{TAG:0e0028003500040000cd0000}Lại thêm một ngày để lão thằn lằn già này nỗ lực\n"
    "hết mình trên con đường theo đuổi vẻ đẹp\ncủa các loài côn trùng.\n"
    "{TAG:0e0028000200040000cd0000}Ta rất vui vì bản thân cháu cũng biết trân quý\ncác bé sâu bọ đấy, cậu bạn nhỏ!"
)
REMEDS[('TalkSNpc_USen/chm/SP_chm_Spot_WherearenGarden.msbt.json', '119_02')] = (
    "{TAG:0e0028000600040000cd0000}Gần đây ta có hội ngộ vài người bạn cùng sở thích\n"
    "bắt bọ, và chúng ta đã mở một buổi trình diễn\ncôn trùng ngay ngoài sân.\n"
    "{TAG:0e0028000300040000cd0000}Những cuộc vui, tình bằng hữu, những chú\n"
    "bọ{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000} Ôi chao, cảm giác hệt như\n"
    "những ngày xưa cũ vậy!\n"
    "{TAG:0e0028000200040000cd0000}Ta nói cho cháu nghe này, cậu bạn nhỏ, bụng dạ ta\n"
    "chưa bao giờ no nê đến thế. {TAG:0e006e0000000000}Ý ta là, trái tim ta\n"
    "chưa bao giờ ngập tràn đến thế!{TAG:0e000a0002000000}{TAG:0e0028003200040000cd0000} Ôi trời đất ơi{TAG:0e006e0000000000}"
)
REMEDS[('TalkSNpc_USen/chm/SP_chm_Spot_WherearenGarden.msbt.json', '124_01')] = (
    "{TAG:0e0028001500040000cd0000}Tuyệt cú mèo! Vậy thì ta trông cậy cả vào cháu đấy,\ncậu bạn nhỏ!"
)
REMEDS[('TalkSNpc_USen/chm/SP_chm_Spot_WherearenMainField.msbt.json', '002_003')] = (
    "{TAG:0e0028002400040000cd0000}Chào cháu, cậu bạn nhỏ!{TAG:0e000a0002000000} Cháu đã sẵn sàng\n"
    "nhận phần thưởng của mình chưa?"
)
REMEDS[('TalkSNpc_USen/chm/SP_chm_Spot_WherearenOrder.msbt.json', '003_04')] = (
    "{TAG:0e0028001400040000cd0000}Đúng lắm, đúng lắm!{TAG:0e000a0002000000}{TAG:0e0028002200040000cd0000} Một lần nữa,\n"
    "ta lại tìm đến sự trợ giúp từ chuyên gia như cháu đấy,\ncậu bạn nhỏ!"
)
REMEDS[('TalkSNpc_USen/chm/SP_chm_HotelGuest.msbt.json', '101_01')] = (
    "{TAG:0e0028000600040000cd0000}A, cậu bạn nhỏ đã trở lại rồi! Nếu có một điều\n"
    "ta học được trong đời, thì đó là may mắn phải được\nsan sẻ cùng nhau. Cứ tận hưởng căn phòng này nhé!{TAG:0e00000004000000}"
    "{TAG:0e0028002500040000cd0000}Ta ngập tràn lòng biết ơn,{TAG:0e000a0001000000} vừa vì\n"
    "công sức cháu đã bỏ ra ở đây,{TAG:0e0028000600040000cd0000} lại vừa vì\n"
    "cơ hội được thư giãn tuyệt vời này.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}"
    "Chừng nào cháu còn ở đây, xin cứ tự nhiên\nnghỉ ngơi nhé.{TAG:0e0028002200040000cd0000} "
    "Hai bác cháu mình sẽ như hai chú bọ\ncùng chia sẻ một vỏ đậu xanh vậy."
)
REMEDS[('TalkSNpc_USen/chm/SP_chm_Amiibo.msbt.json', '101')] = (
    "{TAG:0e0028002200040000cd0000}Ôi chào cháu!{TAG:0e000a0002000000} Cháu đang gọi cho {TAG:0e000000030002000300}Nat{TAG:0e00000003000200ffff},\n"
    "người đam mê côn trùng cự phách đây!{TAG:0e00000004000000}{TAG:0e0028001b00040000cd0000}{TAG:0e000a0002000000}Cái gì cơ?{TAG:0e000a0002000000} Một loài bọ mới mang tên\n"
    "vacationus homus sao?{TAG:0e000a00000002002800} {TAG:0e0028000700040000cd0000}Tuyệt vời quá!{TAG:0e00000004000000}{TAG:0e0028002000040000cd0000}Hửm?{TAG:0e000a0002000000} Cháu bảo đó không phải là bọ ư?{TAG:0e000a0002000000} Là một\n"
    "ngôi nhà nghỉ dưỡng sao?{TAG:0e000a0002000000} {TAG:0e0028000000040000cd0000}Và cháu muốn\nxây cho ta ư?{TAG:0e00000004000000}{TAG:0e0028003700040000cd0000}Trong trường hợp đó, cậu bạn nhỏ à,{TAG:0e000a0001000000} ta nghĩ cháu đã\n"
    "thuyết phục được ta rồi đấy.{TAG:0e000a0002000000} Ta sẽ qua ngay!"
)
REMEDS[('TalkSNpc_USen/chm/SP_chm_Amiibo.msbt.json', '301')] = (
    "{TAG:0e0028002200040000cd0000}Xin chào!{TAG:0e000a00000002002800} {TAG:0e000000030002000300}Nat {TAG:0e00000003000200ffff}đây,{TAG:0e000a0001000000} "
    "{TAG:0e0028000200040000cd0000}luôn sẵn lòng và\nhết mình giải đáp mọi thắc mắc của cháu về\ncác loài côn trùng.{TAG:0e00000004000000}"
    "{TAG:0e0028002000040000cd0000}Hôm nay không hỏi gì về bọ sao?{TAG:0e000a0002000000} Thế thì{TAG:0e0028000000040000cd0000}{TAG:0e006e0000000000}\n"
    "{TAG:0e0028001b00040000cd0000}Trời đất ơi!{TAG:0e000a0002000000} Một kỳ nghỉ ở khách sạn ư?{TAG:0e000a0002000000} Lại còn ở\n"
    "phòng VIP nữa sao?!{TAG:0e000a0002000000}{TAG:0e0028003b00040000cd0000} Cháu làm ta ngạc nhiên quá đấy, cậu bạn nhỏ!{TAG:0e00000004000000}"
    "{TAG:0e0028002500040000cd0000}Ta nhiệt liệt đồng ý hai tay luôn!{TAG:0e000a00000002002800}\n"
    "{TAG:0e0028000200040000cd0000}Ta sẽ lướt qua ao nhanh hơn cả một\nchú bọ gọng vó cho xem. Hoặc biết đâu ta sẽ bay đến{TAG:0e006e0000000000}"
)

# 4. duplicate_pronoun (13 items)
REMEDS[('TalkNNpc_USen/B1_Bo/Free/BO_FreeC_FurnitureN_Genre.msbt.json', '034')] = (
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028000400040000cd0000}Tấm poster đó siêu ngầu đúng không?{TAG:0e000a0002000000} Tớ nghĩ vậy\n"
    "đấy.{TAG:0e000a0001000000} Có hình tớ trên đó, mà tớ thì siêu ngầu,\nđồng nghĩa với việc tấm poster cũng ngầu đét luôn!{TAG:0e00000004000000}"
    "{TAG:0e0028000000040000cd0000}Lại còn làm cho tớ trông y như ngôi sao\nđiện ảnh nữa chứ!{TAG:0e000a0001000000} "
    "{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}Tớ chính là{TAG:0e0028003500040000cd0000}{TAG:0e006e0000000000}{TAG:0e00320004000000}{TAG:0e006e000a000000}:{TAG:0e000a0001000000} The\n"
    "{TAG:0e00320004000000}{TAG:0e006e000f00020000cd} của {TAG:0e00320004000000}{TAG:0e006e0008000000}!{TAG:0e00000004000000}"
    "{TAG:0e0028003200040000cd0000}{TAG:0e006e0000000000}Tự dưng giờ tớ thèm bắp rang bơ quá, {TAG:0e006e0006000000}."
)
REMEDS[('TalkNNpc_USen/B1_Bo/Quest/BO_Quest_LostProperty_Begin.msbt.json', '012')] = (
    "{TAG:0e0028001a00040000cd0000}Cảm ơn cậu nhé!{TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000} Tớ với chiếc túi này đã\n"
    "cùng nhau trải qua bao nhiêu kỷ niệm rồi đấy. {TAG:0e000a0002000000}Em ấy đã cõng\n"
    "về nhà bao nhiêu là đồ ăn vặt cho tớ rồi!{TAG:0e00000004000000}{TAG:0e0028001000040000cd0000}"
    "Cực.{TAG:0e000a00000002002800} Kỳ.{TAG:0e000a00000002002800} Nhiều đồ ăn vặặặặt!{TAG:0e000a0000000200a000}{TAG:0e0028000000040000cd0000}"
)
REMEDS[('TalkNNpc_USen/B4_Zk/React/ZK_React_Run.msbt.json', '001')] = (
    "{TAG:0e0028003500040000cd0000}Hãy nhảy ngay vào vòng tay tôi rồi tôi sẽ đưa\n"
    "cậu đến chốn an toàn thoát hiểm{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028002700040000cd0000}"
    "đó là điều tôi sẽ nói nếu như\nđằng sau cậu không phải là một đàn ong bắp cày đang rượt đuổi."
)
REMEDS[('TalkNNpc_USen/B4_Zk/React/ZK_React_Run.msbt.json', '004')] = (
    "{TAG:0e0028003500040000cd0000}Hãy nhảy ngay vào vòng tay tôi rồi tôi sẽ đưa cậu\n"
    "đến chốn an toàn thoát hiểm{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028002700040000cd0000}"
    "đó là điều tôi sẽ nói nếu như\ncậu không bị một con bọ cạp rượt đuổi phía sau."
)
REMEDS[('TalkNNpc_USen/B2_Ha/GEvent/HA_GEvent_BirthdayN_H.msbt.json', '061')] = (
    "{TAG:0e0028000300040000cd0000}Hôm nay là sinh nhật của tớ, tớ ngóng\n"
    "cậu xuất hiện mãi đấy nhé.{TAG:0e00000004000000}{TAG:0e0028001a00040000cd0000}Tuyệt cú mèo!{TAG:0e000a00000002002800}"
    "{TAG:0e0028000200040000cd0000} Cậu có đem quà tới cho tớ không đấy?"
)
REMEDS[('TalkNNpc_USen/B2_Ha/React/HA_React_First_Stranger.msbt.json', '412_02')] = (
    "{TAG:0e0028002200040000cd0000}Yo! {TAG:0e000a0002000000}Cậu khỏe chứ?{TAG:0e000a0004000000} {TAG:0e0028002600040000cd0000}Ủa khoan{TAG:0e006e0000000000}{TAG:0e000a0002000000} Cậu là ai\n"
    "ấy nhỉ?{TAG:0e000a00000002002800} {TAG:0e0028002000040000cd0000}À, {TAG:0e006e0003000000}!{TAG:0e00000004000000}"
    "{TAG:0e0028003700040000cd0000}Thông cảm nhé, đầu tớ toàn là cơ bắp thôi\nnên lắm lúc khó mà nhồi thêm\n"
    "một cái tên mới vào được.{TAG:0e00000004000000}{TAG:0e0028001400040000cd0000}Dù sao thì rất vui được làm quen với cậu! Tớ là{TAG:0e006e0000000000}{TAG:0e000a0002000000}\n"
    "{TAG:0e006e000a000000}.{TAG:0e000a0002000000} Tớ chuyển đến đây\ntừ {TAG:0e0073000200020000cd}.{TAG:0e00000004000000}"
    "{TAG:0e0028001500040000cd0000}Được rồi!{TAG:0e000a0002000000} Tớ cá là tớ với cậu sẽ có một tương lai\n"
    "tràn đầy cơ bắp phía trước đấy, {TAG:0e006e0005000000}!"
)
REMEDS[('TalkNNpc_USen/B3_Ko/Free/KO_FreeE_Snpc.msbt.json', '022')] = (
    "{TAG:0e0028003300040000cd0000}Cháu có biết buổi biểu diễn của {TAG:0e000000030002000300}K.K.{TAG:0e00000003000200ffff} diễn ra\n"
    "ở đây hôm nay không? {TAG:0e000a0002000000}Nghe này nhé{TAG:0e006e0000000000}{TAG:0e00000004000000}"
    "{TAG:0e0028002900040000cd0000}Hồi nãy bác với chú ấy có nói chuyện,{TAG:0e000a0001000000} chú ấy\n"
    "bảo mới sáng tác một bài hát mới toanh\ntên là {TAG:0e000000030002000100}{TAG:0e007d00000002000000}{TAG:0e00000003000200ffff}!{TAG:0e00000004000000}"
    "{TAG:0e0028000600040000cd0000}Bác tính bảo chú ấy đàn cho cả lũ nghe,{TAG:0e000a0002000000}\n"
    "nhưng sao cháu không nhận lấy vinh dự yêu cầu\nbài đó đi nhỉ, {TAG:0e006e0006000000}?"
)
for lbl in ['021_02', '1021_02']:
    REMEDS[('TalkNNpc_USen/B3_Ko/HotelGuest/KO_HotelGuest_NoRoom.msbt.json', lbl)] = (
        "Khổ nỗi là{TAG:0e006e0000000000}{TAG:0e0028001f00040000cd0000}{TAG:0e000a0002000000}bác hình như quên khuấy việc đặt\n"
        "chỗ nghỉ lại mất rồi.{TAG:0e000a0003000000}{TAG:0e0028000500040000cd0000} Bác biết, bác biết mà. Giỏi\n"
        "gớm nhỉ, thiên tài thật đấy, đúng không?{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Lỗi tại bác thì bác tự chịu thôi.{TAG:0e000a0003000000}{TAG:0e0028000000040000cd0000}\n"
        "Kể từ giờ phút này.{TAG:0e000a0002000000}{TAG:0e0028003600040000cd0000} Bác sẽ phải tận dụng từng\ngiây từng phút ở nơi đây vậy."
    )
REMEDS[('TalkNNpc_USen/B3_Ko/React/KO_React_Talkative.msbt.json', '003')] = (
    "{TAG:0e0028003700040000cd0000}Ngại quá, cháu cất công đến tận đây bắt chuyện\n"
    "mà bác lại chẳng còn gì để nói nữa rồi.{TAG:0e000a0002000000}\n{TAG:0e0028001200040000cd0000}Để khi khác nhé!"
)
REMEDS[('TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_CatchInsectFes.msbt.json', '010')] = (
    "{TAG:0e0028000400040000cd0000}{TAG:0e000a0002000000}Tớ vừa chạm mắt với một em côn trùng\n"
    "siêu cấp đáng yêu luôn đấy!{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Tớ còn nghe được cả suy nghĩ của em nó nữa cơ{TAG:0e006e0000000000}{TAG:0e000a00000002002800} chắc vậy.{TAG:0e000a0004000000}\n"
    "{TAG:0e0028002900040000cd0000}Em nó nhìn thẳng vào mắt tớ và tớ nghe thấy{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}\"Này, {TAG:0e006e000a000000}{TAG:0e006e0000000000} 'Sup?\"{TAG:0e000a0004000000}\n"
    "Và tớ đáp lại kiểu: \"Bình thường. Còn bạn?\"{TAG:0e000a0003000000}\nRồi em nó bảo: \"Cũng bình thường.\"\n"
    "{TAG:0e0028001400040000cd0000}{TAG:0e000a0002000000}Xong em nó bay đi mất tiêu!{TAG:0e0028000000040000cd0000}"
)
REMEDS[('TalkNNpc_USen/G2_Ge/Conv/GE_Conv_BO.msbt.json', '104')] = (
    "{TAG:0e0028001b00040000cd0000}Đầy tính nghệ thuật nhỉ? {TAG:0e0014000200020007cd}Tớ thích rồi đấy!{TAG:0e000a0004000000} {TAG:0e0028000200040000cd0000}Tớ sẽ làm một bộ\n"
    "trang phục đính cả ngàn tỷ hạt sequin lấp lánh!\nRồi gắn thêm hàng triệu tia laser nữa{TAG:0e006e0000000000}\n"
    "Sau đó tớ bước ra sân khấu{TAG:0e006e0000000000}{TAG:0e000a0002000000} Mọi tia\n"
    "laser đều chiếu thẳng vào tớ, rồi tớ sẽ hét thật to{TAG:0e006e0000000000}{TAG:0e00000004000000}\"Nhìn tớ này! Toàn thân tớ được kết tinh từ{TAG:0e006e0000000000}\n"
    "{TAG:0e0028001800040000cd0000}{TAG:0e000a0002000000}{TAG:0e000a000a000000}{TAG:0e000a000c000000}ÁNH LẤP LÁNH VÀ TIA LASER!\"{TAG:0e000a00000002002800}{TAG:0e000a0009000000}{TAG:0e00000004000000}{TAG:0e0028000400040000cd0000}Nghĩ thôi đã thấy siêuuu ngầu rồi."
)
REMEDS[('TalkNNpc_USen/G2_Ge/Quest/GE_Quest_Delivery_End.msbt.json', '222')] = (
    "{TAG:0e0028001200040000cd0000}Lần này bỏ qua cho cậu vì gặp tớ\n"
    "là người CỰC KỲ vị tha đấy nhé.{TAG:0e000a0002000000} {TAG:0e0028002900040000cd0000}{TAG:0e000a0002000000}Nhưng lần sau á? Cẩn thận hơn đó!"
)

# 5. calque_bug_den_sorry (17 items)
for file, lbl in [
    ('TalkSNpc_USen/chy/SP_chy_event.msbt.json', '056'),
    ('TalkSNpc_USen/chy/SP_chy_daily.msbt.json', '011')
]:
    REMEDS[(file, lbl)] = (
        "{TAG:0e0028001b00040000cd0000}{TAG:0e000a0002000000}T-thật sao?! {TAG:0e000a0002000000}Tuyệt quá!{TAG:0e000a00000002002800}"
        "{TAG:0e0028002600040000cd0000} Bạn có gì\ncho tôi thế?!{TAG:0e00000004000000}{TAG:0e0028003800040000cd0000}Ủa khoan—bạn đâu có toát ra nguồn năng lượng,{TAG:0e000a0002000000}\n"
        "khí chất, {TAG:0e0028003b00040000cd0000}{TAG:0e000a0002000000}vẻ {TAG:0e000a0002000000}{TAG:0e000a0005000000}UY NGHIÊM {TAG:0f000a000500}{TAG:0e000a0002000000}của một người\n"
        "đang giấu côn trùng trong túi áo đâu!\n{TAG:0e0028002700040000cd0000}Xin lỗi nhé, nhưng tôi chỉ mua được những bé sâu bọ nào,{TAG:0e000a0002000000}\n"
        "bạn biết đấy, {TAG:0e000a0002000000}đang có thật thôi. {TAG:0e000a00000002002800}{TAG:0e0028003700040000cd0000}Nhưng mà ừm, cứ quay lại\nkhi bạn bắt được nhé!"
    )

REMEDS[('TalkSNpc_USen/chy/SP_chy_event.msbt.json', '066')] = (
    "{TAG:0e0028002000040000cd0000}Ôi, chờ chút đã.{TAG:0e000a00000002002800} Tôi vẫn cảm nhận được luồng linh khí\n"
    "thiêng liêng{TAG:0e006e0000000000}{TAG:0e000a00000002002800}{TAG:0e0028003200040000cd0000}ừm, đang tỏa ra từ\n"
    "{TAG:0e0073000000020000cd}'s {TAG:0e000000030002000100}lồng bọ{TAG:0e00000003000200ffff}!\n"
    "{TAG:0e0028002500040000cd0000}Bạn chưa thể bắt đầu vòng tiếp theo\ncho đến khi {TAG:0e000000030002000100}lồng bọ{TAG:0e00000003000200ffff} của tất cả mọi người\n"
    "được làm trống. {TAG:0e0028000b00040000cd0000}Thứ lỗi cho tôi nhé!{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Bạn có thể nhắn {TAG:0e0073000000020000cd} lấy bớt\n"
    "côn trùng ra hoặc bán lại chúng cho\ntôi được không?{TAG:0e000a00000002002800}{TAG:0e0028002400040000cd0000} Tôi sẽ trả giá hậu hĩnh!"
)
REMEDS[('TalkSNpc_USen/chy/SP_chy_event.msbt.json', '067')] = (
    "{TAG:0e0028002600040000cd0000}Bạn có cảm nhận được không? {TAG:0e000a0002000000}{TAG:0e0028003100040000cd0000}Vẫn còn những\n"
    "luồng linh khí côn trùng đang thắp sáng\nchiếc {TAG:0e000000030002000100}lồng bọ{TAG:0e00000003000200ffff}.\n"
    "{TAG:0e0028002900040000cd0000}Chúng ta chưa thể bắt đầu vòng kế tiếp cho đến khi\nmọi người lấy hết bọ trong lồng ra.{TAG:0e000a0002000000} {TAG:0e0028003900040000cd0000}Đó\n"
    "là ý nguyện của các ngài và tôi chỉ là hiện thân phụng sự.\n{TAG:0e0028002700040000cd0000}Thứ lỗi vì đã làm phiền bạn nhé,{TAG:0e000a0002000000} nhưng nếu bạn có gặp\n"
    "những người khác, {TAG:0e000a0002000000}{TAG:0e0028002400040000cd0000}bạn có thể nhắn\nhọ thu dọn hoặc bán bọ cho tôi được không?"
)
REMEDS[('TalkSNpc_USen/otg/SP_otg_04_WherearenEvent.msbt.json', '302')] = (
    "{TAG:0e00640005000000}Chào bạn. {TAG:0e00320003000000}{TAG:0e006e0001000000}?{TAG:0e000a00000002002800} Là {TAG:0e000000030002000300}Lottie{TAG:0e00000003000200ffff} đây!{TAG:0e00000004000000}"
    "Xin lỗi vì đã làm phiền bạn trong lúc\nđang làm việc nhé. {TAG:0e000a00000002002800}Chúng mình có thể nói chuyện nhanh một chút được không?{TAG:0f0064000500}"
)
REMEDS[('TalkNNpc_USen/G4_An/Approach/AN_ApproachC_Want.msbt.json', '005')] = (
    "{TAG:0e0028002700040000cd0000}Số chị đen thật đấy{TAG:0e006e0000000000} {TAG:0e000a00000002002800}{TAG:0e0028000500040000cd0000}Thôi không sao đâu.{TAG:0e000a0002000000}\n"
    "Xin lỗi vì đã làm phiền em nhé, {TAG:0e006e0005000000}."
)
REMEDS[('TalkNNpc_USen/G4_An/Quest/AN_Quest_CatchFishInsect_Begin.msbt.json', '101')] = (
    "{TAG:0e0028003800040000cd0000}Xin lỗi vì sấn tới đột ngột nhờ vả\nem thế này, {TAG:0e000a0002000000}nhưng chị thật sự đang\n"
    "bí quá rồi, {TAG:0e006e0003000000}!{TAG:0e00000004000000}{TAG:0e0028001300040000cd0000}Em có biết chút gì về con bọ tên là\n"
    "{TAG:0e00320002000000}{TAG:0e007d000200020000cd} không?{TAG:0e000a0002000000}\n"
    "{TAG:0e0028000f00040000cd0000}Chị,{TAG:0e000a0002000000} ờ,{TAG:0e000a0002000000} em biết đấy,{TAG:0e000a0002000000} chị{TAG:0e006e0000000000}"
)
REMEDS[('TalkNNpc_USen/G4_An/React/AN_React_First_Acquaintance.msbt.json', '404')] = (
    "{TAG:0e0028003900040000cd0000}Hắt{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028003900040000cd0000}xì{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028002c00040000cd0000}AAAACHOOOO!{TAG:0e000a0002000000}\n"
    "{TAG:0e0028000600040000cd0000}Chào em, {TAG:0e006e0003000000}.{TAG:0e00000004000000}{TAG:0e0028003800040000cd0000}Xin lỗi vì chị chưa có dịp chào em\n"
    "một câu nhé, cơ mà{TAG:0e006e0000000000}{TAG:0e000a0002000000}đấy, em thấy rồi đấy.{TAG:0e00000004000000}{TAG:0e0028000500040000cd0000}Chắc là {TAG:0e0073000200020000cd} đã lây\n"
    "chút bệnh cảm cho chị trước khi đi rồi.{TAG:0e000a0002000000} Mà\nthôi,{TAG:0e000a0002000000} chị về lại {TAG:0e006e0008000000} rồi.{TAG:0e00000004000000}"
    "{TAG:0e0028000600040000cd0000}Bao giờ khỏi ốm, chị em mình nhất định\nphải đi chơi đấy nhé, {TAG:0e006e0005000000}.{TAG:0e000a0002000000} Từ giờ đến lúc đó,\ngiữ gìn sức khỏe nha."
)
REMEDS[('TalkNNpc_USen/G1_Fu/React/FU_React_Cooking.msbt.json', '001_01_b')] = (
    "{TAG:0e0028000000040000cd0000}Xin lỗi vì đã làm phiền bạn nhé."
)
REMEDS[('TalkNNpc_USen/G1_Fu/React/FU_React_DIY.msbt.json', '001_01_b')] = (
    "{TAG:0e0028000000040000cd0000}Xin lỗi vì đã làm phiền bạn nhé."
)
REMEDS[('TalkNNpc_USen/B4_Zk/Spot/ZK_Spot_Museum_Insect.msbt.json', '100_01')] = (
    "{TAG:0e0028002600040000cd0000}Vậy, cậu thấy lũ côn trùng ở đảo\n{TAG:0e006e0008000000} này thế nào? Giống\nnhư ở quê nhà, hay là{TAG:0e006e0000000000}\n"
    "{TAG:0e0028000b00040000cd0000}Xin thứ lỗi, tôi chỉ bắt chuyện vu vơ thôi\nvì mấy con sâu bọ này khiến tôi thấy\nrợn hết cả người{TAG:0e006e0000000000}"
)
REMEDS[('TalkNNpc_USen/B2_Ha/Quest/HA_Quest_VisitN_Trade.msbt.json', '300')] = (
    "{TAG:0e0028001c00040000cd0000}{TAG:0e007d000200020000cd} của tớ á?!{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Xin lỗi nhé, nhưng người bạn bọ này của tớ\n"
    "là bất khả xâm phạm đấy, {TAG:0e006e0005000000}."
)
REMEDS[('TalkNNpc_USen/B3_Ko/Spot/KO_Spot_Museum_Insect.msbt.json', '200_03')] = (
    "{TAG:0e0028003900040000cd0000}Này, dẫu cho bảo tàng mới có khu trưng bày côn trùng,{TAG:0e000a0002000000} điều đó không có nghĩa\n"
    "{TAG:0e0028002700040000cd0000}cháu được vào đó tập bắt bọ đâu nhé.\nXin lỗi nhé,{TAG:0e000a0002000000} {TAG:0e0028003800040000cd0000}bác lại tưởng gã {TAG:0e000000030002000300}Blathers{TAG:0e00000003000200ffff}\n"
    "đang lởn vởn quanh đây.{TAG:0e000a00000002002800}\n{TAG:0e0028003600040000cd0000}Đừng để ý lời bác vừa nói nhé{TAG:0e000a0001000000}{TAG:0e006e0000000000}\n"
    "Theo ý bác thì,{TAG:0e000a0002000000} {TAG:0e0028001200040000cd0000}cháu cứ thoải mái\nvác vợt đi bất cứ đâu cháu thích.{TAG:0e000a00000002001e00}\n"
    "{TAG:0e0028002800040000cd0000}Hòn đảo tự do mà,{TAG:0e000a0002000000} {TAG:0e006e0005000000}!"
)
for lbl in ['203', '207']:
    REMEDS[('TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_CatchInsectFes.msbt.json', lbl)] = (
        "{TAG:0e0028001500040000cd0000}Tớ hào hứng với Hội thi Bắt sâu mùa hè\nnày gần như lúc chuẩn bị bước lên sân khấu\nhát vậy đó!\n"
        "Cứ chờ mà xem, {TAG:0e006e0006000000}{TAG:0e006e0000000000}\n{TAG:0e0028001800040000cd0000}Tớ sẽ chiếm trọn spotlight cho xem!{TAG:0e000a00000002002800}\n"
        "{TAG:0e0028003600040000cd0000}Xin lỗi nhé, nhưng tớ chẳng hối hận đâu!"
    )
REMEDS[('TalkNNpc_USen/G2_Ge/Quest/GE_Quest_VisitN_Trade.msbt.json', '300')] = (
    "{TAG:0e0028003800040000cd0000}{TAG:0e007d000200020000cd} của tớ á?{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Tớ{TAG:0e006e0000000000}không được đâu!{TAG:0e000a0002000000} Tớ không thể chia tay em ấy được! Tớ gắn bó với\n"
    "Bé Bọ này từ lâu lắm rồi! {TAG:0e0028000c00040000cd0000}Xin lỗi cậu nhé{TAG:0e006e0000000000}"
)
REMEDS[('TalkNNpc_USen/G2_Ge/Quest/GE_Quest_CatchFishInsect_Begin.msbt.json', '022')] = (
    "{TAG:0e0028002600040000cd0000}Cậu có giỏi bắt côn trùng không,\n{TAG:0e006e0003000000}?{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Tớ rất muốn tận mắt xem bọ kẹp kìm vận động\n"
    "cặp kìm như kéo cắt của nó{TAG:0e006e0000000000}nhưng tớ bắt mãi\nmà chẳng được con nào cả!{TAG:0e00000004000000}{TAG:0e0028000f00040000cd0000}{TAG:0e000a0002000000}"
    "Đi màaaa, cậu bắt giùm tớ\nmột con bọ kẹp kìm được không?"
)

# 6. calque_check_out (14 items)
REMEDS[('TalkSNpc_USen/owl/SP_owl_Comment_Fish.msbt.json', 'Fish_02279')] = (
    "{TAG:0e0028002900040000cd0000}Loài cá mập đầu búa {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}{TAG:0e00000003000200ffff} nổi tiếng với\n"
    "chiếc đầu có hình dáng giống như cái búa,{TAG:0e000a0002000000}\ndo đó mới có tên gọi này. {TAG:0e000a0003000000}{TAG:0e0028003200040000cd0000}Ơ, {TAG:0e000a0002000000}dĩ nhiên rồi.\n"
    "{TAG:0e0028003a00040000cd0000}Dù sao đi nữa, chiếc đầu dị biệt này\ngiúp sinh vật đó có tầm nhìn 360 độ\nxung quanh mình, từ trên xuống dưới.\n"
    "{TAG:0e0028001b00040000cd0000}Hãy tưởng tượng bạn có thể nhìn bao quát đến thế!{TAG:0e000a0002000000}\n"
    "{TAG:0e0028000400040000cd0000}Bạn vừa có thể ngó xem dây giày có bị tuột không,\nLẠI VỪA trông chừng trời sắp đổ mưa cùng một lúc!"
)
REMEDS[('TalkSNpc_USen/hgh/SP_hgh.msbt.json', '006_01')] = (
    "Đây, {TAG:0e0028002200040000cd0000}để tôi giới thiệu nhanh\nmột vòng cửa hàng của tụi mình nhé{TAG:0e006e0000000000}{TAG:0e00000004000000}"
    "{TAG:0e0028002900040000cd0000}Được rồi,{TAG:0e006e0000000000}khi bạn vừa bước vào,{TAG:0e000a0001000000}\nbạn sẽ thấy ngay các {TAG:0e000000030002000100}mẫu đề xuất{TAG:0e00000003000200ffff}\n"
    "nằm ngay chính giữa phía trước.\nTụi mình đổi mới những món này mỗi ngày đấy.{TAG:0e000a0002000000}\n{TAG:0e0028000200040000cd0000}Bạn biết đấy, {TAG:0e000a0001000000}để giữ cho mọi thứ luôn mới mẻ!{TAG:0e00000004000000}"
    "{TAG:0e0028002900040000cd0000}Tiếp theo, ở phía bên trái, bạn sẽ thấy các\n{TAG:0e000000030002000100}ma-nơ-canh{TAG:0e00000003000200ffff}. {TAG:0e000a0001000000}Chúng được diện những\n"
    "bộ trang phục theo mùa mà tụi mình tâm đắc nhất.\n{TAG:0e0028002500040000cd0000}Tụi mình thỉnh thoảng mới thay đồ cho chúng\n{TAG:0e000a0001000000}chứ không đổi hàng ngày. "
    "{TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000}Dù vậy, tụi mình hy vọng\nbạn sẽ có thêm nhiều cảm hứng!\n{TAG:0e0028001500040000cd0000}Và dĩ nhiên,{TAG:0e000a0001000000} nếu bạn ưng ý món nào\n"
    "trên ma-nơ-canh, bạn cứ thoải mái\nchọn mua nhé.\nSau đó là bức tường phía sau{TAG:0e006e0000000000}\n{TAG:0e0028002200040000cd0000}Tại đây bạn sẽ tìm thấy các {TAG:0e000000030002000100}thiết kế tùy chỉnh\n"
    "{TAG:0e00000003000200ffff}do chính các vị khách mang tới.\n{TAG:0e0028000400040000cd0000}Tụi mình rất RẤT muốn trưng bày các thiết kế của bạn đấy,{TAG:0e000a00000002002800} "
    "{TAG:0e0028000000040000cd0000}và nếu bạn thích bất kỳ mẫu nào\ntrong số này, {TAG:0e000a0002000000}{TAG:0e0028000300040000cd0000}chúng hoàn toàn miễn phí!\n"
    "{TAG:0e0028000000040000cd0000}Điều cuối cùng tôi muốn giới thiệu cho bạn\nlà {TAG:0e000000030002000100}phòng thử đồ{TAG:0e00000003000200ffff}.{TAG:0e000a0002000000} "
    "{TAG:0e0028002200040000cd0000}Nó nằm ở phía trong\ncùng góc bên phải cửa hàng.\n{TAG:0e0028002900040000cd0000}Đây là nơi bạn có thể thử bất kỳ món đồ nào\n"
    "đang được bày bán trong ngày,{TAG:0e0028000200040000cd0000} bao gồm tất cả các phiên bản màu sắc.\n{TAG:0e0028002500040000cd0000}Không gian trưng bày có hạn,{TAG:0e000a0001000000} "
    "nên {TAG:0e000000030002000100}phòng thử đồ{TAG:0e00000003000200ffff} cũng là nơi để bạn\nngắm nghía các món đồ mà tụi mình chưa thể trưng ra.\n"
    "{TAG:0e0028000600040000cd0000}Phải đó, {TAG:0e000000030002000100}phòng thử đồ {TAG:0e00000003000200ffff}tiện lắm luôn.{TAG:0e000a00000002002800}\n"
    "{TAG:0e0028002500040000cd0000}Lại còn là cách tuyệt vời để xem tổng thể\nbộ trang phục phối với nhau thế nào nữa."
)
REMEDS[('TalkSNpc_USen/hgh/SP_hgh.msbt.json', '006_01_02')] = (
    "Đây, {TAG:0e0028002200040000cd0000}để tôi giới thiệu nhanh\nmột vòng cửa hàng của tụi mình nhé{TAG:0e006e0000000000}{TAG:0e00000004000000}"
    "{TAG:0e0028002900040000cd0000}Được rồi,{TAG:0e006e0000000000}khi bạn vừa bước vào,{TAG:0e000a0001000000}\nbạn sẽ thấy ngay các {TAG:0e000000030002000100}mẫu đề xuất{TAG:0e00000003000200ffff}\n"
    "nằm ngay chính giữa phía trước.\nTụi mình đổi mới những món này mỗi ngày đấy.{TAG:0e000a0002000000}\n{TAG:0e0028000200040000cd0000}Bạn biết đấy, {TAG:0e000a0001000000}để giữ cho mọi thứ luôn mới mẻ!{TAG:0e00000004000000}"
    "{TAG:0e0028002900040000cd0000}Tiếp theo, ở phía bên trái, bạn sẽ thấy các\n{TAG:0e000000030002000100}ma-nơ-canh{TAG:0e00000003000200ffff}. {TAG:0e000a0002000000}Chúng được diện những\n"
    "bộ trang phục theo mùa mà tụi mình tâm đắc nhất.\n{TAG:0e0028002500040000cd0000}Tụi mình thỉnh thoảng mới thay đồ cho chúng\n{TAG:0e000a0001000000}chứ không đổi hàng ngày. "
    "{TAG:0e000a00000002002800}{TAG:0e0028000200040000cd0000}Dù vậy, tụi mình hy vọng\nbạn sẽ có thêm nhiều cảm hứng!\n{TAG:0e0028001500040000cd0000}Và dĩ nhiên,{TAG:0e000a0001000000} nếu bạn ưng ý món nào\n"
    "trên ma-nơ-canh, bạn cứ thoải mái\nchọn mua nhé.\n{TAG:0e0028000000040000cd0000}Sau đó là bức tường phía sau{TAG:0e006e0000000000}\n{TAG:0e0028002200040000cd0000}Tại đây bạn sẽ tìm thấy các {TAG:0e000000030002000100}thiết kế tùy chỉnh\n"
    "{TAG:0e00000003000200ffff}do chính các vị khách mang tới.\n{TAG:0e0028000400040000cd0000}Tụi mình rất {TAG:0e000a0001000000}RẤT{TAG:0e000a0001000000} muốn trưng bày các thiết kế của bạn đấy,{TAG:0e000a00000002002800} "
    "{TAG:0e0028000000040000cd0000}và nếu bạn thích bất kỳ mẫu nào\ntrong số này, {TAG:0e000a0002000000}{TAG:0e0028000300040000cd0000}chúng hoàn toàn miễn phí!\n"
    "{TAG:0e0028002900040000cd0000}Nhắc đến thiết kế tùy chỉnh,{TAG:0e000a0001000000} bên cạnh\nbức tường trưng bày là {TAG:0e000000030002000100}Cổng Thiết kế Tùy chỉnh{TAG:0e00000003000200ffff}.{TAG:0e0028000100040000cd0000}\n"
    "Bạn có thể dùng kiosk đó để đặt các thiết kế\ntừ những nhà sáng tạo trên khắp thế giới,{TAG:0e000a0002000000}\n{TAG:0e0028000200040000cd0000}và thậm chí chia sẻ mẫu thiết kế của riêng mình nữa!\n"
    "{TAG:0e0028000000040000cd0000}Điều cuối cùng tôi muốn giới thiệu cho bạn\nlà {TAG:0e000000030002000100}phòng thử đồ{TAG:0e00000003000200ffff}.{TAG:0e000a0002000000} "
    "{TAG:0e0028002200040000cd0000}Nó nằm ở phía trong\ncùng góc bên phải cửa hàng.\n{TAG:0e0028002900040000cd0000}Đây là nơi bạn có thể thử bất kỳ món đồ nào\n"
    "đang được bày bán trong ngày,{TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000} bao gồm tất cả các phiên bản màu sắc.\n{TAG:0e0028002500040000cd0000}Không gian trưng bày có hạn,{TAG:0e000a0001000000} "
    "nên {TAG:0e000000030002000100}phòng thử đồ{TAG:0e00000003000200ffff} cũng là nơi để bạn\nngắm nghía các món đồ mà tụi mình chưa thể trưng ra.\n"
    "{TAG:0e0028000600040000cd0000}Phải đó, {TAG:0e000000030002000100}phòng thử đồ {TAG:0e00000003000200ffff}tiện lắm luôn.{TAG:0e000a00000002002800}\n"
    "{TAG:0e0028002500040000cd0000}Lại còn là cách tuyệt vời để xem tổng thể\nbộ trang phục phối với nhau thế nào nữa.\n"
    "{TAG:0e0028000000040000cd0000}Tôi nghĩ là hết rồi đấy!{TAG:0e000a0002000000} {TAG:0e0028003200040000cd0000}Chà.\n{TAG:0e000a0001000000}Hình như cứ hễ nói về cửa hàng là tôi lại hơi bị lắm lời rồi."
)
REMEDS[('TalkSNpc_USen/hgh/SP_hgh_10_Mydesign.msbt.json', '031')] = (
    "{TAG:0e0028000000040000cd0000}Có vẻ như bạn vẫn chưa nâng cấp\nứng dụng Thiết kế Tùy chỉnh thì phải.{TAG:0e00000004000000}"
    "{TAG:0e0028000600040000cd0000}Điều đó không ảnh hưởng gì đến việc dùng\nmẫu thiết kế Pro bạn vừa lấy đâu—cứ diện\nthoải mái nhé! {TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000}Nhưng{TAG:0e006e0000000000}\n"
    "{TAG:0e0028002900040000cd0000}nếu bạn muốn tự tay tạo ra các thiết kế Pro\ntùy chỉnh của riêng mình, {TAG:0e000a0002000000}{TAG:0e0028001200040000cd0000}bạn sẽ\ncần phải nâng cấp đấy.\n"
    "{TAG:0e0028002500040000cd0000}Bạn có thể đổi Miles tại máy\n{TAG:0e000000030002000100}Nook Stop{TAG:0e00000003000200ffff}{TAG:0e000a0001000000} trong {TAG:0e000000030002000100}Tòa nhà Dịch vụ Cư dân{TAG:0e00000003000200ffff}.{TAG:0e000a0002000000}{TAG:0e0028000600040000cd0000}\nGhé qua xem thử nhé!"
)
REMEDS[('TalkSNpc_USen/hgc/SP_hgc.msbt.json', '038_03')] = (
    "{TAG:0e0028002000040000cd0000}A, {TAG:0e000a0001000000}{TAG:0e006e0001000000}!{TAG:0e000a0002000000} {TAG:0e0028000200040000cd0000}Trông bạn\n"
    "đang say sưa thiết kế hòn đảo\nvui vẻ quá nhỉ.\n{TAG:0e0028000b00040000cd0000}Tôi biết công việc thiết kế cuốn hút đến dường nào,\nnên tôi không muốn làm gián đoạn đâu{TAG:0e006e0000000000}{TAG:0e00000004000000}"
    "{TAG:0e0028002900040000cd0000}Nhưng mà này, {TAG:0e000a0001000000}chiếc mũ bảo hiểm kia có thể\nlàm át mất vẻ đẹp của bộ đồ đấy. {TAG:0e000a0001000000}Nên tôi sẽ chấm điểm\n"
    "trang phục sau khi bạn tháo mũ ra nhé.\n{TAG:0e0028002700040000cd0000}Tôi không ngại chờ đâu. {TAG:0e000a0002000000}Cứ đến tìm\n"
    "tôi khi bạn sẵn sàng nhé.{TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000} Và cảm ơn\nbạn đã giúp đỡ, {TAG:0e006e0001000000}!"
)
REMEDS[('TalkNNpc_USen/B1_Bo/Free/BO_FreeH_Progress.msbt.json', '016')] = (
    "{TAG:0e0028000600040000cd0000}Cậu nghe tin gì chưa?{TAG:0e000a0002000000} Có một {TAG:0e000000030002000100}quán cà phê{TAG:0e00000003000200ffff} trong\n"
    "{TAG:0e000000030002000100}bảo tàng {TAG:0e00000003000200ffff}rồi đấy.{TAG:0e000a0002000000} {TAG:0e0028001500040000cd0000}Có cà phê ngon tuyệt đỉnh\n"
    "với đủ thứ hay ho luôn, {TAG:0e006e0006000000}!{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Đồ ngon lúc nào cũng nằm trong top 5\n"
    "vị yêu thích của tớ,{TAG:0e000a0001000000} nên tớ phải\nqua nghía thử mới được!"
)
REMEDS[('TalkNNpc_USen/B1_Bo/React/BO_React_Watching_Fish.msbt.json', '007')] = (
    "Nhìn xem này! Đuôi màu vàng của {TAG:0e00320000000400000103cd}cá bắp nẻ\ntrông y hệt như em nó đang\nđi đôi giày nhỏ màu vàng vậy!"
)
REMEDS[('TalkNNpc_USen/G4_An/Spot/AN_Spot_Camp_Quest.msbt.json', '201_a')] = (
    "Xem này!"
)
REMEDS[('TalkNNpc_USen/G1_Fu/Free/FU_FreeB_Furniture_Genre.msbt.json', '018')] = (
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028000600040000cd0000}Ai nghĩ ra việc đặt\n"
    "{TAG:0e00320002000000}{TAG:0e007d00000002000000}{TAG:0e000a0001000000}\nngoài này thật là chu đáo quá đi!\n"
    "{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}Giờ thì hễ đi dạo bên ngoài mà muốn tút tát\nlại dung mạo,{TAG:0e000a0001000000}{TAG:0e0028001500040000cd0000} chúng mình có thể soi ngay tại đây rồi."
)
REMEDS[('TalkNNpc_USen/B4_Zk/Select/ZK_Select_Present.msbt.json', '103')] = (
    "{TAG:0e0028002500040000cd0000}Tôi biết chính xác mình sẽ đặt món này\nở đâu rồi.{TAG:0e00000004000000}"
    "{TAG:0e0028003700040000cd0000}Cậu nên đến buổi ra mắt không gian sống\nmới của tôi và ngắm nghía thử nhé!"
)
REMEDS[('TalkNNpc_USen/B4_Zk/React/ZK_React_AfterCoordinateNpcHouse.msbt.json', '005_01')] = (
    "{TAG:0e0028003600040000cd0000}Cảm ơn cậu vì đã làm việc chăm chỉ nhé.{TAG:0e000a0002000000} Tôi nóng lòng\n"
    "muốn thấy thành quả lột xác ngoạn mục\nmà cậu đã mang đến cho ngôi nhà của tôi quá!{TAG:0e00000004000000}{TAG:0e0028000f00040000cd0000}Tôi không thể chờ thêm được nữa!{TAG:0e000a0002000000} Tôi đang ngập tràn\n"
    "trong phấn khích đây! {TAG:0e000a0002000000}{TAG:0e0028003b00040000cd0000}Bọn mình mau vào xem thử đi?!"
)
REMEDS[('TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_BirthdayP_H.msbt.json', '020')] = (
    "{TAG:0e0028001600040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0003000000}! Hướng sự chú ý\ncủa cậu lên{TAG:0e006e0000000000}trần nhà nào!{TAG:0e00000004000000}"
    "{TAG:0e0028001600040000cd0000}BÙM CHÍU! Nhìn xem này!\nĐó là món quà bất ngờ dành cho cậu đấy!"
)
REMEDS[('TalkNNpc_USen/G2_Ge/Approach/GE_ApproachC_Want.msbt.json', '002')] = (
    "{TAG:0e0028000200040000cd0000}Tớ đang đọc bài viết này trên mạng\nvề một trào lưu đang gây sốt trong giới\nâm nhạc hiện nay.{TAG:0e00000004000000}{TAG:0e0028000400040000cd0000}Ai ai cũng sắm một chiếc {TAG:0e00320002000000}\n"
    "{TAG:0e007d00000002000000}\nđặt trong phòng khách cả!{TAG:0e00000004000000}{TAG:0e0028001500040000cd0000}Thật tuyệt khi tất cả thần tượng của tớ\nđều mê mẩn cùng một thứ!{TAG:0e000a0002000000}\nMà tớ thì lúc nào cũng muốn có đồ ngầu!{TAG:0e00000004000000}{TAG:0e0028002200040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0003000000}, cậu nhất định\n"
    "phải đọc bài báo đó đi! Chắc chắn cậu\ncũng sẽ mê tít cho xem!{TAG:0e00000004000000}{TAG:0e0028001d00040000cd0000}KHOAN{TAG:0e000a0002000000} ĐÃ! Đùa tớ đấy à?{TAG:0e0028003b00040000cd0000}{TAG:0e000a0002000000}\n"
    "Cậu đang có một chiếc bên mình sao?\nTHẬT Á?! NGAY BÂY GIỜ LUÔN?!"
)
REMEDS[('TalkNNpc_USen/G2_Ge/OneRoom/GE_Facility_Cafe.msbt.json', '026')] = (
    "{TAG:0e0028002000040000cd0000}Hả?{TAG:0e000a00000002002800} Cậu không đủ Poki rồi!{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Tớ cũng từng bị thế này rồi. Quên\n"
    "kiểm tra ví trước khi tung tăng đi\nshopping. {TAG:0e0028001400040000cd0000}Đừng lo! Chuyện thường tình thôi mà!\n"
    "{TAG:0e0028002200040000cd0000}Lúc nào rủng rỉnh Poki thì nhớ\nquay lại nha, {TAG:0e006e0006000000}!"
)

# 7. calque_technically (27 items)
REMEDS[('TalkSNpc_USen/rco/SP_rco_02_Loan.msbt.json', '004')] = (
    "{TAG:0e0028002100040000cd0000}Xin chúc mừng cậu!{TAG:0e000a00000002002800}{TAG:0e0028000700040000cd0000} Cậu đã trở thành chủ nhân\n"
    "hãnh diện của một ngôi nhà rộng rãi sang trọng,\nđã trả dứt điểm toàn bộ khoản vay!\n"
    "{TAG:0e0028003500040000cd0000}Tôi khó mà tưởng tượng được niềm vui và\nsự hài lòng ngập tràn trong lòng cậu lúc này.{TAG:0e000a0002000000}\nThật sự đấy, còn gì tuyệt hơn thế nữa, hm?\n"
    "{TAG:0e0028000d00040000cd0000}À thì{TAG:0e006e0000000000}tôi nghĩ cậu hoàn toàn có thể cơi nới\nthêm một phòng nữa. {TAG:0e000a0002000000}Tính ra thì như vậy\nsẽ còn tuyệt vời hơn nữa đấy chứ{TAG:0e006e0000000000}\n"
    "{TAG:0e0028001200040000cd0000}Ôi, đừng bận tâm lời tôi nhé. {TAG:0e000a0002000000}Chỉ là thói quen nghề nghiệp\nkhó bỏ thôi mà.{TAG:0e00000004000000}{TAG:0e0028000500040000cd0000}Nhưng CỨ đến gặp tôi nếu cậu thấy\nhứng thú với ý tưởng đó nhé{TAG:0e006e0000000000}"
)
REMEDS[('TalkSNpc_USen/PublicAnnouncement/SP_PublicAnnouncement_01_Sza.msbt.json', '803')] = (
    "{TAG:0e0028000d00040000cd0000}Dù tính đúng ra thì\nngày mới đã điểm rồi, {TAG:0e000a0002000000}{TAG:0e0028001a00040000cd0000}và dĩ nhiên là{TAG:0e006e0000000000}"
)
REMEDS[('TalkSNpc_USen/spn/SP_spn_02_Commune.msbt.json', '021')] = (
    "{TAG:0e0028000200040000cd0000}Chào bạn hiền!{TAG:0e000a0002000000} Mừng bạn quay trở lại {TAG:0e000000030002000100}Đảo Harv{TAG:0e00000003000200ffff}. "
    "{TAG:0e000a00000002002800}{TAG:0e0028000d00040000cd0000}Hay đúng ra thì đây là một\nquần đảo nhỉ? {TAG:0e000a00000002002800}Quần đảo của Harv?"
)
REMEDS[('TalkNNpc_USen/G4_An/Free/AN_FreeC_RoomG.msbt.json', '006')] = (
    "{TAG:0e0028000200040000cd0000}Chị rất thích khi được bạn bè rủ rê ghé chơi.{TAG:0e000a00000002002800}\n"
    "{TAG:0e0028003700040000cd0000}Dù nói thẳng ra là chị đang đột kích\nkhông báo trước đây này, {TAG:0e006e0005000000}{TAG:0e006e0000000000}"
)
REMEDS[('TalkNNpc_USen/G4_An/Free/AN_FreeD_RumorP_Favorite.msbt.json', '103_11')] = (
    "{TAG:0e0028001b00040000cd0000}{TAG:0e000a0002000000}Em là đầu bếp á? {TAG:0e000a0002000000}Ngầu đét luôn! {TAG:0e000a0002000000}Em\n"
    "biết đấy, bản thân chị cũng có chút khiếu làm bếp đấy nhé.{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}Hoặc ít nhất là chị thích nghĩ thế.{TAG:0e000a00000002002800} "
    "{TAG:0e0028003200040000cd0000}Làm cháy\nđồ ăn thì về lý vẫn tính là nấu nướng mà, đúng không?"
)
REMEDS[('TalkNNpc_USen/G1_Fu/OneRoom/FU_FacilityEvent_School.msbt.json', '107_01')] = (
    "{TAG:0e0028002500040000cd0000}Màu xanh cây lá sẽ mang lại cảm giác dễ chịu,\n"
    "dù xét đúng ra thì chưa phải\nmùa để hoa nở rộ.\n"
    "{TAG:0e0028000200040000cd0000}Bạn hãy thử chăm sóc nó và cảm nhận\ntâm trạng của mình xem sao nhé, {TAG:0e006e0006000000}."
)
REMEDS[('TalkNNpc_USen/G3_Ot/OneRoom/OT_Facility_Cafe.msbt.json', '011_05')] = (
    "{TAG:0e0014000200020006cd}{TAG:0e0028003900040000cd0000}Đúng thế, tính theo danh nghĩa thì {TAG:0e0073000100020000cd} là\n"
    "đồng nghiệp. {TAG:0e000a0002000000}{TAG:0e0028000500040000cd0000}Nhưng chị thích xem\n"
    "{TAG:0e003200070010000600680069006d000600680065007200} như một thực tập sinh hơn{TAG:0e006e0000000000}"
)
REMEDS[('TalkNNpc_USen/B4_Zk/Free/ZK_FreeF_NewYear_Zodiac.msbt.json', '002')] = (
    "{TAG:0e0028002500040000cd0000}Đã đến lúc tôi tỏa sáng rồi{TAG:0e006e0000000000}{TAG:0e000a0002000000} {TAG:0e0028001800040000cd0000}Năm\n"
    "con Trâu đấy, {TAG:0e006e0003000000}!{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Hoặc là Năm của {TAG:0e006e000a000000} như\n"
    "tôi vẫn hằng nghĩ.{TAG:0e00000004000000}{TAG:0e0028000500040000cd0000}Vì dẫu tính ra tôi không phải là Trâu,\n"
    "nhưng tôi cũng xứng đáng có riêng một năm mang tên mình chứ, đúng không?"
)
REMEDS[('TalkNNpc_USen/B4_Zk/Free/ZK_FreeC_FurnitureN_Genre.msbt.json', '004')] = (
    "{TAG:0e0028000d00040000cd0000}Tính ra thì tôi đâu CẦN đồng hồ làm gì,\n"
    "khi mà cả hòn đảo này sống chẳng màng thời gian{TAG:0e006e0000000000}{TAG:0e00000004000000}"
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028001800040000cd0000}Nhưng chiếc {TAG:0e007d00000002000000} của tôi\n"
    "lại quá đỗi phong cách!{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}"
    "{TAG:0e0028002600040000cd0000}Đó chẳng phải là điều quan trọng nhất sao?{TAG:0e000a0004000000}\n"
    "{TAG:0e0028002700040000cd0000}Câu trả lời là không, nhưng cứ để tôi\ntự huyễn hoặc bản thân đi nhé!"
)
REMEDS[('TalkNNpc_USen/B4_Zk/Free/ZK_FreeC_FurnitureN_Genre.msbt.json', '027')] = (
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028000200040000cd0000}Ồ, tôi thấy cậu đã diện kiến bé cưng\n"
    "{TAG:0e007d00000002000000} của tôi rồi đấy à!{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}"
    "{TAG:0e0028002900040000cd0000}Nói đúng ra thì nhà tôi không phải là viện\nbảo tàng. {TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000}Nhưng khi trưng bày những sinh vật kỳ lạ\n"
    "thế này, nó cũng mang đậm tính giáo dục đấy.{TAG:0e00000004000000}{TAG:0e0028003500040000cd0000}Chỉ là đừng có lục lọi trong tủ quần áo\n"
    "của tôi nhé, kẻo cậu lại biết QUÁ nhiều đấy.{TAG:0e000a00000002002800}\n{TAG:0e0028000b00040000cd0000}Ha{TAG:0e006e0000000000}HA{TAG:0e006e0000000000}"
)
REMEDS[('TalkNNpc_USen/B4_Zk/Free/ZK_FreeA_ClothesN.msbt.json', '003_01')] = (
    "{TAG:0e0028000500040000cd0000}Có nhận ra điều gì quen thuộc không?{TAG:0e000a0004000000} {TAG:0e0028001800040000cd0000}Tôi đang mặc\n"
    "{TAG:0e007d000600020000cd} của cậu đấy!{TAG:0e00000004000000}{TAG:0e0028003500040000cd0000}À thì, tính đúng ra giờ là của \"tôi\" rồi nhỉ.{TAG:0e000a0002000000}\n"
    "Tôi đang trân trọng món đồ của cậu rất chu đáo,\nnhư cậu có thể thấy đấy."
)
REMEDS[('TalkNNpc_USen/B4_Zk/Free/ZK_FreeA_ClothesN.msbt.json', '104_01')] = (
    "{TAG:0e0028003500040000cd0000}Nhìn này, {TAG:0e006e0003000000}. {TAG:0e000a0002000000}Hãy chiêm ngưỡng\n"
    "bộ {TAG:0e007d000500020000cd} tráng lệ\ncủa tôi đi!\n"
    "{TAG:0e0028001800040000cd0000}Bộ cánh này xét đúng ra đáp ứng chuẩn mực\ntrang phục ở mọi nơi trên thế giới, nên tôi\ncó thể đường đường chính chính đi khắp chốn."
)
REMEDS[('TalkNNpc_USen/B4_Zk/Free/ZK_FreeA_AlwaysA.msbt.json', '052')] = (
    "{TAG:0e0028002900040000cd0000}Tôi dùng một loại dầu gội đặc biệt thấm sâu\nvào da đầu và KÍCH THÍCH các nang tóc\nphải vào nếp đàng hoàng.{TAG:0e00000004000000}"
    "{TAG:0e0028000d00040000cd0000}Nói thẳng ra thì nó giống dầu máy\nhơn là dầu gội. {TAG:0e000a00000002002800}{TAG:0e0028001800040000cd0000}Nhưng luật lệ thông thường\n"
    "làm sao áp dụng lên mái tóc CỦA TÔI được, {TAG:0e006e0005000000}!"
)
REMEDS[('TalkNNpc_USen/B4_Zk/Free/ZK_FreeA_AlwaysA.msbt.json', '061')] = (
    "{TAG:0e0028002000040000cd0000}Tôi á?{TAG:0e000a00000002002800} {TAG:0e0028003500040000cd0000}Tôi chỉ chăm chỉ tập gym thôi.{TAG:0e000a0002000000} Cơ thể tôi là một\n"
    "ngôi đền ngập tràn những bức tượng của chính mình.{TAG:0e000a0002000000}\nVà những bức tượng ấy ĐƯỢC TẠC TỈ MỈ.{TAG:0e00000004000000}"
    "{TAG:0e0028000500040000cd0000}Nói đúng ra thì tôi đâu có bảo các bức tượng\nđược tạc theo hình dáng nào đâu. {TAG:0e000a0002000000}Kẽ hở\n"
    "trong giới thể hình đấy! {TAG:0e000a0002000000}{TAG:0e0028001400040000cd0000}Ha HA!"
)
REMEDS[('TalkNNpc_USen/B4_Zk/GEvent/ZK_GEvent_BirthdayP.msbt.json', '018')] = (
    "{TAG:0e0028001a00040000cd0000}Khoan đã{TAG:0e006e0000000000}cậu đang tặng tôi chiếc\n"
    "bánh cupcake từ bữa tiệc đấy à?{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Thế thì{TAG:0e006e0000000000}tính ra đây chính là\n"
    "bữa tiệc hậu sinh nhật rồi còn gì nữa, đúng không?"
)
REMEDS[('TalkNNpc_USen/B4_Zk/Quest/ZK_Quest_VisitN_Home.msbt.json', '007')] = (
    "{TAG:0e0028002e00040000cd0000}{TAG:0e006e0000000000}Khòòòò... khòòò?{TAG:0e000a00000002002800} Hửm?{TAG:0e00000004000000}"
    "{TAG:0e0028001a00040000cd0000}Ôi!{TAG:0e000a0001000000} {TAG:0e00320003000000}{TAG:0e006e0003000000}?! {TAG:0e000a0002000000}"
    "{TAG:0e0028001200040000cd0000}Tôi đoán là\ntính ra cậu vẫn được mời vào mà{TAG:0e006e0000000000}"
)
REMEDS[('TalkNNpc_USen/B4_Zk/Quest/ZK_Quest_VisitN_Trade.msbt.json', '107')] = (
    "{TAG:0e0028001a00040000cd0000}Vậy là, {TAG:0e006e0000000000}tính ra tôi sẽ đưa cho cậu\n"
    "món {TAG:0e007d00000002000000}{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}để đổi lấy món\n"
    "{TAG:0e006e0000000000}{TAG:0e006e0000000000}{TAG:0e007d00000002000000}{TAG:0e006e0000000000} của cậu đấy à?{TAG:0e00000004000000}"
    "{TAG:0e0028003a00040000cd0000}Cậu CÓ CHẮC CHẮN không đấy? {TAG:0e000a0002000000}Tôi thực sự\nrất thích món {TAG:0e007d00000002000000} CỦA TÔI đấy!"
)
REMEDS[('TalkNNpc_USen/B4_Zk/Quest/ZK_Quest_VisitP_Home.msbt.json', '013')] = (
    "{TAG:0e0028002300040000cd0000}Tính đúng ra thì tôi không hề đến muộn nhé.{TAG:0e000a0002000000} Ồ, và\nchúc buổi tối tốt lành!"
)
REMEDS[('TalkNNpc_USen/B4_Zk/OneRoom/ZK_Facility_Restaurant.msbt.json', '512_03')] = (
    "{TAG:0e0014000200020006cd}{TAG:0e0028002400040000cd0000}Xin lỗi, bồi bàn! {TAG:0e000a0002000000}Cậu có thể mời\n"
    "bếp trưởng qua bàn tôi được không? {TAG:0e000a0002000000}{TAG:0e0028000300040000cd0000}Tôi phải đích thân\n"
    "gửi lời khen ngợi đến họ mới được!{TAG:0e00000004000000}{TAG:0e0028001f00040000cd0000}Ồ, cậu không làm việc ở đây à! {TAG:0e000a00000002002800}Nhưng mà{TAG:0e006e0000000000}{TAG:0e0028001e00040000cd0000}\n"
    "về lý thì điều đó đâu ngăn cản cậu\nlàm điều đó giúp tôi chứ{TAG:0e006e0000000000}"
)
REMEDS[('TalkNNpc_USen/B4_Zk/Dream/ZK_Dream_Field.msbt.json', '004_03')] = (
    "{TAG:0e0028003900040000cd0000}Vậy nếu đây thật sự chỉ là mơ, thì xét theo luật\ntôi đâu có bị ràng buộc bởi thỏa thuận bảo mật\nnào đâu đúng không?\n"
    "{TAG:0e0028000700040000cd0000}Tuyệt quá! {TAG:0e000a0002000000}Thế thì tôi có thể bật mí cho cậu về\ncông thức {TAG:0e0087000300020000cd} độc quyền của tôi rồi."
)
REMEDS[('TalkNNpc_USen/B4_Zk/React/ZK_React_Sad.msbt.json', '205')] = (
    "{TAG:0e0028000d00040000cd0000}Trông cậu chẳng có vẻ gì là ăn năn cả,\nnhưng dù sao vừa rồi cậu cũng đã nhận sai với tôi rồi,\nnên là{TAG:0e006e0000000000}\n"
    "{TAG:0e0028001700040000cd0000}Tôi sẽ cho chuyện cũ trôi vào dĩ vãng.\n{TAG:0e000a0002000000}Này, bọn mình lại làm bạn tốt của nhau\nnhé,{TAG:0e000a0002000000} {TAG:0e006e0005000000}!"
)
REMEDS[('TalkNNpc_USen/B4_Zk/Spot/ZK_Spot_MysteryTour.msbt.json', '010_01')] = (
    "{TAG:0e0028000d00040000cd0000}Tôi nên luyện tập cách quyến rũ cư dân\nở {TAG:0e006e0009000000} mới được.{TAG:0e000a0002000000}{TAG:0e0028000600040000cd0000} Chỉ mất\nmột phút thôi, {TAG:0e006e0005000000}.\n"
    "{TAG:0e0028001a00040000cd0000}{TAG:0e000000020002004b00}Thật á?{TAG:0e000a0002000000} Tôi cũng mê {TAG:0e0087000800020000cd} lắm đấy!{TAG:0e000a0004000000}\n"
    "{TAG:0e0028003500040000cd0000}Tôi tự thấy mình là người biết tuốt.{TAG:0e000a0004000000} {TAG:0e0028002600040000cd0000}Cậu có biết\nquả bơ xét về mặt thực vật học thực ra là một loại quả mọng không?{TAG:0e000a0002000000}{TAG:0e000000020002006400}\n"
    "{TAG:0e000000030002000400}{TAG:0e0028002000040000cd0000}{TAG:0e00000003000200ffff}Này! Cậu đang đứng nghe lỏm tôi\ntập trò chuyện xã giao đấy à?{TAG:0e000a00000002002800}\n{TAG:0e0028001200040000cd0000}Ngại chết đi được!"
)
REMEDS[('TalkNNpc_USen/B2_Ha/Free/HA_FreeD_RumorP_Favorite.msbt.json', '105_08')] = (
    "{TAG:0e0028000200040000cd0000}Chuẩn luôn! {TAG:0e000a0002000000}Ngày xả cân nửa năm một lần của tớ\nsao có thể trọn vẹn nếu thiếu đi một\ntô kem bự chảng được chứ. {TAG:0e000a0002000000}Lựa chọn sáng suốt đấy!{TAG:0e00000004000000}"
    "{TAG:0e0028000000040000cd0000}Một câu hỏi mang tính triết học nhé.{TAG:0e000a00000002002800} {TAG:0e0028002600040000cd0000}Nếu tớ ăn\nquá nhiều rồi bị đau bụng quằn quại, {TAG:0e000a0002000000}thì\nvề lý vẫn tính là một bài tập cơ bụng đúng không?"
)
REMEDS[('TalkNNpc_USen/B2_Ha/Free/HA_FreeA_ClothesP.msbt.json', '304')] = (
    "{TAG:0e0028001a00040000cd0000}Oa, tớ không biết là cậu cũng chơi bóng đấy!{TAG:0e000a0002000000}\n"
    "{TAG:0e0028003500040000cd0000}Hồi xưa tớ cũng từng là một chân cầu thủ cừ khôi,\ncậu biết mà.{TAG:0e00000004000000}{TAG:0e0028000f00040000cd0000}Tớ chơi ở vị trí nào á? {TAG:0e000a0002000000}Ừmmm{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028003200040000cd0000}\n"
    "À thì, nói đúng ra tớ là người bưng nước cho cả đội {TAG:0e006e000f00020000cd}. {TAG:0e000a0002000000}Lại kiêm chân sút bóng nữa."
)
REMEDS[('TalkNNpc_USen/B2_Ha/HotelGuest/HA_HotelGuest.msbt.json', '95001_01')] = (
    "{TAG:0e0028000d00040000cd0000}Vậy đây là phòng VIP của tớ sao{TAG:0e006e0000000000}\n"
    "Chà, ở đây tớ đúng là cảm thấy mình \"Rất Quan Trọng\"\nthật đấy, {TAG:0e006e0006000000}!{TAG:0e00000004000000}{TAG:0e0028003b00040000cd0000}Và cậu bảo tớ có thể dùng căn phòng này\n"
    "để làm bất cứ điều gì tớ muốn, đúng không?{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Tin vui đây! {TAG:0e000a0002000000}Bài tập jump squat đeo tạ\n"
    "về lý hoàn toàn được tính là một phần\ncủa \"bất cứ điều gì\" đấy nhé!"
)
REMEDS[('TalkNNpc_USen/B3_Ko/React/KO_React_MoveOut.msbt.json', '007')] = (
    "{TAG:0e0028002600040000cd0000}Bác với cháu chưa từng gặp nhau bao giờ đúng không?{TAG:0e000a0004000000}\n"
    "{TAG:0e0028002200040000cd0000}À, bác tên là {TAG:0e006e000a000000}.{TAG:0e000a0002000000}\nRất vui được gặp cháu, nhóc con.\n"
    "{TAG:0e0028000b00040000cd0000}Thực ra thì chuyện này hơi khó xử một chút.{TAG:0e000a0002000000}\n"
    "Thấy đấy, nói đúng ra thì bác sắp dọn đi hẳn rồi.\n{TAG:0e000a0002000000}Ờ thì{TAG:0e006e0000000000}ngay ngày mai.\n"
    "{TAG:0e0028001200040000cd0000}Vậy nên vừa xin chào lại vừa phải tạm biệt\ncùng một lúc.{TAG:0e000a0002000000} Bác đoán là không còn cách nào\nnhanh gọn hơn thế nữa đâu.{TAG:0e000a0002000000} {TAG:0e0028001400040000cd0000}Gahaha!"
)
REMEDS[('TalkNNpc_USen/B3_Ko/React/KO_React_MoveOut.msbt.json', '007_01')] = (
    "{TAG:0e0028002600040000cd0000}Bác với cháu chưa từng gặp nhau bao giờ đúng không?{TAG:0e000a0004000000}\n"
    "{TAG:0e0028002200040000cd0000}À, bác tên là {TAG:0e006e000a000000}.{TAG:0e000a0002000000}\nRất vui được gặp cháu, nhóc con.\n"
    "{TAG:0e0028000b00040000cd0000}Thực ra thì chuyện này hơi khó xử một chút.{TAG:0e000a0002000000}\n"
    "Thấy đấy, nói đúng ra thì bác sắp dọn đi hẳn rồi.\n{TAG:0e000a0002000000}Ờ thì{TAG:0e006e0000000000}ngay ngày mai.\n"
    "{TAG:0e0028002900040000cd0000}Và bác đã biết mình sẽ đi đâu rồi,\nnên có cố can ngăn bác đổi ý cũng vô ích thôi.{TAG:0e000a0002000000} Bác bướng lắm đấy!{TAG:0e00000004000000}"
    "{TAG:0e0028002200040000cd0000}Dù sao thì cũng giữ gìn sức khỏe nhé, {TAG:0e006e0005000000}.{TAG:0e000a0002000000}\nHẹn gặp lại khi có dịp."
)

TAG_RE = re.compile(r'\{TAG:[0-9a-fA-F]+\}')

print(f"Total defined in REMEDS: {len(REMEDS)} / {len(items)}")
errors = 0
for it in items:
    key = (it['file'], it['label'])
    if key not in REMEDS:
        print(f"MISSING: {key}")
        errors += 1
        continue
    new_dst = REMEDS[key]
    src_tags = TAG_RE.findall(it['src'])
    new_tags = TAG_RE.findall(new_dst)
    if src_tags != new_tags:
        print(f"TAG MISMATCH in {key}:")
        print(f"  src: {src_tags}")
        print(f"  new: {new_tags}")
        errors += 1

if errors == 0:
    print("ALL 96 ITEMS VERIFIED WITH 100% EXACT TAG MATCHES!")
    out_list = []
    for it in items:
        key = (it['file'], it['label'])
        out_list.append({
            'file': it['file'],
            'label': it['label'],
            'src': it['src'],
            'old_dst': it['dst'],
            'new_dst': REMEDS[key],
            'rule': it['rule']
        })
    with open('tools/milestone_round2_remediations_clean.json', 'w', encoding='utf-8') as f:
        json.dump(out_list, f, ensure_ascii=False, indent=2)
    print("Saved clean remediations to tools/milestone_round2_remediations_clean.json")
else:
    print(f"Total errors: {errors}")
