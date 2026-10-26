#!/usr/bin/env python3
import re

rems = {}

def check_tags(src, dst, lbl, fn):
    s_tags = re.findall(r"\{TAG:[0-9a-fA-F]+\}", src)
    d_tags = re.findall(r"\{TAG:[0-9a-fA-F]+\}", dst)
    if s_tags != d_tags:
        raise AssertionError(f"Tag mismatch in {fn} [{lbl}]:\nSRC tags: {s_tags}\nDST tags: {d_tags}")

# 61. TalkNNpc_USen/B3_Ko/React/KO_React_First_Acquaintance.msbt.json : 204
# KO: Cranky (bác - cháu)
rems[("TalkNNpc_USen/B3_Ko/React/KO_React_First_Acquaintance.msbt.json", "204")] = (
    "Hắt{TAG:0e000a0001000000}{TAG:0e006e0000000000} Hơ{TAG:0e000a0001000000}{TAG:0e006e0000000000}\n"
    "{TAG:0e000a000a000000}{TAG:0e0028002c00040000cd0000}{TAG:0e000000020002009600}HẮT XÌIIII!{TAG:0e000000020002006400}{TAG:0e00000004000000}"
    "{TAG:0e000a0009000000}{TAG:0e0028002b00040000cd0000}Khụ{TAG:0e000a0001000000}{TAG:0e006e0000000000} C-chào cháu,{TAG:0e000a0002000000} {TAG:0e006e0003000000}{TAG:0e000a0001000000}{TAG:0e006e0000000000}{TAG:0e0028000100040000cd0000}\n"
    "B-bác đây mà,{TAG:0e000a0002000000} {TAG:0e006e000a000000}!{TAG:0e00000004000000}"
    "{TAG:0e0028002500040000cd0000}Bác chuyển đến hòn đảo này sau khi được cháu rủ{TAG:0e000a0002000000} hồi ở {TAG:0e000000030002000100}khu cắm trại{TAG:0e00000003000200ffff} đấy.{TAG:0e00000004000000}"
    "{TAG:0e0028000b00040000cd0000}Đúng là xui hết chỗ nói,{TAG:0e000a0002000000} cháu lại ghé qua gặp bác đúng lúc bác đang lăn ra ốm thế này,{TAG:0e000a0002000000} {TAG:0e006e0005000000}.\n"
    "Chán thật chứ lị?{TAG:0e000a00000002001e00}\n"
    "{TAG:0e0028000600040000cd0000}Ngay khi bác khỏe hơn chút,{TAG:0e000a0002000000} hai bác cháu mình phải tụ tập nói chuyện mới đ{TAG:0e000a0001000000}{TAG:0e006e0000000000}được{TAG:0e000a0001000000}{TAG:0e006e0000000000}\n"
    "{TAG:0e000a000a000000}{TAG:0e0028002c00040000cd0000}{TAG:0e000000020002009600}HẮTTTT XÌIII!{TAG:0e000000020002006400}"
)

# 62. TalkNNpc_USen/B3_Ko/React/KO_React_First_Acquaintance.msbt.json : 304
# KO: Cranky
rems[("TalkNNpc_USen/B3_Ko/React/KO_React_First_Acquaintance.msbt.json", "304")] = (
    "{TAG:0e0028001a00040000cd0000}Xem kìa ai đây!{TAG:0e000a00000002001e00} {TAG:0e0028000b00040000cd0000}Cháu còn nhớ bác không,{TAG:0e000a0002000000}\n"
    "hồi ở {TAG:0e000000030002000100}khu cắm trại{TAG:0e00000003000200ffff} ấy?{TAG:0e000a00000002001e00}\n"
    "{TAG:0e00320003000000}{TAG:0e006e000a000000} đây mà?{TAG:0e00000004000000}"
    "{TAG:0e0028000200040000cd0000}Hẳn là nhớ rồi!{TAG:0e000a00000002001e00} Cháu— {TAG:0e0028002c00040000cd0000}HẮT-XÌ!{TAG:0e00000004000000}"
    "{TAG:0e0028000800040000cd0000}Trận cảm lạnh này làm đầu óc bác cứ mụ mị cả đi.{TAG:0e000a0003000000} "
    "{TAG:0e0028003400040000cd0000}Bác vẫn luôn muốn cảm ơn cháu vì đã thuyết phục bác dọn qua đây sống.\n"
    "{TAG:0e0028003800040000cd0000}Đợi bác dứt cơn sốt này{TAG:0e000a0002000000}\nvà khỏe lại rồi tụi mình hàn huyên nhé,{TAG:0e000a0002000000} {TAG:0e006e0005000000}.\n"
    "{TAG:0e0028002c00040000cd0000}HẮT XÌ!{TAG:0e000a00000002002800} {TAG:0e0028000900040000cd0000}Bực thật chứ lị,{TAG:0e000a0002000000} khổ thân ghê!"
)

