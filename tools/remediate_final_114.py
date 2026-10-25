import json
import re
import os

REMEDIATIONS = {}

# ==========================================
# 1. B4_Zk (Smug: tôi - cậu, lãng tử, quý ông)
# ==========================================
REMEDIATIONS[("TalkNNpc_USen/B4_Zk/Free/ZK_FreeA_AlwaysB.msbt.json", "012")] = (
    '{TAG:0e0028002500040000cd0000}Thế nên, đi xem phim là một ý tưởng\n'
    'tuyệt vời nếu cậu không muốn mở lời\n'
    'với bất kỳ ai.\n'
    '{TAG:0e0028001b00040000cd0000}Mà cậu có thể đi cùng một nhóm đông\n'
    'bao nhiêu tùy thích nhé!{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Cái khó là thuyết phục mọi người\n'
    'bỏ tiền ra mua vé xem bộ phim "Cuộc Tấn Công\n'
    'Của {TAG:0e00320004000000}{TAG:0e0087000500020000cd} Hạt Nhân" cơ.'
)

REMEDIATIONS[("TalkNNpc_USen/B4_Zk/Free/ZK_FreeD_RumorP_Favorite.msbt.json", "105_03")] = (
    "{TAG:0e0028001a00040000cd0000}Thật kỳ lạ làm sao. Tôi cũng mê\n"
    "truyện tranh viễn tưởng lắm đấy!{TAG:0e000a00000002002800}{TAG:0e0028000700040000cd0000} Ngầu đét\n"
    "phải không, {TAG:0e006e0005000000}?{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Tôi không rõ mình thích điều gì hơn{TAG:0e000a00000002002800}—kịch tính\n"
    "huyền bí và dàn nhân vật sống động\n"
    "mà thể loại viễn tưởng mang lại{TAG:0e006e0000000000}\n"
    "Hay là cơ hội trốn thoát khỏi{TAG:0e0028002a00040000cd0000}\n"
    "chuỗi ngày chụp ảnh tự sướng triền miên\n"
    "và trò hề mạng xã hội mà đời tôi đang vướng phải.\n"
    "{TAG:0e0028001400040000cd0000}HAHA! {TAG:0e000a00000002002800}Đùa tí thôi!{TAG:0e000a00000002002800} {TAG:0e0028000300040000cd0000}Tôi YÊU cuộc đời mình lắm chứ!\n"
    "{TAG:0e0028001500040000cd0000}Haha, lừa được cậu một vố ngon lành rồi nhé?{TAG:0e000a00000002002800}\n"
    "{TAG:0e0028000700040000cd0000}Ôi, {TAG:0e006e0003000000}. Thật là ngây thơ dễ tin người!"
)

REMEDIATIONS[("TalkNNpc_USen/B4_Zk/Free/ZK_FreeD_RumorP_Action.msbt.json", "112")] = (
    "{TAG:0e0028000500040000cd0000}Có một bé {TAG:0e0087000200020000cd} mách với tôi rằng\n"
    "dạo gần đây cậu rất chăm chỉ\n"
    "tưới hoa cỏ quanh đây.\n"
    "{TAG:0e0028003100040000cd0000}Tôi có thể mường tượng ra ngay{TAG:0e006e0000000000} Cảnh nghiêng\n"
    "bình tưới nước chầm chậm như phim quay chậm,\n"
    "từng giọt nước long lanh lấp lánh dưới ánh mặt trời{TAG:0e006e0000000000}\n"
    "{TAG:0e0028003600040000cd0000}Lần tới nhớ báo trước cho tôi một tiếng,\n"
    "tôi sẽ thuê hẳn một đạo diễn hình ảnh đến quay nhé."
)

REMEDIATIONS[("TalkNNpc_USen/B4_Zk/Free/ZK_FreeE_Snpc.msbt.json", "002")] = (
    "{TAG:0e0028000200040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0001000000}{TAG:0e000a0002000000}! Đoán xem nào!{TAG:0e00000004000000}{TAG:0e000000030002000300}{TAG:0e0028002900040000cd0000}K.K.{TAG:0e00000003000200ffff}—{TAG:0e000a0002000000}chính là{TAG:0e000000030002000300} K.K. Slider huyền thoại{TAG:0e00000003000200ffff}—sẽ biểu\n"
    "diễn tại quảng trường sự kiện hôm nay đấy.{TAG:0e000a0002000000}\n"
    "{TAG:0e0028001600040000cd0000}Cả ngày luôn nhé!\n"
    "{TAG:0e0028001b00040000cd0000}Và nghe này!{TAG:0e000a0002000000}{TAG:0e0028001500040000cd0000} Sau khi mặt trời lặn,\n"
    "anh ấy sẽ bắt đầu nhận yêu cầu bài hát từ khán giả!{TAG:0e00000004000000}{TAG:0e0028003500040000cd0000}Nên hiển nhiên rồi,{TAG:0e000a0002000000} giới mộ điệu sành điệu nhất\n"
    "đều sẽ tề tựu ở đó cả."
)

REMEDIATIONS[("TalkNNpc_USen/B4_Zk/GEvent/ZK_GEvent_BirthdayP.msbt.json", "001")] = (
    "{TAG:0e0028002000040000cd0000}Yo! {TAG:0e000a0002000000}Chúc mừng sinh nhật! {TAG:0e000a00000002002800}{TAG:0e0028001800040000cd0000}Có chúc bao nhiêu lần\n"
    "cũng không đủ vì hôm nay cậu\n"
    "chính là ngôi sao rực rỡ nhất trần đời."
)

REMEDIATIONS[("TalkNNpc_USen/B4_Zk/GEvent/ZK_GEvent_BirthdayP.msbt.json", "015")] = (
    "{TAG:0e0028002000040000cd0000}Yo! {TAG:0e000a0002000000}Chúc mừng sinh nhật! {TAG:0e000a00000002002800}{TAG:0e0028001800040000cd0000}Có chúc bao nhiêu lần\n"
    "cũng không đủ vì hôm nay cậu chính là\n"
    "ngôi sao rực rỡ nhất trần đời."
)

REMEDIATIONS[("TalkNNpc_USen/B4_Zk/GEvent/ZK_GEvent_BirthdayN_H.msbt.json", "073")] = (
    '{TAG:0e0028003900040000cd0000}Cậu vừa đặt chân{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028001800040000cd0000}đến bữa tiệc\n'
    'sinh nhật của El {TAG:0e006e000a000000}!{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Tiếng Tây Ban Nha có nghĩa là "Bản Toạ Đây"!{TAG:0e000a00000002002800}\n'
    '{TAG:0e0028001200040000cd0000}{TAG:0e006e0000000000}Bởi vì tôi chính là {TAG:0e006e000a000000}.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Dù sao thì, hãy cứ thỏa sức quẩy hết mình\n'
    'và tận hưởng bữa tiệc đi nào!'
)

REMEDIATIONS[("TalkNNpc_USen/B4_Zk/Quest/ZK_Quest_VisitP_Layout.msbt.json", "014")] = (
    "{TAG:0e0028001a00040000cd0000}Chà, căn phòng này!{TAG:0e000a0002000000} Nó thật là{TAG:0e006e0000000000} Từ duy nhất\n"
    "có thể diễn tả chính là {TAG:0e006e0005000000}.{TAG:0e000a0002000000}\n"
    "{TAG:0e0028001800040000cd0000}Chuẩn chỉnh phong cách {TAG:0e006e0005000000}!"
)

REMEDIATIONS[("TalkNNpc_USen/B4_Zk/HotelGuest/ZK_HotelGuest.msbt.json", "002_03")] = (
    "{TAG:0e0028001a00040000cd0000}Ồ! {TAG:0e000a0002000000}Cậu là {TAG:0e006e0001000000},\n"
    "đúng không?{TAG:0e000a0002000000} Chính là {TAG:0e006e0001000000}!{TAG:0e00000004000000}{TAG:0e0028002100040000cd0000}Phải rồi! Là tôi đây, {TAG:0e006e000a000000}!{TAG:0e000a00000002002800} {TAG:0e0028002900040000cd0000}Tôi\n"
    "đã trở lại đảo {TAG:0e006e0008000000}, nhưng lần này\n"
    "với tư cách là một du khách bình thường.{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}À, đùa ai thế nhỉ.{TAG:0e000a00000002002800} {TAG:0e0028003500040000cd0000}Kế hoạch\n"
    "kỳ nghỉ của tôi thì làm sao có thể tầm thường\n"
    "được chứ, {TAG:0e006e0006000000}!"
)

REMEDIATIONS[("TalkNNpc_USen/B4_Zk/HotelGuest/ZK_HotelGuest.msbt.json", "571_03")] = (
    "{TAG:0e0028001700040000cd0000}Chúc mừng Ngày Lễ Đồ Chơi! {TAG:0e000a0002000000}Cậu biết đấy,{TAG:0e000a0002000000} tôi luôn\n"
    "hy vọng một điều gì đó {TAG:0e0028003700040000cd0000}thần kỳ sẽ\n"
    "đến với mình vào Ngày Lễ Đồ Chơi.{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Và giờ tôi đang ở đây, đứng cạnh cậu\n"
    "ngay trên đảo {TAG:0e006e0008000000} này.{TAG:0e00000004000000}{TAG:0e0028001a00040000cd0000}{TAG:0e000a0002000000}Có khi chính cậu là phép màu\n"
    "Ngày Lễ Đồ Chơi của tôi đấy, {TAG:0e006e0006000000}!{TAG:0e000a0001000000}{TAG:0e0028000600040000cd0000}"
)

REMEDIATIONS[("TalkNNpc_USen/B4_Zk/React/ZK_React_First_Acquaintance.msbt.json", "412_03")] = (
    "{TAG:0e0028000d00040000cd0000}Vậy là cậu đến từ {TAG:0e006e0008000000},\n"
    "đúng không?{TAG:0e000a00000002002800} {TAG:0e0028001c00040000cd0000}Và cậu không nhớ ra tôi sao?{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Chắc là lần đầu gặp nhau ở đảo\n"
    "{TAG:0e0073000200020000cd} tôi chưa tạo đủ ấn tượng sâu sắc rồi{TAG:0e006e0000000000}\n"
    "{TAG:0e0028003500040000cd0000}Thôi được rồi, tôi sẽ không để cậu quên\n"
    "lần nữa đâu.{TAG:0e000a0002000000}{TAG:0e0028001800040000cd0000} Tôi là {TAG:0e006e000a000000}! {TAG:0e000a0003000000}Đúng thế{TAG:0e006e0000000000} chính là {TAG:0e006e000a000000} danh tiếng!"
)

REMEDIATIONS[("TalkNNpc_USen/B4_Zk/React/ZK_React_First_Acquaintance.msbt.json", "302_03")] = (
    "{TAG:0e0028001a00040000cd0000}Ồ! Cậu đó hả, {TAG:0e006e0003000000}?{TAG:0e000a0002000000}\n"
    "{TAG:0e0028002500040000cd0000}Chắc chắn rồi!{TAG:0e000a0002000000} Dù ở đâu tôi cũng nhận ra cậu\n"
    "ngay mà, {TAG:0e006e0006000000}.\n"
    "{TAG:0e0028003500040000cd0000}Tôi cá là cậu đang thắc mắc {TAG:0e006e000a000000}\n"
    "đình đám đang làm gì ở đây đúng không{TAG:0e006e0000000000}\n"
    "{TAG:0e0028003600040000cd0000}Tôi dọn về đây rồi!\n"
    "{TAG:0e0028002900040000cd0000}Sau khi chúng ta trò chuyện ở {TAG:0e000000030002000100}khu cắm trại{TAG:0e00000003000200ffff} trên\n"
    "{TAG:0e006e0020000000} này, tôi cứ vương vấn mãi\n"
    "về đảo {TAG:0e006e0009000000}.\n"
    "{TAG:0e0028000200040000cd0000}Nên tôi thu dọn bộ sưu tập {TAG:0e0087000500020000cd}\n"
    "cao cấp của mình và voilà!{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Sớm gặp lại nhau nhé, tôi sẽ kể cho\n"
    "cậu nghe hết về những đam mê khác của tôi!"
)