# 63. TalkNNpc_USen/B3_Ko/React/KO_React_First_Acquaintance.msbt.json : 311_02
# KO: Cranky
rems[("TalkNNpc_USen/B3_Ko/React/KO_React_First_Acquaintance.msbt.json", "311_02")] = (
    "{TAG:0e0028002200040000cd0000}Chào cháu,{TAG:0e000a0002000000} {TAG:0e006e0003000000}!{TAG:0e00000004000000}"
    "{TAG:0e0028003400040000cd0000}Này,{TAG:0e000a0002000000} bác chỉ muốn nói là bác rất cảm kích tình làng nghĩa xóm của cháu{TAG:0e000a0002000000}\n"
    "hồi bác còn ở {TAG:0e000000030002000100}khu cắm trại{TAG:0e00000003000200ffff}.{TAG:0e00000004000000}"
    "{TAG:0e0028003100040000cd0000}Cháu và {TAG:0e0073000000020000cd}{TAG:0e000a0002000000} đã khiến bác cảm thấy thực sự được chào đón ở đây.{TAG:0e00000004000000}"
    "{TAG:0e0028002900040000cd0000}Chính vì vậy mà bác mới thu dọn đồ đạc rồi chuyển hẳn sang đảo của cháu đấy.{TAG:0e00000004000000}"
    "{TAG:0e0028003800040000cd0000}Đợi bác thu xếp nhà cửa ổn định một chút,{TAG:0e000a0002000000}\n"
    "{TAG:0e0028000600040000cd0000}hai bác cháu mình phải tụ tập hàn huyên mới được,{TAG:0e000a0002000000} {TAG:0e006e0005000000}!"
)

# 64. TalkNNpc_USen/B3_Ko/React/KO_React_First_Acquaintance.msbt.json : 314
# KO: Cranky
rems[("TalkNNpc_USen/B3_Ko/React/KO_React_First_Acquaintance.msbt.json", "314")] = (
    "{TAG:0e0028001a00040000cd0000}Ôi! Ờ,{TAG:0e000a0002000000} {TAG:0e006e0003000000},{TAG:0e000a0002000000} đúng không?{TAG:0e000a0004000000}\n"
    "{TAG:0e0028000b00040000cd0000}Bác đây mà.{TAG:0e000a0002000000} {TAG:0e006e000a000000} ấy?{TAG:0e00000004000000}Bác nhớ hai bác cháu mình gặp nhau ở— {TAG:0e0028002c00040000cd0000}HẮT XÌ!{TAG:0e000a00000002002800}\n"
    "{TAG:0e0028003800040000cd0000}Xin lỗi cháu,{TAG:0e000a0002000000} ở {TAG:0e000000030002000100}khu cắm trại{TAG:0e00000003000200ffff}{TAG:0e000a0001000000}{TAG:0e006e0000000000}{TAG:0e00000004000000}"
    "{TAG:0e0028003600040000cd0000}Hồi đó bác đã bị thuyết phục dọn qua đây sống{TAG:0e000a0002000000} bởi người bạn {TAG:0e0073000000020000cd}\n"
    "đó đấy,{TAG:0e000a0002000000} {TAG:0e006e0005000000}{TAG:0e006e0000000000}\n"
    "{TAG:0e0028002b00040000cd0000}Bác cũng muốn tr-trò chuyện với cháu lắm,{TAG:0e000a0002000000} cơ mà cháu nên giữ khoảng cách chút{TAG:0e000a0002000000} trong lúc bác đang bị c-cảm lạnh thế này{TAG:0e000a0001000000}{TAG:0e006e0000000000}"
)

# 65. TalkNNpc_USen/G2_Ge/Free/GE_FreeA_First01.msbt.json : 011
# GE: Peppy (tớ - cậu)
rems[("TalkNNpc_USen/G2_Ge/Free/GE_FreeA_First01.msbt.json", "011")] = (
    "{TAG:0e0028000600040000cd0000}Cậu đang ra ngoài đi dạo đó hả? Tuyệt ghê! Tớ vừa đi dạo ban nãy và hy vọng trào lưu này sẽ "
    "trở nên thịnh hành. {TAG:0e0028003500040000cd0000}{TAG:0e000a0002000000}Tớ đúng là người dẫn đầu xu hướng mà lị."
)

# 66. TalkNNpc_USen/G2_Ge/Conv/GE_Conv_KO.msbt.json : 116
# GE: Peppy talking to KO: Cranky
rems[("TalkNNpc_USen/G2_Ge/Conv/GE_Conv_KO.msbt.json", "116")] = (
    "{TAG:0e0028002900040000cd0000}Sự thật là: truyện cực kì hay, mà phim xem cũng mê ly luôn! Đọc xong hết đống tiểu thuyết đi, "
    "{TAG:0e0028002400040000cd0000}tụi mình cùng cày phim nhé!{TAG:0e00000004000000}"
    "Có tận 600 tập cơ, mà phim mới chiếu đến cuốn thứ tư thôi à!{TAG:0e0028000400040002cd0000} "
    "Tha hồ thời gian cho cậu xem kịp trước khi mùa mới ra mắt đó."
)

# 67. TalkNNpc_USen/G2_Ge/Quest/GE_Quest_LostProperty_Begin.msbt.json : 102
# GE: Peppy
rems[("TalkNNpc_USen/G2_Ge/Quest/GE_Quest_LostProperty_Begin.msbt.json", "102")] = (
    "{TAG:0e0028000e00040000cd0000}Trời ơi, {TAG:0e000a0002000000}xui hết phần thiên hạ luôn á!{TAG:0e000a0003000000} Sáng nay tớ làm mất cái túi cưng nhất rồi{TAG:0e000a0002000000} mà thế là vấn đề LỚN lắm luôn đó{TAG:0e006e0000000000}!{TAG:0e00000004000000}"
    "{TAG:0e0028001300040000cd0000}Ai đời lại ôm đồ lỉnh kỉnh trên tay chứ. Mốt đó xưa như trái đất rồi!{TAG:0e000a00000002002800} Tớ là phải luôn luôn bắt kịp xu hướng thời thượng cơ, chịu chưa?!"
)

# 68. TalkNNpc_USen/G2_Ge/HotelGuest/GE_HotelGuest.msbt.json : 002_02
# GE: Peppy
rems[("TalkNNpc_USen/G2_Ge/HotelGuest/GE_HotelGuest.msbt.json", "002_02")] = (
    "{TAG:0e0028001b00040000cd0000}Ối trời đất ơi!{TAG:0e000a0002000000} Là {TAG:0e006e0001000000} nè!{TAG:0e000a0002000000}\n"
    "{TAG:0e0028000700040000cd0000}Cậu còn nhớ tớ không?{TAG:0e000a0002000000} {TAG:0e006e000a000000} đây mà!{TAG:0e00000004000000}"
    "{TAG:0e0028001500040000cd0000}Tớ quay lại làm một chuyến lưu diễn solo nho nhỏ ghé thăm chốn xưa đó.{TAG:0e000a0002000000} May mắn dã man khi tình cờ đụng mặt cậu luôn á, {TAG:0e006e0006000000}!{TAG:0e00000004000000}"
    "{TAG:0e0028001000040000cd0000}Lúc này,{TAG:0e000a0001000000} ôi trời,{TAG:0e000a0001000000} cảm xúc trong tớ đang dâng trào tột độ luôn á!{TAG:0e000a00000002002800} "
    "{TAG:0e0028002200040000cd0000}Tụi mình nhất định phải ngồi buôn chuyện hàn huyên một bữa ra trò đó nha,{TAG:0e000a0001000000}\n"
    "cậu cứ ghé qua khách sạn bất cứ lúc nào nhé!"
)