REMEDIATIONS[("TalkNNpc_USen/B4_Zk/Spot/ZK_Spot_Cafe_Normal.msbt.json", "202")] = (
    "{TAG:0e0028000300040000cd0000}Không gì có thể sánh bằng tách cà phê\n"
    "{TAG:0e000000030002000300}Brewster{TAG:0e00000003000200ffff} buổi sáng, để tôi nói\n"
    "cho cậu nghe nhé, {TAG:0e006e0005000000}.{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Nhất là không đời nào bằng tách buổi tối\n"
    "do {TAG:0e006e000a000000} pha đâu.{TAG:0e00000004000000}{TAG:0e0028000500040000cd0000}Món đó không có thật đâu, nhưng nếu có,\n"
    "nó sẽ là {TAG:0e0087000100020000cd} pha trộn\n"
    "với {TAG:0e0087000100020001cd} đấy, {TAG:0e006e0005000000}."
)

REMEDIATIONS[("TalkNNpc_USen/B4_Zk/Spot/ZK_Spot_Cafe_Amiibo.msbt.json", "003_03")] = (
    "{TAG:0e0028002200040000cd0000}{TAG:0e000a0002000000}Chào người quen nhé.{TAG:0e000a00000002002800} {TAG:0e0028003200040000cd0000}Ừ, ừ{TAG:0e006e0000000000} Chính là {TAG:0e006e000a000000}\n"
    "đích thực đây chứ ai.{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Cơ mà, cà phê ở đây thế nào?{TAG:0e000a0002000000} Có hảo hạng\n"
    "không?{TAG:0e000a0002000000} Vì nếu có một loại cà phê tôi chuộng,\n"
    "thì đó ắt phải là cà phê tuyệt hảo rồi."
)

# ==========================================
# 2. G3_Ot (Snooty: tôi - cậu/cưng, quý phái, sành điệu)
# ==========================================
REMEDIATIONS[("TalkNNpc_USen/G3_Ot/Free/OT_FreeD_RumorOP_Favorite.msbt.json", "060_02")] = (
    "{TAG:0e0028002000040000cd0000}Ôi trời! Tiếc thật đó, {TAG:0e006e0006000000}.{TAG:0e00000004000000}{TAG:0e0028002200040000cd0000}Tôi thực sự vô cùng tò mò xem\n"
    "họ thích đọc thể loại sách nào.{TAG:0e000a0002000000}{TAG:0e0028003900040000cd0000}\n"
    "Gu đọc sách nói lên rất nhiều điều về một người mà, đúng không?\n"
    "Thôi thì,{TAG:0e000a00000002000d00}{TAG:0e0028000600040000cd0000} lần tới gặp họ,{TAG:0e000a00000002000d00}\n"
    "cậu hỏi giúp tôi được chứ?"
)

REMEDIATIONS[("TalkNNpc_USen/G3_Ot/Free/OT_FreeD_RumorN2.msbt.json", "003_01")] = (
    "{TAG:0e0028000200040000cd0000}Nhắc mới nhớ, {TAG:0e006e0005000000},\n"
    "{TAG:0e000a00000002000d00}lại có thêm một khu đất nữa được rao\n"
    "bán đấy. {TAG:0e0028000300040000cd0000}Tôi háo hức quá đi mất!{TAG:0e000a00000002000d00}\n"
    "Dù sao thì điều đó cũng có nghĩa là tôi sẽ có\n"
    "cơ hội dành nhiều thời gian tâm tình cùng\n"
    "một người bạn mới.\n"
    "{TAG:0e0028002000040000cd0000}Ôi trời! Chỉ mong sao người chuyển đến\n"
    "sẽ là một người biết lắng nghe!"
)

REMEDIATIONS[("TalkNNpc_USen/G3_Ot/Free/OT_FreeD_RumorN2.msbt.json", "005_03")] = (
    '{TAG:0e0028002200040000cd0000}Cậu biết không,{TAG:0e000a0001000000} khu đất đang rao bán\n'
    'đã tìm được người mua rồi đó.{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}Nghe đâu ai đó tên là\n'
    '"{TAG:0e0073000100020000cd}" sắp chuyển tới đây.{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Chà, hy vọng tính nết {TAG:0e00320007000e000400680065000600730068006500}\n'
    'cũng dễ mến như cái tên của\n'
    '{TAG:0e0032000700100006006800690073000600680065007200} vậy, {TAG:0e006e0006000000}.'
)

REMEDIATIONS[("TalkNNpc_USen/G3_Ot/Free/OT_FreeD_RumorN1.msbt.json", "013_03")] = (
    "{TAG:0e0028000b00040000cd0000}{TAG:0e0073000100020000cd} đang đóng gói\n"
    "hành lý của {TAG:0e0032000700100006006800690073000600680065007200} rồi đấy{TAG:0e006e0000000000}{TAG:0e00000004000000}Nói thật lòng,{TAG:0e000a0001000000}{TAG:0e0028000c00040000cd0000} tôi vẫn chưa thể tin nổi là {TAG:0e00320007000e000400680065000600730068006500}\n"
    "sẽ rời khỏi đảo vào sáng mai.{TAG:0e000a00000002002800}\n"
    "{TAG:0e0028001200040000cd0000}Nhanh đến ngỡ ngàng luôn!\n"
    "Thôi thì, {TAG:0e006e0005000000},{TAG:0e000a00000002000d00}{TAG:0e0028003400040000cd0000} tôi nghĩ thà rằng\n"
    "được quen biết rồi lưu luyến {TAG:0e0073000100020000cd}{TAG:0e000a0001000000}\n"
    "còn hơn là chưa từng được hạnh ngộ {TAG:0e003200070010000600680069006d000600680065007200}."
)

REMEDIATIONS[("TalkNNpc_USen/G3_Ot/GEvent/OT_GEvent_BirthdayP.msbt.json", "003")] = (
    "{TAG:0e0028001500040000cd0000}Chúc mừng sinh nhật! {TAG:0e000a0002000000}Một năm rạng rỡ của\n"
    "{TAG:0e006e0003000000} chính thức khởi đầu từ hôm nay!"
)

REMEDIATIONS[("TalkNNpc_USen/G3_Ot/GEvent/OT_GEvent_BirthdayP.msbt.json", "011")] = (
    "{TAG:0e0028001b00040000cd0000}Đúng lúc tuyệt vời làm sao. {TAG:0e000a0002000000}Tôi cũng có một\n"
    "món quà nhỏ dành cho cậu đây!{TAG:0e000a0002000000}\n"
    "{TAG:0e0028000300040000cd0000}Chúc mừng sinh nhật nhé!"
)

REMEDIATIONS[("TalkNNpc_USen/G3_Ot/GEvent/OT_GEvent_ChristmasEve.msbt.json", "201_01")] = (
    "{TAG:0e0028002200040000cd0000}Chúc mừng Ngày Lễ Đồ Chơi!{TAG:0e000a00000002002800} Ôi, cậu để dành lát\n"
    "nữa hãy mở quà được không?{TAG:0e000a00000002001e00} {TAG:0e0028003400040000cd0000}Tôi chỉ hơi thẹn thùng\n"
    "vì món quà chứa chan tình cảm của tôi quá thôi."
)

REMEDIATIONS[("TalkNNpc_USen/G3_Ot/GEvent/OT_GEvent_ChristmasEve.msbt.json", "201_02")] = (
    "{TAG:0e0028002200040000cd0000}Chúc mừng Ngày Lễ Đồ Chơi! {TAG:0e000a00000002001e00}{TAG:0e0028000600040000cd0000}Thật là một Ngày\n"
    "Lễ Đồ Chơi ngập tràn niềm vui và đáng nhớ\n"
    "biết bao, {TAG:0e006e0006000000}!"
)

REMEDIATIONS[("TalkNNpc_USen/G3_Ot/Conv/OT_Conv_OT.msbt.json", "110")] = (
    "Chà,{TAG:0e000a0001000000} {TAG:0e0028000000040003cd0000}{TAG:0e0014000200020003cd}lẽ ra cậu ta phải biết là {TAG:0e000a0001000000}{TAG:0e0028003500040000cd0000}đôi\n"
    "guốc đính kim sa màu xanh là thứ tôi ĐỜI NÀO\n"
    "cần đến cho Đêm Dạ Hội Sang Trọng {TAG:0e00320003000000}{TAG:0e006e000f00020000cd} chứ!\n"
    "{TAG:0e0028003900040000cd0000}Mà cô cũng có vừa đâu cơ chứ! {TAG:0e0028002000040003cd0000}{TAG:0e000a00000002002800}{TAG:0e0028002700040000cd0000}Hôm nay\n"
    "cô bắt đầu bếp đem đổi lại món\n"
    "{TAG:0e0087000300020000cd} bao nhiêu lần vào bữa trưa hả?{TAG:0e0028003a00040003cd0000}\n"
    "{TAG:0e0028003900040000cd0000}Nó THỰC SỰ \"nhạt như nước ốc\" thế sao?{TAG:0e000a0002000000}\n"
    "{TAG:0e0028001200040000cd0000}Người ta CÓ THỰC SỰ cần phải \"về\n"
    "trường học lại nấu ăn\" không hả?{TAG:0e0028000100040000cd0000}{TAG:0e0028000100040003cd0000}"
)

REMEDIATIONS[("TalkNNpc_USen/G3_Ot/GreetV/OT_GreetV_Field1.msbt.json", "004")] = (
    "{TAG:0e0028002200040000cd0000}Chào buổi tối!{TAG:0e000a00000002002800} {TAG:0e0028000600040000cd0000}Cậu có đang tận hưởng không khí\n"
    "đêm trên đảo {TAG:0e006e0008000000} không,\n"
    "{TAG:0e006e0006000000}?{TAG:0e000a000f0002000001}"
)

REMEDIATIONS[("TalkNNpc_USen/G3_Ot/OneRoom/OT_FacilityEvent_Hospital.msbt.json", "003")] = (
    "{TAG:0e0028000700040000cd0000}Chào buổi tối!{TAG:0e000a00000002002800} {TAG:0e0028002400040000cd0000}Cơn gió nào đưa cậu đến đây\n"
    "hôm nay vậy, {TAG:0e006e0006000000}?"
)

REMEDIATIONS[("TalkNNpc_USen/G3_Ot/OneRoom/OT_FacilityEvent_Hospital.msbt.json", "003_01")] = (
    "{TAG:0e0028000700040000cd0000}Chào buổi tối!{TAG:0e000a00000002002800} {TAG:0e0028002400040000cd0000}Cơn gió nào đưa cậu đến đây\n"
    "hôm nay vậy, {TAG:0e006e0006000000}?"
)