# 69. TalkNNpc_USen/G2_Ge/HotelGuest/GE_HotelGuest.msbt.json : 002_03
# GE: Peppy
rems[("TalkNNpc_USen/G2_Ge/HotelGuest/GE_HotelGuest.msbt.json", "002_03")] = (
    "{TAG:0e0028003900040000cd0000}Cái gì cơ á?{TAG:0e000a0003000000}{TAG:0e0028000700040000cd0000} {TAG:0e00320003000000}{TAG:0e006e0001000000}!{TAG:0e000a0002000000}\n"
    "Là cậu kìa!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Ôi,{TAG:0e000a0001000000} cậu vẫn còn nhớ tớ chứ.{TAG:0e000a0002000000} Ngôi sao\n"
    "{TAG:0e0028001800040000cd0000}tỏa sáng nhất,{TAG:0e000a0001000000} tài năng nhất,{TAG:0e000a0001000000} và sắp sửa nổi đình nổi đám nhất của đảo mình ấy?{TAG:0e000a0002000000} {TAG:0e006e000a000000} đây nè!{TAG:0e00000004000000}"
    "Trở thành người của công chúng vất vả lắm luôn á,{TAG:0e000a0001000000} nên tớ mới tự nhủ với bản thân,{TAG:0e000a0001000000} \"Này bồ tèo ơi, bồ cần đi nghỉ dưỡng một chuyến đấy.{TAG:0e000a0002000000}\n"
    "{TAG:0e0028000700040000cd0000}Thế là xin chàooo,{TAG:0e000a0001000000} {TAG:0e006e0008000000}!\"{TAG:0e00000004000000}"
    "{TAG:0e0028000000040000cd0000}Tớ chỉ ghé qua đây trong một chuyến lưu diễn chớp nhoáng thôi,{TAG:0e000a0001000000} nhưng\n"
    "{TAG:0e0028002200040000cd0000}tớ muốn được ngồi hàn huyên tâm sự với cậu lắm luôn á, {TAG:0e006e0006000000}."
)

# 70. TalkNNpc_USen/G2_Ge/React/GE_React_Shopping_Tailor.msbt.json : 010
# GE: Peppy
rems[("TalkNNpc_USen/G2_Ge/React/GE_React_Shopping_Tailor.msbt.json", "010")] = (
    "{TAG:0e0028000600040000cd0000}Cậu có nghĩ tớ sẽ làm mọi người lóa mắt\n"
    "khi bước vào bữa tiệc trong\n"
    "bộ {TAG:0e007d00000002000000} này không?{TAG:0e00000004000000}"
    "Cậu có nghĩ từ \"ba-zow\" có thể\n"
    "trở thành hot trend thịnh hành không nhỉ? {TAG:0e000a0002000000}Tự mình tạo ra tiếng lóng mới thì ngầu phải biết luôn á, {TAG:0e006e0006000000}."
)