REMEDIATIONS[("TalkNNpc_USen/G3_Ot/Free/OT_FreeD_RumorOP_Action.msbt.json", "118")] = (
    "{TAG:0e0028002900040000cd0000}Tôi nghe nói họ ru rú ở trong nhà\n"
    "suốt một khoảng thời gian khá lâu đấy.{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Tôi không hề phán xét đâu nhé, cưng.{TAG:0e000a00000002002800} {TAG:0e0028000200040000cd0000}Đôi khi\n"
    "chính tôi cũng thích được làm một kẻ\n"
    "thích ở nhà thảnh thơi mà.\n"
    "{TAG:0e0028002200040000cd0000}Thực ra,{TAG:0e000a00000002000d00} người ta rất cần không gian riêng tư\n"
    "để nghỉ ngơi và nạp lại năng lượng{TAG:0e000a0002000000}{TAG:0e0028003500040000cd0000} nếu muốn\n"
    "tạo ấn tượng hoàn mỹ nhất trước công chúng."
)

REMEDIATIONS[("TalkNNpc_USen/G3_Ot/Free/OT_FreeB_Spot.msbt.json", "122")] = (
    "{TAG:0e0028002500040000cd0000}Thật vinh hạnh biết bao khi được chiêm ngưỡng\n"
    "những kiệt tác nghệ thuật vĩ đại trong\n"
    "{TAG:0e000000030002000100}viện bảo tàng{TAG:0e00000003000200ffff}, {TAG:0e006e0006000000}.\n"
    "{TAG:0e0028003100040000cd0000}Chẳng hạn như bức {TAG:0e0087000d0002000300}\n"
    "đấy{TAG:0e006e0000000000}{TAG:0e000a0002000000} Nét vẽ bậc thầy! {TAG:0e000a0001000000}Vẻ đẹp\n"
    "uy nghi! {TAG:0e000a0001000000}Sự tráng lệ khôn cùng!\n"
    "{TAG:0e0028002000040000cd0000}Chà,{TAG:0e000a0001000000} tôi tin chắc CẬU hiểu mà.{TAG:0e000a0002000000}\n"
    "{TAG:0e0028003500040000cd0000}Những người có gu thưởng thức tinh tế như chúng ta\n"
    "làm sao tránh khỏi sự say mê đến mê mẩn chứ."
)

REMEDIATIONS[("TalkNNpc_USen/G3_Ot/Free/OT_FreeC_FurnitureP_Theme.msbt.json", "999_01")] = (
    '{TAG:0e0028002400040000cd0000}Cưng à,{TAG:0e000a00000002000d00} tôi THÍCH cách căn phòng này\n'
    'ngập tràn thần thái của...{TAG:0e006e0000000000}{TAG:0e000a00000002000d00}chà...{TAG:0e006e0000000000}{TAG:0e000a00000002000d00}{TAG:0e0028000200040000cd0000}\n'
    'chính CẬU, {TAG:0e006e0005000000}!{TAG:0e00000004000000}{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028002200040000cd0000}Nhất là món\n'
    '{TAG:0e007d00000002000000} này—{TAG:0e000a00000002000d00}tôi còn biết nói gì nữa đây? {TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000}Đúng chuẩn\n'
    '"phong cách {TAG:0e006e0003000000}" rồi.'
)

REMEDIATIONS[("TalkNNpc_USen/G3_Ot/Free/OT_FreeG_Visitor.msbt.json", "029")] = (
    "{TAG:0e0028002400040000cd0000}Cậu đã ghé thăm {TAG:0e000000030002000100}viện bảo tàng{TAG:0e00000003000200ffff} đảo chúng tôi chưa?{TAG:0e000a00000002002800}\n"
    "{TAG:0e0028000600040000cd0000}Nếu rảnh rỗi,{TAG:0e000a0001000000} nhất định cậu phải ghé qua đấy.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Tiêu bản {TAG:0e0087000d0002000100} ở khu\n"
    "trưng bày côn trùng là mẫu vật {TAG:0e0028000700040000cd0000}tôi yêu thích nhất\n"
    "đấy, {TAG:0e006e0006000000}!{TAG:0e0028000600040000cd0000}"
)

REMEDIATIONS[("TalkNNpc_USen/G3_Ot/Free/OT_FreeE_Event.msbt.json", "112")] = (
    "{TAG:0e0028000d00040000cd0000}Hôm nay là {TAG:0e005a001c000000} ngày {TAG:0e005a001d000000}, nghĩa là...{TAG:0e006e0000000000}{TAG:0e000a00000002002800}\n"
    "{TAG:0e0028001d00040000cd0000}Ôi trời!{TAG:0e000a0002000000} Sự kiện Ngày Quốc Tế Lao Động!{TAG:0e000a0001000000}\n"
    "Sắp đến nơi rồi!{TAG:0e00000004000000}{TAG:0e0028001300040000cd0000}Tôi nhất định phải ra {TAG:0e000000030002000100}sân bay {TAG:0e00000003000200ffff}và\n"
    "nhận lấy chiếc {TAG:0e000000030002000100}Vé Ngày Quốc Tế Lao Động {TAG:0e00000003000200ffff}ngay khi\n"
    "sự kiện bắt đầu!{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}Cậu cũng phải nhận vé đi nhé, cưng!{TAG:0e000a00000002001e00}\n"
    "{TAG:0e0028001200040000cd0000}Không có vé thì không thể tham gia\n"
    "sự kiện được đâu, {TAG:0e006e0006000000}."
)

# ==========================================
# 3. G1_Fu (Normal: mình - cậu, dịu dàng, trang nhã)
# ==========================================
hospital_morning_fu = (
    '{TAG:0e0028000200040000cd0000}Chào buổi sáng!{TAG:0e000a00000002002800} {TAG:0e0028002400040000cd0000}Hôm nay mình có thể giúp gì\n'
    'cho cậu không, {TAG:0e006e0006000000}?'
)
hospital_evening_fu = (
    '{TAG:0e0028000200040000cd0000}Chào buổi tối!{TAG:0e000a00000002002800} {TAG:0e0028002400040000cd0000}Hôm nay mình có thể giúp gì\n'
    'cho cậu không, {TAG:0e006e0006000000}?'
)

for lbl in ["001", "001_01", "011", "011_01"]:
    REMEDIATIONS[("TalkNNpc_USen/G1_Fu/OneRoom/FU_FacilityEvent_Hospital.msbt.json", lbl)] = hospital_morning_fu
for lbl in ["003", "003_01", "013", "013_01"]:
    REMEDIATIONS[("TalkNNpc_USen/G1_Fu/OneRoom/FU_FacilityEvent_Hospital.msbt.json", lbl)] = hospital_evening_fu

REMEDIATIONS[("TalkNNpc_USen/G1_Fu/Greet/FU_Greet_Field1.msbt.json", "001")] = (
    "{TAG:0e0028000200040000cd0000}Chào buổi sáng!{TAG:0e000a0003000000} Chúc cậu một ngày mới\n"
    "thật nhiều niềm vui nhé,{TAG:0e000a0002000000} {TAG:0e006e0005000000}!{TAG:0e000a000f0002000101}"
)

REMEDIATIONS[("TalkNNpc_USen/G1_Fu/Free/FU_FreeE_Snpc.msbt.json", "006")] = (
    "{TAG:0e0028003b00040000cd0000}Cậu có tin được là {TAG:0e000000030002000300}K.K.{TAG:0e000a0002000000}{TAG:0e00000003000200ffff} danh tiếng đang ở ĐÂY,{TAG:0e000a0002000000}\n"
    "{TAG:0e0028000f00040000cd0000}biểu diễn trực tiếp trước cửa {TAG:0e000000030002000100}Văn phòng Dân cư{TAG:0e00000003000200ffff}\n"
    "của chúng mình,{TAG:0e000a0002000000} NGAY LÚC NÀY không?\n"
    "{TAG:0e0028003b00040000cd0000}Mình nghe nói anh ấy còn nhận cả yêu cầu\n"
    "bài hát nữa đấy!{TAG:0e000a0002000000} {TAG:0e0028003100040000cd0000}Thử tưởng tượng anh ấy cất giọng\n"
    "hát bài mà mình yêu cầu xem...{TAG:0e000a0001000000}{TAG:0e006e0000000000}"
)

REMEDIATIONS[("TalkNNpc_USen/G1_Fu/Free/FU_FreeD_RumorN2.msbt.json", "901")] = (
    "{TAG:0e0028003100040000cd0000}Ngày {TAG:0e005a002400020000cd}{TAG:0e000a0001000000}{TAG:0e006e0000000000} Ngày {TAG:0e005a002400020000cd}{TAG:0e000a0001000000}{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Tốt hơn hết là mình phải ghi ngay vào sổ tay{TAG:0e000a0002000000}\n"
    "để chắc chắn mình không bị đãng trí quên mất nữa!"
)

REMEDIATIONS[("TalkNNpc_USen/G1_Fu/Free/FU_FreeA_AlwaysA.msbt.json", "036")] = (
    "Mình cần tìm một cuốn sách mới để đọc.{TAG:0e000a0003000000}\n"
    "{TAG:0e0028000d00040000cd0000}Mình đang tăm tia thể loại lãng mạn\n"
    "thể thao đấy,{TAG:0e000a0001000000} {TAG:0e006e0005000000}.\n"
    "{TAG:0e0028002600040000cd0000}Cậu đã đọc bộ Biên Niên Sử {TAG:0e00320004000000}{TAG:0e0087000600020000cd}\n"
    "chưa, {TAG:0e006e0003000000}?{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Đó là một loạt truyện hành động phiêu lưu kể về\n"
    "một nhân viên cứu hộ du hành thời gian sở hữu\n"
    "tài năng bí ẩn về {TAG:0e0087000600020000cd}.\n"
    "{TAG:0e0028000400040000cd0000}Hình như cô ấy nảy sinh tình cảm với\n"
    "một nghệ nhân thiết kế {TAG:0e0087000500020000cd},{TAG:0e000a0002000000}\n"
    "một cú ngoặt cốt truyện khá thú vị đấy chứ.\n"
    "Dù sao đi nữa,{TAG:0e000a0001000000}{TAG:0e0028002500040000cd0000} nghe chừng rất đúng gu của mình luôn!"
)

REMEDIATIONS[("TalkNNpc_USen/G1_Fu/GEvent/FU_GEvent_ChristmasEve.msbt.json", "002_01")] = (
    "{TAG:0e0028002100040000cd0000}Chúc mừng Ngày Lễ Đồ Chơi! {TAG:0e000a00000002002800}{TAG:0e0028001500040000cd0000}Hi hi, mình chúc câu này cả ngày\n"
    "cũng không thấy chán đâu,{TAG:0e000a0002000000} dù có gặp\n"
    "bao nhiêu người đi nữa.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Dù hôm nay trời đang rơi tuyết.{TAG:0e000a00000002002800}{TAG:0e0028001700040000cd0000} Vậy nên\n"
    "để đổi gió tí chút, mình xin chúc cậu một\n"
    "Ngày Lễ Đồ Chơi Ngập Tuyết thật vui nhé, {TAG:0e006e0006000000}."
)

REMEDIATIONS[("TalkNNpc_USen/G1_Fu/GEvent/FU_GEvent_ChristmasEve.msbt.json", "005_01")] = (
    "{TAG:0e0028002100040000cd0000}Chúc mừng Ngày Lễ Đồ Chơi! {TAG:0e000a00000002002800}{TAG:0e0028001500040000cd0000}Hi hi, mình chúc câu này cả ngày\n"
    "cũng không biết mỏi miệng luôn,{TAG:0e000a0002000000} dù có gặp\n"
    "bao nhiêu người đi chăng nữa.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Nắng vàng rực rỡ, trời trong veo, những\n"
    "món quà đang trên đường chuyển tới...{TAG:0e006e0000000000} {TAG:0e000a00000002002800}{TAG:0e0028001700040000cd0000}Còn Ngày\n"
    "Lễ Đồ Chơi nào có thể tuyệt vời hơn thế này chứ?"
)

REMEDIATIONS[("TalkNNpc_USen/G1_Fu/GEvent/FU_GEvent_ChristmasEve.msbt.json", "151")] = (
    '{TAG:0e0028001b00040000cd0000}Ôi, đúng chuẩn phong vị Ngày Lễ Đồ Chơi rồi!{TAG:0e000a00000002002800}\n'
    '{TAG:0e0028000400040000cd0000}Cảm ơn cậu nhiều lắm vì {TAG:0e000a0002000000}chiếc {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}Bánh Khúc Cây Giáng Sinh{TAG:0e00000003000200ffff} này nhé!'
)

REMEDIATIONS[("TalkNNpc_USen/G1_Fu/Quest/FU_Quest_VisitN_Home.msbt.json", "004")] = (
    "{TAG:0e0028000200040000cd0000}Chào buổi sáng!{TAG:0e000a0001000000} Mình rất vui vì cậu\n"
    "đã ghé chơi, {TAG:0e006e0005000000}."
)

REMEDIATIONS[("TalkNNpc_USen/G1_Fu/Quest/FU_Quest_VisitN_Home.msbt.json", "006")] = (
    "{TAG:0e0028000200040000cd0000}Chào buổi tối!{TAG:0e000a0001000000} Mình rất vui vì cậu\n"
    "đã tới chơi, {TAG:0e006e0003000000}."
)

REMEDIATIONS[("TalkNNpc_USen/G1_Fu/HotelGuest/FU_HotelGuest.msbt.json", "571_01")] = (
    "{TAG:0e0028002200040000cd0000}Chúc mừng Ngày Lễ Đồ Chơi!{TAG:0e000a0002000000} Cảm giác được\n"
    "nhận quà từ ông già Noel thật là hồi hộp.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Trước khi lên đường đi du lịch, mình đã treo sẵn\n"
    "một chiếc tất ở trong nhà.{TAG:0e000a0002000000}{TAG:0e0028003700040000cd0000} Nhưng liệu khi trở về,\n"
    "mình có thấy quà trong đó không nhỉ?{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Năm nay mình ngoan lắm luôn, nên mình\n"
    "nghĩ là có chứ,{TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000} cơ mà mình không rành quy tắc\n"
    "quà cáp khi đi xa vào Ngày Lễ Đồ Chơi lắm, {TAG:0e006e0006000000}."
)

# ==========================================
# 4. G4_An (Sisterly: chị - nhóc/cậu, nghĩa khí, chu đáo)
# ==========================================
REMEDIATIONS[("TalkNNpc_USen/G4_An/Free/AN_FreeD_RumorOP_Action.msbt.json", "006")] = (
    "{TAG:0e0028000d00040000cd0000}Hừm...{TAG:0e006e0000000000}{TAG:0e000a0002000000} Chị vừa sực nhớ ra mấy hôm nay\n"
    "chẳng thấy bóng dáng {TAG:0e0073000000020000cd} đâu cả.{TAG:0e000a00000002003c00}\n"
    "{TAG:0e0028003900040000cd0000}Nhóc có biết tin gì không?{TAG:0e0028000100040000cd0000}{TAG:0e00000004000000}Hôm nọ có đứa bạn vừa kể với chị về một\n"
    "buổi biểu diễn nhạc rock siêu bí mật.{TAG:0e000a00000002002800} {TAG:0e0028002600040000cd0000}Nhóc nghĩ\n"
    "{TAG:0e0073000000020000cd} có ở đó không?"
)

REMEDIATIONS[("TalkNNpc_USen/G4_An/Free/AN_FreeB_Spot.msbt.json", "031")] = (
    "{TAG:0e0028002900040000cd0000}Ở quảng trường này có điều gì đó{TAG:0e006e0000000000}{TAG:0e000a0002000000} thật\n"
    "ấm áp.{TAG:0e000a00000002002800} {TAG:0e000a0002000000}Mọi người cứ thong dong làm đủ\n"
    "thứ việc mình thích.{TAG:0e000a0002000000} {TAG:0e0028000600040000cd0000}Cuộc sống rộn ràng chảy trôi đấy, nhóc biết không?"
)

REMEDIATIONS[("TalkNNpc_USen/G4_An/Free/AN_FreeB_Spot.msbt.json", "034")] = (
    '{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028000200040000cd0000}Có vẻ sắp có một người bạn mới dọn\n'
    'đến đảo của chúng ta rồi đấy.{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0028003300040000cd0000}Nhóc đã sẵn sàng khởi động màn\n'
    'chào đón nồng nhiệt chưa, {TAG:0e006e0005000000}?{TAG:0e0014000300020003cd}'
)

REMEDIATIONS[("TalkNNpc_USen/G4_An/Free/AN_FreeD_RumorN2.msbt.json", "201")] = (
    "{TAG:0e0028003600040000cd0000}Chị thấy có ai đó đang ở đằng\n"
    "{TAG:0e000000030002000100}khu cắm trại{TAG:0e00000003000200ffff} đấy. {TAG:0e000a0002000000}Nhóc đã qua gặp họ chưa?{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Nhóc đoán xem họ từ đâu tới nhỉ?{TAG:0e000a0002000000}\n"
    "Ban nhạc ruột của họ là ai ta? {TAG:0e000a0002000000}Hay loài hoa họ thích nhất nữa!{TAG:0e00000004000000}{TAG:0e0028003700040000cd0000}Ý chị là, tự chị đi qua hỏi cũng được thôi,{TAG:0e000a0002000000}\n"
    "nhưng chị đang lười quá mà họ thì ở tuốt\n"
    "đằng xa cơ, {TAG:0e006e0005000000}."
)

REMEDIATIONS[("TalkNNpc_USen/G4_An/Free/AN_FreeB_Weather.msbt.json", "006")] = (
    "{TAG:0e0028002e00040000cd0000}Tuyết trông xốp mềm ghê, làm chị cứ\n"
    "muốn ngả lưng chợp mắt một giấc trên đó.{TAG:0e000a00000002002800} {TAG:0e0028003200040000cd0000}Cơ mà chị\n"
    "đâu phải loại thích hóa que kem {TAG:0e006e000f00020000cd} đóng băng đâu."
)

REMEDIATIONS[("TalkNNpc_USen/G4_An/Free/AN_FreeC_RoomH.msbt.json", "008")] = (
    "{TAG:0e0028002500040000cd0000}Chị thấy thời điểm này quá chuẩn để tụ tập\n"
    "làm một chầu ra trò đấy, nhóc biết không?{TAG:0e000a00000002002800} {TAG:0e0028000700040000cd0000}Thế giờ chúng mình\n"
    "sắp quậy tưng bừng lên chưa đây, {TAG:0e006e0005000000}?"
)

REMEDIATIONS[("TalkNNpc_USen/G4_An/GEvent/AN_GEvent_BirthdayP.msbt.json", "001")] = (
    "{TAG:0e0028001b00040000cd0000}Ê ê! {TAG:0e000a0002000000}Chính là {TAG:0e006e0003000000},\n"
    "nhân vật chính của bữa tiệc sinh nhật đây rồi!{TAG:0e000a00000002002800}\n"
    "{TAG:0e0028000200040000cd0000}Chúc mừng sinh nhật nhóc nhé!"
)

REMEDIATIONS[("TalkNNpc_USen/G4_An/GEvent/AN_GEvent_BirthdayP_H.msbt.json", "017")] = (
    '{TAG:0e0028001600040000cd0000}Chị chỉ muốn chúc lại một lần nữa thôi...{TAG:0e006e0000000000}{TAG:0e000a0002000000}\n'
    'Chúc mừng sinh nhật nhóc nha!'
)

REMEDIATIONS[("TalkNNpc_USen/G4_An/GEvent/AN_GEvent_ChristmasEve.msbt.json", "301_01")] = (
    "{TAG:0e0028002200040000cd0000}Chúc mừng Ngày Lễ Đồ Chơi! {TAG:0e000a0002000000}Trời lạnh cóng\n"
    "thế này mà nhóc vẫn đến được, đỉnh ghê! {TAG:0e000a00000002001e00}{TAG:0e0028000200040000cd0000}Nếu thích thì\n"
    "cứ ghé qua nhà chị tá túc sưởi ấm nhé."
)

REMEDIATIONS[("TalkNNpc_USen/G4_An/Free/AN_FreeD_RumorOP_Action.msbt.json", "026")] = (
    "{TAG:0e0028003900040000cd0000}Chị có một câu hỏi CỰC KỲ kỳ quặc dành cho\n"
    "nhóc đây. {TAG:0e000a0002000000}Được rồi...{TAG:0e006e0000000000}{TAG:0e000a00000002002800} {TAG:0e0028002600040000cd0000}Xỏ giày vào thì cảm giác thế nào hả?{TAG:0e000a0002000000}\n"
    "Chị từng mang tất rồi, chứ chưa xỏ giày bao giờ.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Chị đã hỏi {TAG:0e0073000000020000cd}, {TAG:0e000a0002000000}vị\n"
    "khách du lịch từ đảo {TAG:0e0073000200020000cd} rồi, {TAG:0e000a0002000000}nhưng\n"
    "chị cũng muốn nghe ý kiến của nhóc nữa!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}À mà không phải vội đâu. {TAG:0e000a0002000000}Cứ thong thả nghĩ đi."
)

REMEDIATIONS[("TalkNNpc_USen/G4_An/Free/AN_FreeD_RumorN1.msbt.json", "011_02")] = (
    "{TAG:0e0028002600040000cd0000}Ngày mai là sinh nhật của {TAG:0e0073000100020000cd}\n"
    "phải không ta?{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Chị đã chuẩn bị một món quà cho {TAG:0e003200070010000600680069006d000600680065007200} rồi, nhưng chẳng\n"
    "biết liệu {TAG:0e00320007000e000400680065000600730068006500} có thích không nữa.{TAG:0e000a00000002002800} {TAG:0e0028003700040000cd0000}Bắt đầu chuỗi\n"
    "ngày hồi hộp thắt tim rồi đây, {TAG:0e006e0005000000}!"
)

REMEDIATIONS[("TalkNNpc_USen/G4_An/Free/AN_FreeD_RumorN1.msbt.json", "013_01")] = (
    "{TAG:0e0028000b00040000cd0000}Chị đoán {TAG:0e0073000100020000cd} đã chuẩn bị xong xuôi\n"
    "cho chuyến chuyển nhà lớn vào ngày mai của {TAG:0e0032000700100006006800690073000600680065007200} rồi.{TAG:0e0028000100040000cd0000}{TAG:0e00000004000000}Nói thật lòng thì—{TAG:0e000a0002000000}{TAG:0e0028002700040000cd0000}chị vẫn\n"
    "bụng bảo dạ mong {TAG:0e00320007000e000400680065000600730068006500} sẽ đổi ý định của {TAG:0e0032000700100006006800690073000600680065007200}\n"
    "vào phút chót. {TAG:0e000a0002000000}Nhưng chắc là không rồi.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Giờ cũng chẳng làm gì được ngoài mỉm cười\n"
    "và nói lời chia tay thôi, đúng không?{TAG:0e000a00000002002800} {TAG:0e0028000c00040000cd0000}Trời ạ,{TAG:0e000a0002000000}\n"
    "buồn lòng ghê cơ, {TAG:0e006e0005000000}{TAG:0e006e0000000000}"
)