# 71. TalkNNpc_USen/G2_Ge/React/GE_React_First_Acquaintance.msbt.json : 404
# GE: Peppy
rems[("TalkNNpc_USen/G2_Ge/React/GE_React_First_Acquaintance.msbt.json", "404")] = (
    "{TAG:0e0028002b00040000cd0000}Chào cậu nha, {TAG:0e006e0003000000}{TAG:0e006e0000000000}\n"
    "Tớ quyết định dọn về lại\n"
    "hòn đảo nà—{TAG:0e000a0002000000}ắtt—{TAG:0e000a0002000000}ắtt{TAG:0e006e0000000000}\n"
    "{TAG:0e000a000a000000}{TAG:0e0028002c00040000cd0000}{TAG:0e000a0002000000}HẮT XÌIIII!!!{TAG:0e00000004000000}"
    "{TAG:0e000a0009000000}{TAG:0e0028000c00040000cd0000}{TAG:0e000a0002000000}Nhưng tớ nghĩ bao nhiêu mệt mỏi sau chuyến dọn nhà cuối cùng cũng quật tớ ốm rồi.{TAG:0e00000004000000}"
    "{TAG:0e0028002b00040000cd0000}Bao giờ tớ khỏe lại tụi mình cùng đi chơi nhé. Chịu hông?"
)

# 72. TalkNNpc_USen/B1_Bo/Quest/BO_Quest_CatchFishInsect_End.msbt.json : 013
# BO: Lazy (mình - cậu)
rems[("TalkNNpc_USen/B1_Bo/Quest/BO_Quest_CatchFishInsect_End.msbt.json", "013")] = (
    "{TAG:0e0028000600040000cd0000}Ôi dào, không sao đâu mà.{TAG:0e000a00000002002800} Mấy bạn bọ đó khó tìm lắm luôn á. Tớ hiểu vì sao cậu muốn giữ lại rồi.{TAG:0e00000004000000}"
    "{TAG:0e0028000000040000cd0000}Nếu cậu bắt được bạn bọ nào khác trên gốc cây nữa thì cho tớ xem với nha?{TAG:0e00000004000000}"
    "{TAG:0e0028003100040000cd0000}Chắc các bạn ấy lúc nào cũng nghĩ về bao nhiêu điều thú vị lắm luôn á{TAG:0e006e0000000000}"
)

# 73. TalkNNpc_USen/B1_Bo/Select/BO_Select_General.msbt.json : 010
# BO: Lazy
rems[("TalkNNpc_USen/B1_Bo/Select/BO_Select_General.msbt.json", "010")] = (
    "{TAG:0e0028000600040000cd0000}Mình đang định tặng quà để cảm ơn cậu nè{TAG:0e0028001a00040000cd0000}, cơ mà túi đồ của cậu đang chật ních đủ thứ rồi!{TAG:0e00000004000000}"
    "Hình như trong đó có cả mấy con còn sống nữa hả?{TAG:0e00000004000000}"
    "{TAG:0e0028000600040000cd0000}Đừng bận tâm nha.{TAG:0e000a00000002003200} {TAG:0e0028002200040000cd0000}Để lát nữa mình gửi quà về tận nhà cho cậu sau nhé, {TAG:0e006e0006000000}!"
)

# 74. TalkNNpc_USen/G4_An/Free/AN_FreeA_ClothesP.msbt.json : 308
# AN: Sisterly (chị - cưng/em)
rems[("TalkNNpc_USen/G4_An/Free/AN_FreeA_ClothesP.msbt.json", "308")] = (
    "{TAG:0e0028002600040000cd0000}Cưng sắp sửa tham gia trận đấu vật hay sao thế hả, {TAG:0e006e0005000000}?{TAG:0e00000004000000}"
    "{TAG:0e0028003600040000cd0000}Đừng lo nhé. {TAG:0e000a0001000000}Cưng làm được mà.{TAG:0e000a0002000000} Thấy cưng chạy lăng xăng suốt ngày thế kia,{TAG:0e000a0001000000} "
    "{TAG:0e0028000200040000cd0000}cưng cứ né đòn cho tới khi đối thủ kiệt sức là thắng chắc!"
)