REMEDIATIONS[("TalkNNpc_USen/G4_An/Free/AN_FreeB_Spot.msbt.json", "032")] = (
    "{TAG:0e0028000600040000cd0000}Chị thích dạo bước qua quảng trường và\n"
    "chào hỏi mọi người lắm. {TAG:0e000a0002000000}Tuyệt vời để cập\n"
    "nhật tình hình bà con chòm xóm.{TAG:0e000a00000002002800} {TAG:0e0028001b00040000cd0000}Như nhóc nè!{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Dạo này sao rồi?{TAG:0e000a0002000000} Áo mới à? {TAG:0e000a0002000000}Vẫn ưng căn nhà\n"
    "của nhóc chứ? {TAG:0e000a0002000000}Gần đây có sắm được món nào xịn xò\n"
    "không? Có đi quẩy bữa tiệc cháy nào chưa?"
)

REMEDIATIONS[("TalkNNpc_USen/G4_An/Free/AN_FreeB_Spot.msbt.json", "033")] = (
    '{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028000200040000cd0000}Hầu như món đồ nào chị từng mua ở {TAG:0e000000030002000100}tiệm\n'
    'may{TAG:0e00000003000200ffff} chị cũng mê tít thò lò cả.{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028002900040000cd0000}Hai chị em chủ tiệm\n'
    'cực đỉnh trong việc chọn màu sắc, họa tiết và\n'
    'phong cách hợp rơ với gu của chị.'
)

REMEDIATIONS[("TalkNNpc_USen/G4_An/Free/AN_FreeB_Spot.msbt.json", "116")] = (
    "{TAG:0e0028000d00040000cd0000}Bao nhiêu thứ để ngắm, vé vào miễn phí, mở cửa\n"
    "suốt 24/7...{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e001400020002000acd}{TAG:0e0028000400040000cd0000} Chuẩn luôn, {TAG:0e000000030002000100}viện bảo tàng{TAG:0e00000003000200ffff} của chúng ta quá đỉnh.{TAG:0e0014000200020009cd}{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028000200040000cd0000}Thỉnh thoảng chị đi dạo đêm khuya\n"
    "rồi tạt vào đó, {TAG:0e000a0002000000}mắt chữ O mồm chữ A ngắm nghía\n"
    "đồ trưng bày đến tận lúc mặt trời mọc luôn."
)

REMEDIATIONS[("TalkNNpc_USen/G4_An/Free/AN_FreeB_Spot.msbt.json", "118")] = (
    "{TAG:0e0028001200040000cd0000}Chị không biết nhóc sao,{TAG:0e000a0001000000} chứ có những ngày\n"
    "mùi thơm cà phê là lý do duy nhất khiến chị\n"
    "chịu bò dậy đấy, {TAG:0e006e0005000000}.{TAG:0e00000004000000}{TAG:0e0028000500040000cd0000}Với chị mà nói,{TAG:0e000a0002000000} {TAG:0e000000030002000100}quán cà phê{TAG:0e00000003000200ffff} về cơ bản chính là\n"
    "chiếc đồng hồ báo thức của cả đảo {TAG:0e006e0008000000}."
)

REMEDIATIONS[("TalkNNpc_USen/G4_An/Free/AN_FreeB_Spot.msbt.json", "120")] = (
    "{TAG:0e0028000200040000cd0000}Dạo này chị mê mẩn con {TAG:0e0087000d0002000100}\n"
    "ở {TAG:0e000000030002000100}viện bảo tàng{TAG:0e00000003000200ffff} kinh khủng.{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Chị cũng muốn thử nuôi một con ở\n"
    "nhà, nhưng mà...{TAG:0e006e0000000000}{TAG:0e000a0002000000} chị không nghĩ mình sẽ là một\n"
    "người nuôi bọ mát tay đâu.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Ít ra ở đây chị có thể ngắm nó\n"
    "bất cứ khi nào mình muốn,{TAG:0e000a0002000000} vả lại nó còn được\n"
    "chăm sóc bởi người có chuyên môn nữa."
)

REMEDIATIONS[("TalkNNpc_USen/G4_An/Free/AN_FreeB_Spot.msbt.json", "122")] = (
    "Chị phải công nhận mình mù tịt về mấy khoản\n"
    "nghệ thuật hàn lâm,{TAG:0e000a0002000000} {TAG:0e0028003700040000cd0000}nhưng chị mê tít mấy tác phẩm\n"
    "trưng bày ở {TAG:0e000000030002000100}viện bảo tàng{TAG:0e00000003000200ffff} lắm.{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Mọi thứ ngầu kinh khủng. {TAG:0e000a0002000000}Thậm chí ngay cả\n"
    "phòng trưng bày cũng khơi dậy trí tưởng tượng\n"
    "của chị nữa, {TAG:0e006e0005000000}!"
)

REMEDIATIONS[("TalkNNpc_USen/G4_An/Free/AN_FreeD_RumorN2.msbt.json", "012_03")] = (
    "{TAG:0e0028003a00040000cd0000}Ngày mai {TAG:0e0073000100020000cd} sẽ thu dọn đồ đạc\n"
    "cho một chuyến phiêu lưu mới rồi đấy,\n"
    "{TAG:0e006e0005000000}.{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Cũng hơi buồn thật,{TAG:0e000a0002000000} nhưng mà ngẫm lại cũng...{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000}ngầu phết!{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Chị cá là {TAG:0e00320007000e000400680065000600730068006500} nhất định sẽ tìm thấy những điều {TAG:0e00320007001600080068006500270073000a0073006800650027007300}\n"
    "đang kiếm tìm ngoài thế giới bao la kia.{TAG:0e000a00000002002800} {TAG:0e0028000700040000cd0000}Ừ, chị mừng\n"
    "cho {TAG:0e003200070010000600680069006d000600680065007200} lắm!"
)

REMEDIATIONS[("TalkNNpc_USen/G4_An/Free/AN_FreeC_FurnitureP_Genre.msbt.json", "034")] = (
    '{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028000d00040000cd0000}À thì...{TAG:0e006e0000000000} Chị chẳng nhớ hồi chụp bức hình\n'
    'này chị đang ở trong ban nhạc nào nữa...{TAG:0e006e0000000000}{TAG:0e0028000100040000cd0000}{TAG:0e00000004000000}Có phải nhóm...{TAG:0e006e0000000000}Steampunk {TAG:0e00320004000000}{TAG:0e0087000500020000cd} không ta?{TAG:0e000a0002000000}\n'
    'Nhóm Cuồng Loạn {TAG:0e00320004000000}{TAG:0e0087000100020000cd}?{TAG:0e000a0002000000} Hay nhóm Ám Ảnh\n'
    '{TAG:0e00320004000000}{TAG:0e0087000700020000cd}?{TAG:0e0028000100040000cd0000}{TAG:0e00000004000000}{TAG:0e0028001e00040000cd0000}{TAG:0e000a0002000000}À, chị nhớ hình như là...{TAG:0e006e0000000000}{TAG:0e000a0001000000}{TAG:0e00320004000000}{TAG:0e0087000400020000cd} vì\n'
    '{TAG:0e00320004000000}{TAG:0e0087000800020000cd}.{TAG:0e000a00000002002800} {TAG:0e0028003200040000cd0000}Hay là nhóm\n'
    'Tiếng Thét {TAG:0e00320004000000}{TAG:0e006e000f00020000cd} {TAG:0e00320004000000}{TAG:0e006e0005000000}?{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028003600040000cd0000}Kệ đi, quan trọng gì đâu.{TAG:0e000a0002000000} Điều\n'
    'QUAN TRỌNG là trông chị trong hình ngầu đét\n'
    'luôn!{TAG:0e000a0002000000} {TAG:0e0028001400040000cd0000}Bwahaha!'
)

REMEDIATIONS[("TalkNNpc_USen/G4_An/Free/AN_FreeB_Weather.msbt.json", "031")] = (
    "{TAG:0e0028002500040000cd0000}Được tắm mưa ướt sũng người đúng là...{TAG:0e006e0000000000}{TAG:0e000a0002000000}\n"
    "đã nhất đời.{TAG:0e000a0002000000} Cơ mà nhóc đã đi bơi dưới trời mưa\n"
    "bao giờ chưa?{TAG:0e000a0002000000} {TAG:0e0028003500040000cd0000}Cảm giác còn PHÊ HƠN NỮA cơ!"
)

REMEDIATIONS[("TalkNNpc_USen/G4_An/Free/AN_FreeB_Weather.msbt.json", "009")] = (
    "{TAG:0e0028001200040000cd0000}Hôm nay trời âm u ảm đạm ghê...{TAG:0e006e0000000000}{TAG:0e000a0002000000} nhưng chị chẳng\n"
    "để thời tiết dìm tâm trạng mình xuống đâu.{TAG:0e000a00000002002800} {TAG:0e0028003600040000cd0000}Chị phải\n"
    "quẩy gấp đôi để lên dây cót tinh thần mới được!"
)

REMEDIATIONS[("TalkNNpc_USen/G4_An/Free/AN_FreeD_Moving.msbt.json", "002")] = (
    "{TAG:0e0028000200040000cd0000}Phải rời xa đảo {TAG:0e006e0008000000}\n"
    "chị cũng buồn lắm chứ, {TAG:0e000a0002000000}nhưng\n"
    "chị mê phiêu lưu mà!{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Dù giờ chị vẫn phải ngắm bản đồ để tính\n"
    "xem mình sẽ đi đâu tiếp theo,{TAG:0e000a00000002002800} {TAG:0e0028003500040000cd0000}nhưng chị nghĩ chuyến đi này\n"
    "sẽ tốt cho bản thân mình lắm!"
)

REMEDIATIONS[("TalkNNpc_USen/G4_An/GEvent/AN_GEvent_ChristmasEve.msbt.json", "200_01")] = (
    '{TAG:0e0028000600040000cd0000}Được nhận quà từ nhóc đã nâng tầm\n'
    'Ngày Lễ Đồ Chơi này từ "đỉnh chóp" lên thẳng "cháy phố" luôn!{TAG:0e000a0003000000}\n'
    '{TAG:0e0028001400040000cd0000}Tăng hẳn ba bậc độ nhiệt luôn chứ lị.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Thấy nhóc lúc nào cũng hết lòng vì chị,\n'
    'chị cũng có quà cho nhóc này. {TAG:0e000a0003000000}{TAG:0e0028000700040000cd0000}Cầm lấy đi!{TAG:0e000a0001000000}\n'
    'Chúc mừng Ngày Lễ Đồ Chơi nhé!{TAG:0e0028000600040000cd0000}'
)