# 75. TalkNNpc_USen/G4_An/Free/AN_FreeD_RumorP_Favorite.msbt.json : 061
# AN: Sisterly
rems[("TalkNNpc_USen/G4_An/Free/AN_FreeD_RumorP_Favorite.msbt.json", "061")] = (
    "{TAG:0e0028002000040000cd0000}Không thích chút nào hả? {TAG:0e000a0002000000}Hoàn toàn không luôn sao?{TAG:0e000a00000002002800} "
    "{TAG:0e0028002500040000cd0000}Đừng bận tâm nhé, không có vấn đề gì đâu nè. {TAG:0e000a0002000000}Chị chỉ muốn hỏi lại cho chắc chắn thôi mà, {TAG:0e006e0005000000}."
)

# 76. TalkNNpc_USen/G4_An/Game/AN_Game_HighLow.msbt.json : 115
# AN: Sisterly
rems[("TalkNNpc_USen/G4_An/Game/AN_Game_HighLow.msbt.json", "115")] = (
    "{TAG:0e0028003700040000cd0000}Xem ra hôm nay không phải ngày may mắn của cưng rồi. {TAG:0e000a0002000000}Ai mà chẳng có lúc như vậy, đừng bận tâm làm gì nhé. "
    "{TAG:0e000a0002000000}{TAG:0e0028000600040000cd0000}Vẫn còn dịp khác phục thù mà, {TAG:0e006e0005000000}!"
)

# 77. TalkNNpc_USen/G4_An/Quest/AN_Quest_CatchFishInsect_Begin.msbt.json : 016
# AN: Sisterly
rems[("TalkNNpc_USen/G4_An/Quest/AN_Quest_CatchFishInsect_Begin.msbt.json", "016")] = (
    "{TAG:0e0028002500040000cd0000}Ừ{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028003700040000cd0000}Chị biết dạo này cưng đang bận bịu trăm công nghìn việc mà.{TAG:0e000a0002000000} "
    "Không sao đâu nè, {TAG:0e006e0005000000}!"
)

# 78. TalkNNpc_USen/G4_An/OneRoom/AN_Spot_WherearenMainField.msbt.json : 117_02
# AN: Sisterly
rems[("TalkNNpc_USen/G4_An/OneRoom/AN_Spot_WherearenMainField.msbt.json", "117_02")] = (
    "{TAG:0e0028001a00040000cd0000}Ơ, kìa{TAG:0e006e0000000000}cưng đang trong ca làm việc đúng không nè?{TAG:0e000a00000002002800} "
    "{TAG:0e0028002400040000cd0000}Đừng bận tâm nhé.{TAG:0e000a0001000000} Chuyện này để lúc khác cũng được mà."
)

# 79. TalkNNpc_USen/G4_An/OneRoom/AN_Facility_Cafe.msbt.json : 024_01
# AN: Sisterly
rems[("TalkNNpc_USen/G4_An/OneRoom/AN_Facility_Cafe.msbt.json", "024_01")] = (
    "{TAG:0e0028002500040000cd0000}Này, không có gì phải ngại đâu nha.{TAG:0e000a0002000000} Cứ ới chị một tiếng nếu cưng cần gì nhé, {TAG:0e006e0005000000}!"
)

# 80. TalkNNpc_USen/B4_Zk/Conv/ZK_Conv_HA.msbt.json : 205
# ZK: Smug talking to HA: Jock
rems[("TalkNNpc_USen/B4_Zk/Conv/ZK_Conv_HA.msbt.json", "205")] = (
    "{TAG:0e0028003600040000cd0000}Này, miễn sao gia tăng thêm độ nổi tiếng cho tôi là được. {TAG:0e000a0002000000}Tai tiếng hay danh tiếng đều là tiếng tăm cả, đúng chứ?\n"
    "{TAG:0e0028000b00040000cd0000}{TAG:0e000000030002000400}Chỉ cần cố đừng để mồ hôi văng trúng người tôi trong lúc cậu tập luyện là được{TAG:0e006e0000000000}{TAG:0e00000003000200ffff}"
)

# 81. TalkNNpc_USen/B4_Zk/Quest/ZK_Quest_VisitN_Trade.msbt.json : 208
# ZK: Smug
rems[("TalkNNpc_USen/B4_Zk/Quest/ZK_Quest_VisitN_Trade.msbt.json", "208")] = (
    "{TAG:0e006e0000000000}{TAG:0e0028003a00040000cd0000}Ôi. {TAG:0e000a0002000000}Thế nhưng, dẫu tôi vừa mới nói tất cả những điều đó, tôi lại chẳng thể trao món này cho cậu khi túi đồ của cậu đã chật ních mất rồi.{TAG:0e00000004000000}"
    "{TAG:0e0028001200040000cd0000}Đừng bận tâm nhé! {TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000}Tụi mình có thể trao đổi lại khi nào túi của cậu còn chỗ trống, được chứ?"
)

# 82. TalkNNpc_USen/B2_Ha/GEvent/HA_GEvent_BirthdayN_H.msbt.json : 080
# HA: Jock (tớ - cậu)
rems[("TalkNNpc_USen/B2_Ha/GEvent/HA_GEvent_BirthdayN_H.msbt.json", "080")] = (
    "{TAG:0e0028002500040000cd0000}Được nhận quà từ khách tới thăm ư? {TAG:0e000a0002000000}Thật là\nquá đỗi{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000}TUYỆT VỜI luôn đó! {TAG:0e000a0002000000}Cảm ơn cậu nhé!{TAG:0e00000004000000}"
    "{TAG:0e0028000600040000cd0000}Tớ cũng có quà cảm ơn cho cậu đây, cơ mà{TAG:0e006e0000000000}{TAG:0e000a00000002002800}\n"
    "{TAG:0e0028002700040000cd0000}túi đồ của cậu trông như sắp nổ tung tới nơi rồi kìa, {TAG:0e006e0005000000}.{TAG:0e00000004000000}"
    "{TAG:0e0028003500040000cd0000}Không sao đâu. {TAG:0e000a0002000000}Hôm nay tớ tập luyện cả ngày ở đây mà. {TAG:0e000a0002000000}Cứ dọn bớt túi đồ rồi ghé lại trước khi cậu về nhé."
)

# 83. TalkNNpc_USen/B3_Ko/Approach/KO_ApproachC_Want.msbt.json : 202
# KO: Cranky
rems[("TalkNNpc_USen/B3_Ko/Approach/KO_ApproachC_Want.msbt.json", "202")] = (
    "{TAG:0e0028003600040000cd0000}Hừm.{TAG:0e000a0002000000} Là bác thì bác cũng chẳng bán đâu.{TAG:0e000a00000002001e00}\n"
    "Đừng bận tâm nhé nhóc.{TAG:0e000a0002000000} Bác sẽ đi tìm cái khác sau."
)

# 84. TalkNNpc_USen/B3_Ko/Quest/KO_Quest_CatchFishInsect_Begin.msbt.json : 104
# KO: Cranky
rems[("TalkNNpc_USen/B3_Ko/Quest/KO_Quest_CatchFishInsect_Begin.msbt.json", "104")] = (
    "{TAG:0e0028001200040000cd0000}Ừ, bác hiểu mà. {TAG:0e000a0002000000}{TAG:0e0028000600040000cd0000}Không sao đâu nhóc."
)

# 85. TalkNNpc_USen/G2_Ge/Free/GE_FreeD_RumorP_Favorite.msbt.json : 101_10
# GE: Peppy
rems[("TalkNNpc_USen/G2_Ge/Free/GE_FreeD_RumorP_Favorite.msbt.json", "101_10")] = (
    "{TAG:0e0028000600040000cd0000}Ôi trời đất ơi, đừng bận tâm nha!{TAG:0e000a0003000000} Tớ cũng suốt ngày đổi sang sở thích mới ấy mà!{TAG:0e0028000000040000cd0000}"
    "{TAG:0e0028002600040000cd0000} Thế dạo này cậu đang mê tít sở thích gì vậy?"
)

print(f"Items 61-85 processed: {len(rems)} items.")