REMEDIATIONS[("TalkNNpc_USen/G4_An/GEvent/AN_GEvent_ChristmasEve.msbt.json", "300_03")] = (
    "{TAG:0e0028000700040000cd0000}Chúc mừng Ngày Lễ Đồ Chơi! {TAG:0e000a0003000000}{TAG:0e0028002800040000cd0000}Tất cả chúng ta ở đây\n"
    "đang hừng hực khí thế để quẩy tung dịp lễ này\n"
    "cháy hết mình luôn!"
)

REMEDIATIONS[("TalkNNpc_USen/G4_An/GEvent/AN_GEvent_ChristmasEve.msbt.json", "302_03")] = (
    "{TAG:0e0028000700040000cd0000}Chúc mừng Ngày Lễ Đồ Chơi! {TAG:0e000a0003000000}{TAG:0e0028002800040000cd0000}Tất cả chúng ta ở đây\n"
    "đang hừng hực khí thế để quẩy tung dịp lễ này\n"
    "cháy hết mình luôn!"
)

REMEDIATIONS[("TalkNNpc_USen/G4_An/GEvent/AN_GEvent_ChristmasEve.msbt.json", "303_01")] = (
    "{TAG:0e0028002200040000cd0000}Chúc mừng Ngày Lễ Đồ Chơi! {TAG:0e000a0002000000}Nắng nóng đủ phê chưa nhóc?\n"
    "{TAG:0e000a00000002001e00}{TAG:0e0028002500040000cd0000}Nếu muốn thì cứ ghé vào nhà chị\n"
    "nghỉ ngơi tránh nắng cho mát nhé."
)

REMEDIATIONS[("TalkNNpc_USen/G4_An/Conv/AN_Conv_ZK.msbt.json", "029")] = (
    '{TAG:0e0028002600040000cd0000}Tự vệ á? {TAG:0e000a0002000000}Nhưng...{TAG:0e006e0000000000}{TAG:0e000a0002000000} nhưng tôi tưởng chúng ta\n'
    'đang nói về mấy chiêu nhảy nhót đặc biệt\n'
    'cơ mà, {TAG:0e006e0005000000}.{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Tôi đâu phải võ sĩ đánh đấm gì đâu!{TAG:0e000a0002000000} Dù suýt chút nữa\n'
    'tôi đã làm diễn viên quần chúng trong bộ phim hài kịch\n'
    'hành động tòa án kinh điển{TAG:0e000a0002000000} {TAG:0e0028001800040000cd0000}{TAG:0e000a0002000000}"{TAG:0e00320004000000}{TAG:0e0087000500020000cd} Cuối Cùng" rồi đấy nhé.{TAG:0e0028001200040002cd0000}{TAG:0e0028000100040002cd0000}{TAG:0e0028000100040003cd0000}'
)

# ==========================================
# 5. G2_Ge (Peppy: tớ - cậu, siêu sao idol)
# ==========================================
REMEDIATIONS[("TalkNNpc_USen/G2_Ge/Free/GE_FreeB_Furniture_Theme.msbt.json", "013")] = (
    '{TAG:0e001400020002000acd}Của ai{TAG:0e0014000200020009cd} thế nhỉ? Món {TAG:0e007d00000002000000}\n'
    'đó là của ai? Có bé nào để quên ở đây à?'
)

REMEDIATIONS[("TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_ChristmasEve.msbt.json", "300_01")] = (
    '{TAG:0e0028002200040000cd0000}Chúc mừng Ngày Lễ Đồ Chơi!{TAG:0e000a00000002002800} {TAG:0e0028001500040000cd0000}Tớ chúc những khoảnh khắc\n'
    'của cậu ở đây sẽ lấp lánh như tuyết trắng trên\n'
    'đảo {TAG:0e006e0008000000}, {TAG:0e006e0005000000}!'
)

REMEDIATIONS[("TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_ChristmasEve.msbt.json", "301_02")] = (
    "{TAG:0e0028002200040000cd0000}Chúc mừng Ngày Lễ Đồ Chơi!{TAG:0e000a0002000000} Chúc cậu ngắm tuyết\n"
    "thật vui vẻ nhé! {TAG:0e000a0002000000}{TAG:0e0028000b00040000cd0000}Cơ mà cẩn thận kẻo lạnh cóng đấy!{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Xin lỗi nha...{TAG:0e006e0000000000} chỉ là...{TAG:0e006e0000000000}nếu bị cảm lạnh\n"
    "thì sẽ mất vui cả ngày lễ mất,{TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000} nên nhớ giữ ấm nghe chưa?"
)

REMEDIATIONS[("TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_ChristmasEve.msbt.json", "302_01")] = (
    '{TAG:0e0028002200040000cd0000}Chúc mừng Ngày Lễ Đồ Chơi!{TAG:0e000a00000002002800} {TAG:0e0028001500040000cd0000}Tớ chúc những khoảnh khắc\n'
    'của cậu ở đây sẽ rực rỡ như ánh nắng trên\n'
    'đảo {TAG:0e006e0008000000}, {TAG:0e006e0005000000}!'
)

REMEDIATIONS[("TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_ChristmasEve.msbt.json", "303_02")] = (
    "{TAG:0e0028002200040000cd0000}Chúc mừng Ngày Lễ Đồ Chơi!{TAG:0e000a0002000000} Tớ chúc cậu tận hưởng\n"
    "ánh nắng thật đã đời nha! {TAG:0e000a0002000000}{TAG:0e0028002d00040000cd0000}Ra ngoài nhớ giữ gìn\n"
    "kẻo tan chảy ra đấy, {TAG:0e006e0005000000}!{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Xin lỗi nha...{TAG:0e006e0000000000} chỉ là...{TAG:0e006e0000000000}bị cháy nắng\n"
    "khủng khiếp thì sẽ tụt hứng cả ngày lễ mất,{TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000} nên hãy giữ người mát mẻ nhé, được không?"
)

REMEDIATIONS[("TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_BirthdayP.msbt.json", "027")] = (
    "{TAG:0e0028002600040000cd0000}Hôm qua là sinh nhật của cậu đúng không,\n"
    "{TAG:0e000a0002000000}{TAG:0e006e0003000000}?{TAG:0e000a0003000000} {TAG:0e0028001600040000cd0000}Ôi trời đất ơi!\n"
    "{TAG:0e000a0001000000}Chúc mừng sinh nhật muộn nhé!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Năm tới nhất định tớ PHẢI có mặt ở bữa\n"
    "tiệc của cậu mới được. {TAG:0e000a0002000000}{TAG:0e0028001400040000cd0000}Ai ai cũng đang bàn tán\n"
    "xem tiệc hôm qua vui nổ trời thế nào kìa!"
)

REMEDIATIONS[("TalkNNpc_USen/G2_Ge/Quest/GE_Quest_LostProperty_Begin.msbt.json", "006")] = (
    "{TAG:0e0028000b00040000cd0000}Bộ truyện tranh về nhà hàng tớ thích mê\n"
    "hiện giờ là Quán Ăn Khủng Long: Món Đặc Biệt\n"
    "Bánh Mì Kẹp Gỉ Mũi {TAG:0e00320003000000}{TAG:0e006e0011000000} và...{TAG:0e006e0000000000}\n"
    "{TAG:0e0028000b00040000cd0000}hình như tớ làm mất nó rồi thì phải? {TAG:0e0028000f00040000cd0000}Tớ đã cố tìm\n"
    "khắp nơi rồi,{TAG:0e000a0002000000} nhưng chẳng thấy tăm hơi nó đâu cả!"
)

hospital_morning_ge = (
    '{TAG:0e0028000300040000cd0000}♪ Chào buổi sáng! ♪{TAG:0e000a0003000000}{TAG:0e0028002400040000cd0000} Hôm nay cậu ghé\n'
    'khám vì việc gì thế, {TAG:0e006e0006000000}?'
)
hospital_evening_ge = (
    'Chào buổi tối!{TAG:0e000a0003000000} {TAG:0e0028002400040000cd0000}Tớ có thể giúp gì được\n'
    'cho cậu không, {TAG:0e006e0006000000}?'
)

for lbl in ["001", "001_01", "011", "011_01"]:
    REMEDIATIONS[("TalkNNpc_USen/G2_Ge/OneRoom/GE_FacilityEvent_Hospital.msbt.json", lbl)] = hospital_morning_ge
for lbl in ["003", "003_01", "013", "013_01"]:
    REMEDIATIONS[("TalkNNpc_USen/G2_Ge/OneRoom/GE_FacilityEvent_Hospital.msbt.json", lbl)] = hospital_evening_ge

REMEDIATIONS[("TalkNNpc_USen/G2_Ge/HotelGuest/GE_HotelGuest.msbt.json", "101_02")] = (
    "{TAG:0e0028003700040000cd0000}Ừa,{TAG:0e000a0001000000} thi thoảng tớ cũng hay đi du lịch một\n"
    "mình lắm.{TAG:0e0028000000040000cd0000} {TAG:0e000a0002000000}{TAG:0e0028003600040000cd0000}Tám chuyện với dân địa phương chắc chắn\n"
    "nằm trong top năm điều tớ mê nhất rồi.{TAG:0e00000004000000}{TAG:0e0028002200040000cd0000}Còn ai khác có thể buôn mấy tin đồn giật gân,{TAG:0e000a0001000000}\n"
    "mấy câu lạc bộ bí mật,{TAG:0e000a0001000000} với những lần bắt gặp\n"
    "ngôi sao nổi tiếng cơ chứ?{TAG:0e00000004000000}{TAG:0e0028002000040000cd0000}Ôi!{TAG:0e000a0002000000} Ý tớ là,{TAG:0e000a0001000000} tớ cũng cực kỳ thích trò chuyện\n"
    "về mấy chuyện đời thường trên đảo {TAG:0e006e0008000000}\n"
    "nữa đó nha.{TAG:0e0028000200040000cd0000}{TAG:0e00000004000000}Tớ chỉ muốn đổi gió tí thôi. {TAG:0e000a0002000000}Phát huy{TAG:0e0028001800040000cd0000} nét duyên\n"
    "dáng bẩm sinh trong mọi hoàn cảnh,{TAG:0e000a0001000000} cậu\n"
    "biết đấy, {TAG:0e006e0006000000}!"
)

REMEDIATIONS[("TalkNNpc_USen/G2_Ge/Free/GE_FreeB_Furniture_Genre.msbt.json", "025")] = (
    '{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028003900040000cd0000}Kỳ quặc thật đấy. {TAG:0e000a0001000000}Món {TAG:0e007d00000002000000}\n'
    'này có chuyện gì vậy cà?{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Trông nó...{TAG:0e006e0000000000} khang khác thế nào ấy. Nó mới\n'
    'được tân trang lại hay gì à?{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}Hồi trước tớ cũng từng thử tân trang một lần.{TAG:0e000a0002000000} {TAG:0e0028001200040000cd0000}Nhưng mà, TRỜI ƠI,{TAG:0e000a0001000000} nó\n'
    'đúng hơn là một màn làm-quá-lố-lăng.{TAG:0e00000004000000}Họ trát son phấn lên mặt tớ nhiều đến mức,{TAG:0e000a0001000000}\n'
    '{TAG:0e0028000800040000cd0000}trông tớ chẳng khác nào bị ai đó đập bẹp\n'
    '{TAG:0e0087000700020000cd} vào mặt cả!\n'
    '{TAG:0e0028003500040000cd0000}Và ĐÓ chính là lý do giờ đây tớ tự mình\n'
    'trang điểm lấy đấy, {TAG:0e006e0006000000}.'
)

REMEDIATIONS[("TalkNNpc_USen/G2_Ge/Free/GE_FreeF_NewYear.msbt.json", "005")] = (
    "{TAG:0e0028001600040000cd0000}CHÚC MỪNG NĂM MỚI! {TAG:0e000a0002000000}TỚ MUỐN TẠO MỘT TRUYỀN THỐNG\n"
    "MỚI CHO DỊP NĂM MỚI!{TAG:0e000a00000002002800}\n"
    "NÊN TỚ ĐÃ LÀM MỘT VỤ ĐỘNG TRỜI!{TAG:0e00000004000000}{TAG:0e0028001800040000cd0000}{TAG:0e000a0002000000}TỚ ĐÃ UỐNG {TAG:0e000a0002000000}{TAG:0e0028001800040000cd0000}{TAG:0e000a0002000000}SẠCH {TAG:0e000a0002000000}{TAG:0e0028001800040000cd0000}{TAG:0e000a0002000000}CÀ PHÊ! {TAG:0e000a0002000000}{TAG:0e0028001600040000cd0000}{TAG:0e000a0002000000}TỚ KHÔNG\n"
    "ĐÙA ĐÂU{TAG:0e000a0002000000}! {TAG:0e000a0002000000}TỪNG{TAG:0e000a0002000000} GIỌT{TAG:0e000a0002000000} TRÊN{TAG:0e000a0002000000} CẢ\n"
    "{TAG:0e000a0002000000}HÒN{TAG:0e000a0002000000} ĐẢO NÀY!{TAG:0e00000004000000}{TAG:0e0028001b00040000cd0000}{TAG:0e000a0002000000}TỚ UỐNG HẾT CÀ PHÊ CỦA TỚ! {TAG:0e000a0002000000}{TAG:0e0028001e00040000cd0000}XONG TỚ ĐI\n"
    "GÕ CỬA TỪNG NHÀ, {TAG:0e000a0002000000}RỒI UỐNG SẠCH SÀNH SANH\n"
    "CỦA MỌI NGƯỜI LUÔN!{TAG:0e00000004000000}{TAG:0e0028001400040000cd0000}{TAG:0e000a0002000000}VÀ HIỆU QUẢ THẬT ĐẤY!{TAG:0e00000004000000}{TAG:0e0028003b00040000cd0000}{TAG:0e000a0002000000}CHƯA BAO GIỜ TỚ THẤY! {TAG:0e000a0002000000}BÌNH TĨNH NHƯ THẾ NÀY\n"
    "TRONG ĐỜI!{TAG:0e00000004000000}{TAG:0e0028001600040000cd0000}CHÚC MỪNG NĂM MỚI MỌI NGƯỜI ƠI!{TAG:0e000a0002000000}"
)

REMEDIATIONS[("TalkNNpc_USen/G2_Ge/Free/GE_FreeC_FurnitureN_Genre.msbt.json", "025")] = (
    "Nói thật lòng đi.{TAG:0e000a0002000000}{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028002600040000cd0000} Cậu có nhận ra được\n"
    "món {TAG:0e007d00000002000000} của tớ là đồ\n"
    "giả không vậy, {TAG:0e006e0006000000}?\n"
    "{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}Khó mà phân biệt được đúng không?{TAG:0e000a0001000000} {TAG:0e0028000500040000cd0000}Nói thật, ai nhìn vào\n"
    "cũng sẽ đinh ninh là hàng thật lúc mua thôi.{TAG:0e000a0001000000} Phải không?\n"
    "{TAG:0e0028003200040000cd0000}Nó vẫn là món đồ tớ thích nhất. {TAG:0e000a0002000000}Ý tớ là, đồ giả hay đồ thật,\n"
    "thì AI mà thèm bận tâm cơ chứ. {TAG:0e000a0002000000}{TAG:0e0028003800040000cd0000}Không phải tớ rồi đó.{TAG:0e000a0001000000} Chắc chắn\n"
    "KHÔNG PHẢI tớ rồi."
)

REMEDIATIONS[("TalkNNpc_USen/G2_Ge/Free/GE_FreeB_Seasons.msbt.json", "005")] = (
    "{TAG:0e0028001500040000cd0000}♪ Mùa đông vừa qua,{TAG:0e000a0001000000} mùa xuân đã\n"
    "tới!{TAG:0e000a0001000000} Hãy quậy tưng bừng ăn mừng{TAG:0e000a0001000000}\n"
    "năm mới! ♪{TAG:0e00000004000000}{TAG:0e0028001400040000cd0000}Sao cơ? Nghe cũng vần vè đấy chứ. Đừng có cười tớ nha."
)

REMEDIATIONS[("TalkNNpc_USen/G2_Ge/Free/GE_FreeB_Furniture_Theme.msbt.json", "014")] = (
    '{TAG:0e0028002000040000cd0000}Uầy! Tớ vừa thấy một chiếc vỏ sò ngoài\nbãi biển trông giống hệt như{TAG:0e0028000000040000cd0000}\n'
    '{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}món {TAG:0e007d00000002000000} kia kìa!'
)

REMEDIATIONS[("TalkNNpc_USen/G2_Ge/Free/GE_FreeB_Furniture_Theme.msbt.json", "015")] = (
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e000a0002000000}Thật kỳ diệu khi từng vòng thân gỗ kia\nlà cả một năm tuổi đời...{TAG:0e006e0000000000} Tớ có thể tìm ra ngày\nsinh của mình nếu đếm từng vòng gỗ đấy!\n"
    "{TAG:0e0014000300020006cd}{TAG:0e0028003100040000cd0000}Món {TAG:0e007d00000002000000} đó\nđã tồn tại lâu hơn cả đời tớ rồi đấy...{TAG:0e006e0000000000}"
)

REMEDIATIONS[("TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_ChristmasEve.msbt.json", "201_01")] = (
    '{TAG:0e0028002500040000cd0000}Cảm ơn cậu vì đã đổi quà Giáng Sinh cùng tớ nhé!{TAG:0e000a0002000000}\n'
    'Vui nổ trời luôn á. {TAG:0e000a0002000000}{TAG:0e0028002200040000cd0000}Chúc mừng Ngày Lễ Đồ Chơi!'
)

REMEDIATIONS[("TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_Countdown.msbt.json", "001")] = (
    "Đêm nay chính là {TAG:0e0028001500040000cd0000}đêm Đếm Ngược Giao Thừa!{TAG:0e000a00000002001e00}\n"
    "Bữa tiệc cuối cùng của năm đã đến rồi!{TAG:0e000a00000002002800}\n"
    "Nên chúng mình hãy cùng quẩy {TAG:0e0028001800040000cd0000}{TAG:0e000a0002000000}HẾT MÌNH NÀO!"
)

REMEDIATIONS[("TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_BirthdayN_H.msbt.json", "100")] = (
    "{TAG:0e0028000200040000cd0000}Cậu có biết là tớ có cùng ngày\nsinh nhật với {TAG:0e000a0002000000}{TAG:0e0073000100020000cd} không?{TAG:0e00000004000000}{TAG:0e0028003200040000cd0000}Tớ biết mà, đúng chứ? {TAG:0e000a0002000000}Trùng hợp đến khó tin luôn!\nHai đứa lại có thể CÙNG SINH NHẬT\nnhau, nghe ĐIÊN RỒ chưa từng thấy đúng không?!{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Thế nên chúng tớ—trời ơi, đây là ý tưởng\nĐỈNH CHÓP nhất đời—gộp chung tiệc mừng làm một luôn!\n"
    "{TAG:0e0028002200040000cd0000}Sinh nhật nhân đôi...{TAG:0e006e0000000000} Tiệc vui gấp bội!{TAG:0e00000004000000}{TAG:0e0028001400040000cd0000}Cơ mà tớ không biết chuyện quà cáp\nthì tính sao ta. {TAG:0e000a0002000000}Được nhận quà gấp đôi hả?\n"
    "{TAG:0e000a0002000000}Thôi kệ, được MỘT món quà là cũng thích mê tơi rồi!"
)

REMEDIATIONS[("TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_BirthdayP_G.msbt.json", "011")] = (
    '{TAG:0e0028003200040000cd0000}Cậu có biết không? Hai đứa mình trùng\n'
    'ngày sinh nhật nhau đấy!{TAG:0e00000004000000}{TAG:0e0028001e00040000cd0000}Liệu những người cùng sinh nhật {TAG:0e000a0002000000}có thường suy\n'
    'nghĩ giống nhau không nhỉ?{TAG:0e00000004000000}{TAG:0e0028003b00040000cd0000}Hay là chúng mình—TRỜI ĐẤT ƠI—đang nghĩ\n'
    'CHÍNH XÁC CÙNG MỘT ĐIỀU?!{TAG:0e000a0003000000} Nếu đúng thế,\n'
    'thì cậu đang nghĩ là...{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}"Không biết {TAG:0e006e0003000000} có đang\n'
    'nghĩ giống hệt mình không ta?"{TAG:0e000a0004000000}\n'
    '{TAG:0e0028003900040000cd0000}Nếu đúng là cậu nghĩ thế thật, thì DỊ thật đấy, ha?'
)

REMEDIATIONS[("TalkNNpc_USen/G2_Ge/Quest/GE_Quest_TreasureHunt_Begin.msbt.json", "011")] = (
    "{TAG:0e0028000600040000cd0000}Okie! Luật chơi đây nhé!{TAG:0e000a0003000000}{TAG:0e000a00070004003c000000}{TAG:0e00000004000000}{TAG:0e0028001500040000cd0000}Nếu cậu tìm ra kho báu tớ giấu trước\nkhi hết thời gian...{TAG:0e006e0000000000}cậu thắng!{TAG:0e000a0003000000}\nChỉ! {TAG:0e000a0001000000}Có! {TAG:0e000a0001000000}Thế Thôi!{TAG:0e000a00070004003c000000}{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Cơ mà tớ chỉ chôn đồ ở ngoài trời thôi nha,\nvì mọi người sẽ quạu dữ lắm nếu cậu đào\ntung sàn nhà người ta lên đấy.{TAG:0e000a0002000000} Nên chỉ tìm ngoài trời thôi nghe!{TAG:0e000a00070004003c000000}{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Được rồi...{TAG:0e006e0000000000}{TAG:0e000a0003000000}{TAG:0e0028002100040000cd0000} CUỘC! SĂN! BẮT! ĐẦU!{TAG:0e000a000700040078000000}"
)

REMEDIATIONS[("TalkNNpc_USen/G2_Ge/Quest/GE_Quest_TreasureHunt_Begin.msbt.json", "012")] = (
    "{TAG:0e0028000600040000cd0000}Được rồi! Luật chơi đây—và cực kỳ\ndễ luôn! Vì nó Y CHANG NHƯ\nLUẬT LẦN TRƯỚC THÔI, YAY!{TAG:0e000a00070004003c000000}\n"
    "{TAG:0e0028003600040000cd0000}Tìm thấy kho báu trước khi hết giờ.\nCó vậy thôi! NGOẠI TRỪ!{TAG:0e0028002500040000cd0000}\nLần này sẽ có ít THỜI GIAN...{TAG:0e006e0000000000}{TAG:0e000a0002000000}ừm,{TAG:0e000a0002000000} hơn lần trước đấy.{TAG:0e000a00000002002800}{TAG:0e000a00070004003c000000}\nSẵn sàng chưa? {TAG:0e000a0002000000}{TAG:0e0028002100040000cd0000}CUỘC! SĂN! BẮT! ĐẦU!{TAG:0e000a00070004005a000000}"
)

REMEDIATIONS[("TalkNNpc_USen/G2_Ge/Quest/GE_Quest_TreasureHunt_Begin.msbt.json", "015")] = (
    "{TAG:0e0028000200040000cd0000}Được rồi!{TAG:0e000a0002000000} {TAG:0e0028002500040000cd0000}Lần này thời gian sẽ ít hơn,\nnên hãy nhanh chân lên nhé! Sẵn sàng...{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028002100040000cd0000}\nCUỘC! SĂN! BẮT! ĐẦU!{TAG:0e000a00070004005a000000}"
)

REMEDIATIONS[("TalkNNpc_USen/G2_Ge/Quest/GE_Quest_Sick_Cured.msbt.json", "007")] = (
    '{TAG:0e0028001300040000cd0000}Hôm nọ tớ bị ốm li bì luôn đấy.{TAG:0e000a0002000000}\n'
    'Cảm giác đúng là {TAG:0e000a0002000000}{TAG:0e000a0005000000}TỆ{TAG:0f000a000500}{TAG:0e000a0003000000} {TAG:0e000a0005000000}HẠI{TAG:0f000a000500}{TAG:0e006e0000000000} kinh khủng.{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Khó chịu lắm luôn. {TAG:0e0028002500040000cd0000}Nhưng may mà {TAG:0e0073000000020000cd}{TAG:0e0028002200040000cd0000}\n'
    'đã mang cho tớ ít {TAG:0e000000030002000100}thuốc{TAG:0e00000003000200ffff} {TAG:0e0028000600040000cd0000}nên\n'
    'tớ đã hồi phục siêu nhanh luôn!'
)

REMEDIATIONS[("TalkNNpc_USen/G2_Ge/Quest/GE_Quest_CatchFishInsect_Begin.msbt.json", "202")] = (
    "{TAG:0e0028003800040000cd0000}Tớ đã cố gắng hết sức rồi...{TAG:0e006e0000000000} nhưng chẳng\n"
    "bắt nổi một con {TAG:0e00320002000000}{TAG:0e007d000300020000cd} nào cả.\n"
    "{TAG:0e0028000b00040000cd0000}{TAG:0e000a0002000000}Ý tớ là...{TAG:0e006e0000000000} chẳng được tẹo nào luôn.{TAG:0e00000004000000}{TAG:0e0028000e00040000cd0000}Chẳng lẽ...{TAG:0e000a0002000000} tớ câu cá dở tệ đến thế sao?{TAG:0e000a0003000000}\n"
    "{TAG:0e0028001000040000cd0000}Chẳng lẽ tớ là đứa {TAG:0e000a00000002002800}GÀ{TAG:0e000a00000002002800} NHẤT QUẢ ĐẤT SAO?!{TAG:0e000a0004000000}\n"
    "{TAG:0e0028000c00040000cd0000}Cậu bắt giúp tớ một con được không? Đi mà? "
)

REMEDIATIONS[("TalkNNpc_USen/G2_Ge/Select/GE_Select_Present.msbt.json", "512")] = (
    "{TAG:0e0028000700040000cd0000}Cảm ơn {TAG:0e006e0003000000} nha! Tớ cũng có\n"
    "một bản y hệt thế này và tớ nghe nó\n"
    "SUỐT. NGÀY. ĐÊM. luôn đó.\n"
    "{TAG:0e0028002500040000cd0000}Tớ sẽ cất món này vào bộ sưu tập của mình!{TAG:0e000a0002000000}\n"
    "Có thêm một bản dự phòng lúc nào cũng tốt mà,\n"
    "đúng không?"
)

REMEDIATIONS[("TalkNNpc_USen/G2_Ge/Select/GE_Select_General.msbt.json", "102")] = (
    "{TAG:0e0028000600040000cd0000}Chắc chắn tớ sẽ dùng món này nhiều\n"
    "lắm luôn đấy, {TAG:0e006e0006000000}.{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Cậu biết sao không? Có khi tớ sẽ\n"
    "biến phong cách {TAG:0e007d00000002000000}\n"
    "này...{TAG:0e006e0000000000}{TAG:0e00000004000000}thành nét đặc trưng {TAG:0e0028001800040000cd0000}thương hiệu của\n"
    "{TAG:0e006e000a000000} luôn đó!{TAG:0e000a00000002002d00}{TAG:0e0028000600040000cd0000}"
)

REMEDIATIONS[("TalkNNpc_USen/G2_Ge/Force/GE_Force_Flea.msbt.json", "005")] = (
    "{TAG:0e0028001d00040000cd0000}{TAG:0e000a0002000000}THẬT HẢ TRỜI?!{TAG:0e0028000f00040000cd0000} {TAG:0e000a0002000000}Tớ bị bọ chét bám á?!{TAG:0e000a0003000000}\n"
    "Thế mà bấy lâu nay tớ chẳng hề hay biết gì cả?!{TAG:0e000a0003000000}\n"
    "{TAG:0e0028001a00040000cd0000}{TAG:0e000a0002000000}KHIẾP{TAG:0e000a0002000000} ĐẾN{TAG:0e000a0002000000} PHÁT{TAG:0e000a0002000000} ỚN!{TAG:0e00000004000000}{TAG:0e0028003800040000cd0000}Thề luôn, {TAG:0e006e0003000000}{TAG:0e006e0000000000}{TAG:0e000a0002000000}\n"
    "cảm ơn cậu đã tóm sạch chúng giúp tớ nha!"
)

REMEDIATIONS[("TalkNNpc_USen/G2_Ge/HotelGuest/GE_HotelGuest.msbt.json", "101_01")] = (
    "{TAG:0e0028002800040000cd0000}Để tớ bật mí cho cậu biết tin sốt dẻo này nhé:{TAG:0e000a0002000000}\n"
    "{TAG:0e006e0008000000} hiện đang là tâm điểm cực HOT đấy!{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}HOT theo kiểu một điểm đến trong mơ,{TAG:0e000a0001000000} nơi\n"
    "nhất định PHẢI ĐẾN!{TAG:0e00000004000000}Tớ muốn trải nghiệm tất tần tật những điều\nmà sách hướng dẫn du lịch không bao giờ bật mí cho cậu!"
)

REMEDIATIONS[("TalkNNpc_USen/G2_Ge/React/GE_React_First_Stranger.msbt.json", "012")] = (
    "{TAG:0e0028002000040000cd0000}Này! {TAG:0e000a0002000000}Chúng mình chưa từng gặp nhau...{TAG:0e006e0000000000} đúng không?{TAG:0e000a0003000000} {TAG:0e0028000600040000cd0000}Tớ vừa\n"
    "chuyển đến đây hôm nọ nè.\n"
    "Tớ là {TAG:0e006e000a000000}!\n"
    "{TAG:0e0028002900040000cd0000}Trước đây tớ sống ở đảo {TAG:0e0073000200020000cd},\n"
    "và một người bạn tớ quen trên đảo này\n"
    "bảo là tớ sẽ mê tít nơi đây cho coi. Nhưnng mà...{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}họ đã lặn mất tăm trước khi tớ kịp dọn tới!{TAG:0e000a0002000000}\n"
    "Bực ghê.{TAG:0e0028000e00040000cd0000}{TAG:0e000a0002000000} Tớ đã háo hức mong được đi chơi\n"
    "lượn lờ cùng họ biết bao nhiêu.\n"
    "{TAG:0e0028000000040000cd0000}Cơ mà, tớ biết chúng mình mới gặp nhau...{TAG:0e006e0000000000} nhưng tớ\n"
    "sẽ trở thành {TAG:0e0028000400040000cd0000}người bạn thân tuyệt vời nhất\n"
    "của cậu từ trước đến nay, {TAG:0e006e0003000000}.{TAG:0e000a0004000000} {TAG:0e0028002500040000cd0000}{TAG:0e000000020002004b00}Người. {TAG:0e000a0002000000}Tuyệt. Nhất.{TAG:0e000000020002006400}"
)

REMEDIATIONS[("TalkNNpc_USen/G2_Ge/Spot/GE_Spot_MysteryTour.msbt.json", "004")] = (
    "{TAG:0e0028003100040000cd0000}Điều duy nhất tuyệt vời hơn việc được ngả\n"
    "lưng thư thái nghỉ ngơi trên một hòn đảo\n"
    "chính là...{TAG:0e006e0000000000}{TAG:0e000a00000002002800}{TAG:0e0028001e00040000cd0000}{TAG:0e000a0002000000}ĐƯỢC LÀM THẾ MÃI MÃI!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Dành thời gian trên đảo là cách TỐT NHẤT\n"
    "để tìm lại sự thanh thản trong tâm hồn{TAG:0e006e0000000000}{TAG:0e000a0002000000}\n"
    "{TAG:0e0028000400040000cd0000}{TAG:0e000a0002000000}và ôm ghì lấy nó HẾT SỨC CÓ THỂ!\n"
    "Nếu tớ được sống trên một hòn đảo...{TAG:0e006e0000000000}{TAG:0e006e0006000000},\n"
    "{TAG:0e0028001600040000cd0000}tớ sẽ trở thành một nàng idol {TAG:0e006e000f00020000cd}\n"
    "BÌNH TÂM NHẤT, thư thái nhất mà cậu từng gặp đấy!"
)

# ==========================================
# Verification & Execution
# ==========================================
tag_regex = re.compile(r'\{TAG:[0-9a-fA-F]+\}')

with open('tools/remaining_114.json', 'r', encoding='utf-8') as f:
    target_items = json.load(f)

print(f"Total target items to remediate: {len(target_items)}")
print(f"Remediations defined in map: {len(REMEDIATIONS)}")

# Check completeness
missing_keys = []
for it in target_items:
    k = (it['file'], it['label'])
    if k not in REMEDIATIONS:
        missing_keys.append(k)

if missing_keys:
    print(f"ERROR: {len(missing_keys)} keys missing in REMEDIATIONS map!")
    for k in missing_keys[:10]:
        print("  Missing:", k)
    exit(1)

# Verify tags 1:1 against raw source
tag_errors = 0
for it in target_items:
    k = (it['file'], it['label'])
    raw_src = it['raw']
    new_dst = REMEDIATIONS[k]
    
    raw_tags = tag_regex.findall(raw_src)
    new_tags = tag_regex.findall(new_dst)
    
    if raw_tags != new_tags:
        print(f"TAG MISMATCH in {k[0]}:{k[1]}")
        print(" RAW tags:", raw_tags)
        print(" NEW tags:", new_tags)
        tag_errors += 1

if tag_errors > 0:
    print(f"ERROR: Found {tag_errors} tag mismatches! Aborting.")
    exit(1)

print("ALL TAGS VERIFIED 100% MATCH WITH RAW SOURCE!")

# Group edits by file
file_edits = {}
for (frel, lbl), new_text in REMEDIATIONS.items():
    if frel not in file_edits:
        file_edits[frel] = {}
    file_edits[frel][lbl] = new_text

applied_total = 0
for frel, edits in file_edits.items():
    fpath = os.path.join('translated', frel)
    with open(fpath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    for entry in data['entries']:
        lbl = entry['label']
        if lbl in edits:
            entry['dst'] = edits[lbl]
            applied_total += 1
    with open(fpath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

print(f"SUCCESS: Successfully applied {applied_total} / {len(REMEDIATIONS)} remediations!")
