# Part 1: Groups A (39 treo co), B (8 yule), C (17 others)
import json

MAP = {}

# Group B: 8 Yule log items
MAP["String_USen/Item/STR_ItemName_00_Ftr.msbt.json:Ftr_13245"] = (
    "{TAG:0e00320000000400000103cd}Bánh khúc cây Giáng Sinh"
)

MAP["TalkNNpc_USen/B1_Bo/GEvent/BO_GEvent_ChristmasEve.msbt.json:151"] = (
    "{TAG:0e0028001500040000cd0000}Oa!{TAG:0e000a0001000000} Là một chiếc {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}Bánh khúc cây Giáng Sinh{TAG:0e00000003000200ffff}!{TAG:0e000a0002000000} Món này ẵm giải bánh Ngày Đồ Chơi luôn{TAG:0e006e0000000000} vì đúng là bánh Ngày Đồ Chơi mà!{TAG:0e000a0002000000} {TAG:0e0028000400040000cd0000}Ngon tuyệt cú mèo!"
)

MAP["TalkNNpc_USen/G4_An/GEvent/AN_GEvent_ChristmasEve.msbt.json:151"] = (
    "{TAG:0e0028001b00040000cd0000}Oa, {TAG:0e000a0002000000}đây là món {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}Bánh khúc cây Giáng Sinh\n{TAG:0e00000003000200ffff}đúng không? {TAG:0e000a0003000000}{TAG:0e0028003b00040000cd0000}Chà, nhóc sành điệu phết nhỉ!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Chẳng có gì mang đậm không khí Ngày Đồ Chơi bằng món này cả. {TAG:0e000a0003000000}{TAG:0e0028000700040000cd0000}Cảm ơn\nnhóc nhiều nha, {TAG:0e000a0001000000}{TAG:0e006e0003000000}!{TAG:0e0028000600040000cd0000}"
)

MAP["TalkNNpc_USen/G3_Ot/GEvent/OT_GEvent_ChristmasEve.msbt.json:151"] = (
    "{TAG:0e0028001b00040000cd0000}Ôi trời, {TAG:0e000a0001000000}một chiếc {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}Bánh khúc cây Giáng Sinh{TAG:0e00000003000200ffff}!{TAG:0e000a00000002001e00} Đáng yêu quá đi!{TAG:0e000a00000002002800}\n{TAG:0e0028001500040000cd0000}Cảm ơn cưng nhé, {TAG:0e006e0001000000}!\n{TAG:0e000a0002000000}Chị thực sự thích mê luôn!"
)

MAP["TalkNNpc_USen/B4_Zk/GEvent/ZK_GEvent_ChristmasEve.msbt.json:151"] = (
    "{TAG:0e0028001b00040000cd0000}Ồ, một chiếc {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}Bánh khúc cây Giáng Sinh{TAG:0e00000003000200ffff} sao?!{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Thật đậm chất lễ hội, hợp thời và hoàn hảo\ncho xứ sở Ngày Đồ Chơi diệu kỳ mà tôi đã\ndày công tạo dựng.{TAG:0e000a0002000000} {TAG:0e0028000200040000cd0000}Cảm ơn cậu nhé, {TAG:0e006e0005000000}!"
)

MAP["TalkNNpc_USen/B2_Ha/GEvent/HA_GEvent_ChristmasEve.msbt.json:151"] = (
    "{TAG:0e0028001b00040000cd0000}{TAG:0e000a0002000000}Một chiếc {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}Bánh khúc cây Giáng Sinh{TAG:0e00000003000200ffff}!{TAG:0e000a0002000000} Tôi khoái món này lắm!{TAG:0e000a0002000000} {TAG:0e0028003200040000cd0000}Giờ tôi biết\nmình sẽ ăn gì vào ngày xả cơ sắp tới rồi.{TAG:0e000a0001000000}\nCảm ơn bồ tèo nhé, {TAG:0e006e0003000000}!"
)

MAP["TalkNNpc_USen/B3_Ko/GEvent/KO_GEvent_ChristmasEve.msbt.json:151"] = (
    "{TAG:0e0028001b00040000cd0000}Ồ, này, một chiếc {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}Bánh khúc cây Giáng Sinh{TAG:0e00000003000200ffff}!{TAG:0e000a0003000000} {TAG:0e0028000600040000cd0000}Thế này chẳng phải\nquá chuẩn cho kỳ nghỉ lễ sao?{TAG:0e000a0003000000} Bác khoái lắm!"
)

MAP["TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_ChristmasEve.msbt.json:151"] = (
    "{TAG:0e0028000700040000cd0000}Ôi, ngọt ngào quá đi!{TAG:0e000a0002000000} Là một chiếc {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}Bánh khúc cây Giáng Sinh{TAG:0e00000003000200ffff}!{TAG:0e000a0002000000} {TAG:0e0028002100040000cd0000}Đúng là\nthứ tớ cần để đẩy sự rộn ràng vui tươi\nlên mức tối đa luôn!"
)

# Group C: 17 others items
MAP["TalkSNpc_USen/plo/SP_plo_HotelGuest.msbt.json:201_03"] = (
    "{TAG:0e0028002000040000cd0000}Ôi!{TAG:0e000a0001000000} Cậu thích trang phục của tôi à?{TAG:0e000a0003000000}{TAG:0e0028000200040000cd0000} Ừ, bộ đồng\nphục giao hàng này đã là một phần không thể thiếu của tôi rồi.{TAG:0e000a0002000000}\nTôi mặc nó vào như một thói quen tự nhiên.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Dù sao thì nó cũng cho tôi cơ hội để nói về\ncông việc của mình.{TAG:0e000a00000002002800}{TAG:0e0028002900040000cd0000} Và tôi KHÔNG thể nào làm mất chiếc\ntúi đưa thư quý giá này được.{TAG:0e00000004000000}{TAG:0e0028002400040000cd0000}Có vẻ việc luôn mặc bộ đồ nghề này\nlà một ý tưởng khá đúng đắn đấy."
)

MAP["TalkNNpc_USen/B1_Bo/Free/BO_FreeA_ClothesP.msbt.json:101_01"] = (
    "{TAG:0e0028000200040000cd0000}Cậu thích bộ trang phục đó lắm phải không,\n{TAG:0e006e0003000000}? {TAG:0e0028002200040000cd0000}{TAG:0e000a0002000000}Hôm nọ tớ thấy\ncậu mặc nó đấy!{TAG:0e00000004000000}Tớ nhớ được điều đó kể cũng tài thật,{TAG:0e000a0002000000}\nvì chính tớ còn chẳng nhớ nổi hôm qua\nmình đã mặc gì nữa cơ{TAG:0e006e0000000000}{TAG:0e00000004000000}Trời ạ, {TAG:0e0028001b00040000cd0000}tớ thậm chí còn chẳng nhận ra\nmấy mẩu vụn đồ ăn dính trên bộ quần áo\ntớ đang mặc lúc này nữa là!"
)

MAP["TalkNNpc_USen/B1_Bo/Quest/BO_Quest_Delivery_Give.msbt.json:105"] = (
    "Ồ!{TAG:0e000a0002000000} Cậu ấy còn nhớ kìa! {TAG:0e0028001400040000cd0000}{TAG:0e000a0002000000}Tớ cứ tưởng\ncậu ấy quên béng mất rồi!{TAG:0e00000004000000}Trời ạ,{TAG:0e000a0002000000}{TAG:0e0028002000040000cd0000}{TAG:0e000a0002000000}{TAG:0e000a0002000000} chính tớ cũng quên sạch bách luôn!"
)

MAP["TalkNNpc_USen/B1_Bo/OneRoom/BO_FacilityEvent_Hospital.msbt.json:009"] = (
    "{TAG:0e0028000600040000cd0000}Chào {TAG:0e00960006000000}!{TAG:0e00000004000000}Trời ơi, tớ cũng bất ngờ khi họ cho tớ vào\nđây đấy!{TAG:0e000a00000002002800} Và đây là một bí mật cực lớn nha{TAG:0e006e0000000000}\n{TAG:0e0028000700040000cd0000}Tớ làm việc ở đây đó!{TAG:0e000a0002000000} Xịn ghê chưa?!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Nếu cậu cần {TAG:0e000000030002000100}khám bệnh{TAG:0e00000003000200ffff}, cứ bảo\ntớ một tiếng {TAG:0e0028002200040000cd0000}rồi tớ làm thủ tục cho.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Bác sĩ ở đây kê đơn thuốc điều trị\ntrong lúc {TAG:0e0028000600040000cd0000}{TAG:0e000000030002000100}khám bệnh{TAG:0e00000003000200ffff}, chứ chẳng cho\nkẹo bao giờ.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Còn gì nữa không nhỉ{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028003b00040000cd0000} À đúng rồi!{TAG:0e000a0002000000}\nTụi tớ đang nhận {TAG:0e000000030002000100}quyên góp {TAG:0e00000003000200ffff}để mở rộng thêm\n{TAG:0e000000030002000100}phòng bệnh viện{TAG:0e00000003000200ffff}{TAG:0e006e0000000000} và có thể là cả kẹo nữa.{TAG:0e000a00000002002800}\n{TAG:0e0028002400040000cd0000}Hãy ủng hộ nếu cậu có thể nhé, {TAG:0e006e0006000000}!"
)

MAP["TalkNNpc_USen/G4_An/Free/AN_FreeD_RumorP_Favorite.msbt.json:103_06"] = (
    "{TAG:0e0028000600040000cd0000}Ừ, xem bóng rổ công nhận sướng mắt thật.{TAG:0e000a0002002800}\n{TAG:0e0028000200040000cd0000}Nhất là đi xem trực tiếp! {TAG:0e000a0002000000}Xem ở nhà\nchẳng thể nào bằng được đâu.{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Được tận mắt chứng kiến, {TAG:0e000a0001000000}ngay trước mặt,{TAG:0e000a0001000000} một cú ném\nba điểm thót tim, hay cả đội phối hợp\núp rổ alley-oop{TAG:0e006e0000000000}{TAG:0e000a0002000000} Ngầu bá cháy!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Rồi tiếng úp rổ uy lực vang dội khắp nhà thi đấu\nkhi khán giả hò reo cuồng nhiệt nữa?{TAG:0e000a00000002002800}\n{TAG:0e0028000700040000cd0000}Phải thế chứ!"
)

MAP["TalkNNpc_USen/B2_Ha/Quest/HA_Quest_VisitN_Trade.msbt.json:303"] = (
    "{TAG:0e0028002900040000cd0000}Tôi cũng không dám bảo món đồ này làm nên thương hiệu\ncủa {TAG:0e00320002000000}{TAG:0e006e000f00020000cd}, nhưng mà{TAG:0e006e0000000000}{TAG:0e000a0002000000} {TAG:0e0028001e00040000cd0000}thật ra thì\nđúng là có đấy.{TAG:0e00000004000000}{TAG:0e0028002300040000cd0000}Xin lỗi nhé. {TAG:0e000a0002000000}Kèo này không đổi được đâu, {TAG:0e006e0005000000}."
)

MAP["TalkNNpc_USen/B3_Ko/Free/KO_FreeB_Furniture_Genre.msbt.json:033"] = (
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028000200040000cd0000}Bác vừa có thần tượng mới, và đó là ai đã nảy ra\ný tưởng sáng suốt khi đặt {TAG:0e00320002000000}\n{TAG:0e007d00000002000000} ở đây.\n{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028002900040000cd0000}Giờ thì ta có chỗ sưởi ấm khi trời lạnh\nvà hong khô đồ khi bị ướt rồi.{TAG:0e00000004000000}{TAG:0e0028003400040000cd0000}Khéo mà biết tận dụng,{TAG:0e000a0002000000} nơi này\ncòn giúp xua tan muộn phiền\nmỗi lúc ta thấy buồn đấy, {TAG:0e006e0006000000}."
)

MAP["TalkNNpc_USen/B3_Ko/GEvent/KO_GEvent_Harvest.msbt.json:1011_01_a"] = "Cứ để đó cho tôi!"
MAP["TalkNNpc_USen/B3_Ko/GEvent/KO_GEvent_Harvest.msbt.json:1011_02_a"] = "Cứ để đó cho tôi!"

MAP["TalkNNpc_USen/G2_Ge/Free/GE_FreeA_AlwaysB.msbt.json:017"] = (
    "{TAG:0e0028002500040000cd0000}Có bộ truyện tranh siêu đỉnh về nấu ăn\ntên là Nàng Tiên Trong Bếp nè.{TAG:0e000a0002000000} {TAG:0e0028002600040000cd0000}Cậu đã\nbao giờ nghe tới chưa?\n{TAG:0e0028000600040000cd0000}Một ngày nọ, {TAG:0e000a0002000000}nhân vật chính tìm thấy\nmột nàng tiên tí hon sống trong bếp!{TAG:0e000a0002000000} {TAG:0e0028001400040000cd0000}Nhưng mà!\nĐó lại là nàng tiên TỆ HẠI NHẤT đời luôn!\n{TAG:0e0028003b00040000cd0000}Chỉ là một lão già nhỏ thó, càu nhàu thích gây sự\nvới mọi người và chơi mấy câu chữ\n{TAG:0e0028001400040000cd0000}nhảm nhí như \"Muốn ăn một miếng PIZZA không hả?\"{TAG:0e00000004000000}Trời đất, truyện đọc cuốn thật đấy,\nnhưng {TAG:0e0028003900040000cd0000}KHÔNG ĐỜI NÀO.{TAG:0e000a0002000000} Ai mà thèm một nàng tiên\nkhó ưa dở hơi như thế cơ chứ?"
)

MAP["TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_BirthdayN_H.msbt.json:100_b"] = "Ối. Quên quà mất rồi."

MAP["TalkNNpc_USen/G2_Ge/Force/GE_Force_Hit.msbt.json:006"] = (
    "{TAG:0e0028001c00040000cd0000}{TAG:0e000a0002000000}Này! {TAG:0e00320003000000}{TAG:0e006e0003000000}, sao cậu\nlại đi {TAG:0e0028000800040000cd0000}làm thế hả,\nđồ hóa thạch cá xấu tính đáng ghét kia?!"
)

MAP["TalkNNpc_USen/G2_Ge/Force/GE_Force_Flea.msbt.json:001"] = (
    "{TAG:0e0028001d00040000cd0000}Trời ơi{TAG:0e006e0000000000}{TAG:0e000a0002000000} tớ bị DÍNH BỌ CHÉT á?{TAG:0e000a0002000000} {TAG:0e0028000e00040000cd0000}{TAG:0e000a0002000000}Gớm chết đi được.\nThế này thì hỏng hết hình tượng ngôi sao nhạc pop mất!{TAG:0e000a0002000000}\n{TAG:0e0028000b00040000cd0000}{TAG:0e000a0002000000}Giờ tớ thấy ngượng chín cả người nè{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Nhưng may mà chính bạn thân\n{TAG:0e006e0003000000} là người phát hiện ra đầu tiên đó!{TAG:0e000a0003000000}\n{TAG:0e0028000600040000cd0000}Cảm ơn cậu NHIỀU LẮM nha!{TAG:0e000a0002000000} Tớ cảm kích vô cùng!"
)

MAP["TalkNNpc_USen/G2_Ge/HotelGuest/GE_HotelGuest.msbt.json:2001_03"] = (
    "{TAG:0e0028000200040000cd0000}Tớ muốn mua vài món quà lưu niệm\nđem về tặng cho bạn bè,{TAG:0e000a0001000000}{TAG:0e0028000000040000cd0000} nhưng mà,{TAG:0e000a0001000000}\nkiểu,{TAG:0e000a0001000000} CÓ NHIỀU MÓN để chọn quá chừng.{TAG:0e00000004000000}{TAG:0e0028003800040000cd0000}Tớ chẳng biết chọn sao luôn.{TAG:0e000a0002000000} Món nào\nnhìn cũng đậm chất \"{TAG:0e006e0008000000}!\" cả.{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Nên mua quà dùng hằng ngày nhỉ?{TAG:0e000a0002000000}\nQuà đặc sản du lịch?{TAG:0e000a0002000000} Hay quà bánh kẹo đây?{TAG:0e000a0002000000}\n{TAG:0e000000030002000400}Hay là gom luôn cả ba loại ta{TAG:0e006e0000000000}{TAG:0e00000003000200ffff}"
)

MAP["TalkNNpc_USen/G2_Ge/React/GE_React_Quest_Sick.msbt.json:002"] = (
    "{TAG:0e0073000100020000cd} đang cảm thấy\ncực kỳ mệt mỏi khó chịu và phải\nru rú ở nhà cả ngày đấy.{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Không biết để {TAG:0e003200070010000600680069006d000600680065007200} ở nhà\nmột mình thế có sao không nữa{TAG:0e006e0000000000}{TAG:0e000a0003000000} {TAG:0e0028003900040000cd0000}Này, cậu có thể ghé qua\nthăm {TAG:0e003200070010000600680069006d000600680065007200} giúp tớ được không?"
)

MAP["TalkNNpc_USen/G2_Ge/React/GE_React_First_Acquaintance.msbt.json:414"] = (
    "{TAG:0e0028002000040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0003000000}?! Chào cậu. {TAG:0e000a0002000000}Là tớ nè,\n{TAG:0e00320003000000}{TAG:0e006e000a000000}! Cậu còn nhớ\ntớ hô-ô-ô-ng{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e000a000a000000}{TAG:0e0028002c00040000cd0000}HẮT XÌ!{TAG:0e00000004000000}{TAG:0e000a0009000000}{TAG:0e0028000b00040000cd0000}{TAG:0e000a0002000000}Eo ôi. Xin lỗi vì làm văng nước mũi nha{TAG:0e006e0000000000}\nTớ bị dính một trận cảm lạnh khủng khiếp lúc rời khỏi\n{TAG:0e0073000500020000cd}{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e000a000a000000}{TAG:0e0028002c00040000cd0000}HẮT XÌ!{TAG:0e00000004000000}{TAG:0e000a0009000000}Phù. {TAG:0e0028000600040000cd0000}Này, đợi tớ xinh tươi khỏe mạnh trở lại\nrồi tụi mình đi chơi nhé, chịu hông? {TAG:0e000a0003000000}Khịt mũi{TAG:0e006e0000000000}{TAG:0e0028000000040000cd0000}"
)

MAP["TalkNNpc_USen/G2_Ge/React/GE_React_First_Acquaintance.msbt.json:204"] = (
    "{TAG:0e0028000b00040000cd0000}A{TAG:0e006e0000000000}{TAG:0e000a000a000000}{TAG:0e0028002c00040000cd0000}HẮT XÌ!{TAG:0e000a0009000000}{TAG:0e00000004000000}{TAG:0e0028002b00040000cd0000}Eo ôi, xin lỗi nha{TAG:0e006e0000000000}{TAG:0e000a0002000000} Người tớ lúc này đang tơi tả,\ntơi tả kinh khủng khiếp luôn{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e00000004000000}Nhưng gặp lại cậu vui ghê. Tớ dọn tới đây\nngay sau khi được cậu mời ở\n{TAG:0e000000030002000100}khu cắm trại{TAG:0e00000003000200ffff} đó. {TAG:0e0028000600040000cd0000}{TAG:0e000a0002000000}Tớ muốn tụi mình đi chơi cùng nhau lắm!{TAG:0e00000004000000}{TAG:0e0028002b00040000cd0000}Đợi tớ khỏe lại rồi nhớ ghé qua buôn chuyện\nvới tớ nha, {TAG:0e000a0002000000}{TAG:0e0028002c00040000cd0000}{TAG:0e006e0006000000}!"
)

# Group A: 39 treo co items
MAP["TalkSNpc_USen/owl/SP_owl_Comment_Insect.msbt.json:Insect_00641"] = (
    "{TAG:0e0028003900040000cd0000}Lũ ve sầu! Thật là trơ tráo!{TAG:0e000a0002000000} Chúng không chỉ\nầm ĩ điếc tai,{TAG:0e0028001200040000cd0000} mà còn vứt lại\n{TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}xác ve{TAG:0e00000003000200ffff} vương vãi khắp nơi!\n{TAG:0e0028002900040000cd0000}Khi ấu trùng ve đến kỳ lột xác\nthành ve trưởng thành, bạn thấy đấy, {TAG:0e000a00000002000d00}chúng bám chặt\nvào thân cây rồi trút bỏ lớp vỏ ngoài.\n{TAG:0e0028000800040000cd0000}Rồi chúng cứ thế bỏ lại cái xác vỏ cũ rích\ncủa mình đu bám lủng lẳng ngay tại đó!{TAG:0e000a00000002002800}\n{TAG:0e0028002700040000cd0000}{TAG:0e000000020002004b00}Hành xử thật tồi tệ, quả thực là vậy{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028000b00040000cd0000}và cũng vô cùng đáng sợ nữa.{TAG:0e000000020002006400}"
)

MAP["TalkSNpc_USen/tkk/SP_tkk_HotelGuest.msbt.json:102_01"] = (
    "{TAG:0e0028000200040000cd0000}Xem ai tới này!{TAG:0e000a0002000000} Tôi đang ngồi nghỉ ngơi\nthảnh thơi một chút.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Thật tuyệt khi được thấy nhiều gương mặt\nthân quen.{TAG:0e000a00000002002800} Giờ tôi mới cảm nhận được không khí sôi nổi\ntừ phía hàng ghế khán giả chứ không phải từ sân khấu.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Ngoài ra, tôi muốn giữ mọi thứ ở đây thật\nlắng đọng và thư thái.{TAG:0e000a00000002002800} Nếu cậu muốn nán lại ngồi chơi\nmột lát,{TAG:0e000a0002000000} {TAG:0e0028002400040000cd0000}thì cứ tự nhiên nhé."
)

MAP["TalkSNpc_USen/spn/SP_spn_02_Commune.msbt.json:1106"] = (
    "{TAG:0e0028002000040000cd0000}Có chuyện gì hả bạn hiền?{TAG:0e000a00000002002800} À thì{TAG:0e006e0000000000}{TAG:0e0028003600040000cd0000}mấy chú chim non lông vàng\nđó là một ví dụ nè!{TAG:0e0014000200020007cd}{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Tụi nó trông có vẻ rất thích quanh quẩn\nbên cạnh tôi đấy.{TAG:0e0014000200020008cd} {TAG:0e0028000600040003cd0000}{TAG:0e000a0002000000}Tôi thích nghĩ rằng bản thân\ntỏa ra sự tĩnh tại và an yên thanh tịnh{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000800040000cd0000}Nhưng có lẽ chỉ đơn giản là tụi nó tưởng\ntôi là một bức tượng để tụi nó có thể phóng uế lên thôi{TAG:0e006e0000000000}"
)

MAP["TalkSNpc_USen/seo/SP_seo_word.msbt.json:229"] = (
    "{TAG:0e000000030002000100}Bị đóng khung lồng kính nghe có vẻ\nlà điều tốt nhỉ.{TAG:0e000a0002000000} Giống như người ta treo\ntranh ảnh của bạn lên đại sảnh danh vọng vậy.{TAG:0e00000003000200ffff}"
)

MAP["TalkNNpc_USen/B1_Bo/React/BO_React_GEvent_BirthdayP.msbt.json:002"] = (
    "{TAG:0e0028000700040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0003000000}! {TAG:0e0028000600040000cd0000}{TAG:0e000a0002000000}Cậu đang đi chơi\nvới {TAG:0e0073000000020000cd} đúng không?{TAG:0e00000004000000}{TAG:0e0028002000040000cd0000}Có người đang muốn nói chuyện\nvới {TAG:0e0073000000020000cd} nè, nhưng mà{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Chuyện này quan trọng lắm cơ và\nngười ta chỉ muốn nói khi hai người\nở riêng với nhau thôi. {TAG:0e000000020002004b00}Một điều bất ngờ đó!{TAG:0e000000020002006400}{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Cậu nhắn giùm là tí nữa ghé qua\nchơi được không? {TAG:0e000a00000002002800}Đi một mình thôi nhé?{TAG:0e000a00000002002800} {TAG:0e0028002200040000cd0000}Trước khi ngày hôm nay\nkhép lại nha?{TAG:0e000a0002000000}{TAG:0e0028000700040000cd0000}{TAG:0e000a0002000000} {TAG:0e000000020002004b00}Háo hức quá đi mất thôi!{TAG:0e000000020002006400}"
)

MAP["TalkNNpc_USen/B1_Bo/React/BO_React_First_Stranger.msbt.json:512_02"] = (
    "{TAG:0e0028001b00040000cd0000}Cậu là {TAG:0e006e0004000000} hả?{TAG:0e000a0002000000}\n{TAG:0e0028000300040000cd0000}Rất vui được làm quen với cậu nhé!{TAG:0e000a00000002002800}\nTớ là {TAG:0e006e000a000000}!{TAG:0e00000004000000}Tớ mới dọn tới đây thôi! Hôm nào tụi mình\nphải đi chơi với nhau mới được! Tớ sẽ kể cho cậu nghe\nvề mấy bạn sâu bọ và món ăn vặt khoái khẩu của tớ!"
)

MAP["TalkNNpc_USen/B1_Bo/React/BO_React_Receive_Easter.msbt.json:001"] = (
    "{TAG:0e0028002600040000cd0000}Cậu quay lại để lấy công thức làm\n{TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}vương miện Ngày Thỏ{TAG:0e00000003000200ffff} hả?{TAG:0e000a0002000000} Hay là cậu muốn tụ tập\nchơi cùng mấy bạn kiến thế?"
)

MAP["TalkNNpc_USen/G4_An/Free/AN_FreeA_AlwaysA.msbt.json:040_03"] = (
    "{TAG:0e0028000d00040000cd0000}Hồi chị còn bé, có một bà cụ suốt ngày ngồi chơi\ntrên chiếc ghế đá ở công viên.{TAG:0e000a0002000000} Trông cụ làm chị hơi sợ.{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}Thế rồi một hôm chị lấy hết can đảm tới chào, và rồi cụ\nbắt đầu nói chuyện.{TAG:0e000a0002000000} Cụ nói mãi.{TAG:0e000a0002000000} Rồi lại\nnói mãi.{TAG:0e000a00000002002800} {TAG:0e0028002a00040000cd0000}Đến mức trời tối mịt luôn!{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Dù sao thì tóm lại là,{TAG:0e000a0002000000} sau này nhóc mà\ncó thắc mắc gì về răng giả,{TAG:0e000a0002000000} cứ tới\nhỏi chị đây nè, {TAG:0e006e0005000000}."
)

MAP["TalkNNpc_USen/G4_An/Quest/AN_Quest_VisitP_End.msbt.json:102"] = (
    "{TAG:0e0028002500040000cd0000}Ghé chơi nhà nhóc vui ghê đó. Hôm nào tụi mình\nphải làm lại mới được!{TAG:0e000a00000002002800} {TAG:0e0028000200040000cd0000}Cảm ơn nhóc\nđã tiếp đón chị nha, {TAG:0e006e0005000000}!"
)

MAP["TalkNNpc_USen/G4_An/OneRoom/AN_FacilityEvent_Hospital.msbt.json:007_01"] = (
    "{TAG:0e0028002200040000cd0000}Nhóc dậy rồi à!{TAG:0e000a00000002002800} Nếu chỉ muốn kiếm chỗ ngồi\nchơi,{TAG:0e000a0002000000} {TAG:0e0028000500040000cd0000}thì chị cam đoan ghé quán cà phê\nsẽ vui hơn nhiều đấy,{TAG:0e000a0001000000} {TAG:0e006e0006000000}."
)

MAP["TalkNNpc_USen/G4_An/HotelGuest/AN_HotelGuest.msbt.json:1201_04"] = (
    "{TAG:0e0028003400040000cd0000}{TAG:0e000a0002000000}Nhóc có biết điểm tuyệt nhất khi đi\ndu lịch một mình là gì không?{TAG:0e000a0002000000} Đó là nếu tự dưng chị thích\nlàm cái gì,{TAG:0e000a0001000000} {TAG:0e0028000600040000cd0000}chị có thể xách mông lên làm ngay!{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Cơ mà khoản xếp đồ vào va li thì đúng là ác mộng thật.{TAG:0e000a0002000000} Biết mang cái gì khi chẳng tài nào\nđoán trước được mình sẽ hứng lên làm gì chứ?{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Cơ mà may là chị rất khoái nằm thư giãn\ntrong phòng khách sạn, ha?{TAG:0e000a0002000000} Vụ đó thì\nchị lúc nào cũng sẵn sàng rồi!{TAG:0e000a0001000000} {TAG:0e0028001400040000cd0000}Oa ha ha!"
)

MAP["TalkNNpc_USen/G4_An/React/AN_React_Quest_VisitP.msbt.json:002"] = (
    "{TAG:0e0028001c00040000cd0000}Ôi, này! {TAG:0e000a0002000000}Chị biết hẹn sang nhà nhóc\nchơi rồi, nhưưưng mà chắc không\nđược rồi, {TAG:0e006e0005000000}.{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Chị biết, chị biết chứ, {TAG:0e000a0002000000}chị đã hứa rồi mà.{TAG:0e000a0002000000} {TAG:0e0028002300040000cd0000}Chị\nsiêu {TAG:0e000a0001000000}CỰC KỲ xin lỗi nhóc vụ này nha!{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Lần sau chị thề sẽ không thế nữa đâu!{TAG:0e000a00000002002800} {TAG:0e0028003600040000cd0000}Tí nữa\nghé tìm chị rồi tụi mình tính lại nhé."
)

MAP["TalkNNpc_USen/G4_An/Spot/AN_Spot_Camp.msbt.json:001_01"] = (
    "{TAG:0e0028003100040000cd0000}Ở đây thích thật đấy.{TAG:0e000a0002000000} Chị cảm giác mình có thể ở chơi\ntrên đảo này cả mấy ngày trời luôn.{TAG:0e000a0002000000} Kiểu như,{TAG:0e000a0002000000} chị\nhoàn toàn có thể dọn về đây sống luôn đấy, {TAG:0e006e0005000000}."
)

MAP["TalkNNpc_USen/G4_An/Spot/AN_Spot_Camp.msbt.json:002_01"] = (
    "{TAG:0e0028003100040000cd0000}Ở đây thích thật đấy.{TAG:0e000a0002000000} Chị cảm giác mình có thể ở chơi\ntrên đảo này cả mấy ngày trời luôn.{TAG:0e000a0002000000} Kiểu như,{TAG:0e000a0002000000} chị\nhoàn toàn có thể dọn về đây sống luôn đấy, {TAG:0e006e0005000000}."
)

MAP["TalkNNpc_USen/G1_Fu/Free/FU_FreeA_First02.msbt.json:020"] = (
    "{TAG:0e0028000c00040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0005000000},{TAG:0e000a0002000000} ước gì mình đừng {TAG:0e0028000b00040000cd0000}đem quần áo\nra phơi ngay trước cơn mưa này."
)

MAP["TalkNNpc_USen/G1_Fu/GEvent/FU_GEvent_CatchFishFes.msbt.json:107"] = (
    "{TAG:0e0028000300040000cd0000}Được hòa mình vào thiên nhiên ngoài trời\ncó lẽ là điều mình thích nhất khi tham gia\nGiải đấu Câu cá này đấy.\n{TAG:0e0028000000040000cd0000}Tất nhiên là,{TAG:0e000a0001000000}{TAG:0e0028000600040000cd0000} có cơ hội đi dạo\nchơi cùng cậu là điều mình thích thứ hai\nđó nha, {TAG:0e006e0005000000}."
)

MAP["TalkNNpc_USen/G1_Fu/Quest/FU_Quest_VisitP_Begin.msbt.json:401"] = (
    "{TAG:0e0028003400040000cd0000}Hỏi thế này có vẻ hơi bất ngờ,{TAG:0e000a0001000000}\nnhưng cậu có muốn tụi mình cùng ghé\nsang nhà cậu trò chuyện một lát không?\n{TAG:0e0028003200040000cd0000}Đừng hiểu nhầm nhé,{TAG:0e000a0001000000} mình vẫn rất thích dạo chơi\nngoài trời mà.{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Chỉ là mình cũng thích tận hưởng thời gian\nấm cúng trong nhà nữa, {TAG:0e006e0005000000}."
)

MAP["TalkNNpc_USen/G1_Fu/React/FU_React_Cooking.msbt.json:007"] = (
    "{TAG:0e0028000600040000cd0000}Được rồi! Quay lại nấu nướng thôi nào!{TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000} À,\ncậu cứ thoải mái ở lại xem\nmình nấu nhé, {TAG:0e006e0006000000}."
)

MAP["TalkNNpc_USen/B4_Zk/GEvent/ZK_GEvent_Countdown.msbt.json:039"] = (
    "{TAG:0e0028000d00040000cd0000}Tôi nên làm gì trong giờ phút cuối cùng\ncủa năm {TAG:0e005a001b000000}{TAG:0e006e0000000000} này đây?{TAG:0e00000004000000}{TAG:0e0028001a00040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0005000000}, tôi đang ở bên cạnh\ncậu rồi còn gì! {TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000}Chẳng có cách nào dùng thời gian\ntuyệt vời hơn thế này nữa đâu."
)

MAP["TalkNNpc_USen/B4_Zk/Quest/ZK_Quest_VisitN_Begin.msbt.json:302"] = (
    "{TAG:0e0028000d00040000cd0000}Tụi mình đã hẹn nhau ngày mai rồi đúng chứ?{TAG:0e000a0002000000}\n{TAG:0e0028002500040000cd0000}Cậu có thể ghé qua bất cứ lúc nào cậu thích.{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Chỉ là, cậu biết đấy, đừng bắt tôi\nphải dài cổ đợi chờ tới tận nửa đêm đấy nhé,\n{TAG:0e006e0005000000}."
)

MAP["TalkNNpc_USen/B4_Zk/HotelGuest/ZK_HotelGuest.msbt.json:003_03"] = (
    "{TAG:0e0028002000040000cd0000}Này, tôi biết cậu đấy nhé. {TAG:0e000a0002000000}Cậu biết tôi không?{TAG:0e000a0002000000}\n{TAG:0e0028001800040000cd0000}Tôi là {TAG:0e006e000a000000} đây!{TAG:0e00000004000000}{TAG:0e0028003500040000cd0000}Chuẩn luôn, tôi biết quay lại {TAG:0e006e0008000000}\nlà một quyết định sáng suốt mà.{TAG:0e000a00000002002800}\n{TAG:0e0028000700040000cd0000}Vì tụi mình lại được hội ngộ đi chơi cùng nhau!{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Xin thứ lỗi, tôi chỉ thấy có chút cảm giác\n\"je ne sais quoi\" khó tả về chuyện này thôi. {TAG:0e000a00000002002800}{TAG:0e0028003600040000cd0000}Ý tôi là\nsiêu phấn khích đấy, {TAG:0e006e0006000000}!"
)

MAP["TalkNNpc_USen/B4_Zk/React/ZK_React_First_Acquaintance.msbt.json:202_01"] = (
    "{TAG:0e0028003100040000cd0000}Ai mà ngờ được chuyến cắm trại nho nhỏ\nlại dẫn tới cái duyên này cơ chứ{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}Cậu còn nhớ đúng không? {TAG:0e000a0002000000}Cậu đã mời\ntôi chuyển đến đây khi tụi mình ngồi chuyện trò\nở {TAG:0e000000030002000100}khu cắm trại{TAG:0e00000003000200ffff} đó?\n{TAG:0e0028002500040000cd0000}Chà, cho tới nay thì {TAG:0e006e0008000000}\nđáp ứng trên cả mong đợi luôn.{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Nơi này đúng là thiên đường! {TAG:0e000a0002000000}Và ở đây\nvẫn chưa bị ngập tràn bởi mấy đầu bếp\n{TAG:0e0087000700020000cd} nửa mùa đâu nhé.\n{TAG:0e0028003500040000cd0000}Tôi là người tiên phong đấy!"
)

MAP["TalkNNpc_USen/B2_Ha/GEvent/HA_GEvent_ChristmasEve.msbt.json:001_01"] = (
    "{TAG:0e0028000700040000cd0000}Cuối cùng Ngày Đồ Chơi cũng tới rồi!{TAG:0e000a0002000000} Tôi nóng lòng muốn được\ngặp gỡ giao lưu với Biệt đội Ông già Noel để xin chữ ký\nquá đi mất, {TAG:0e006e0006000000}!"
)

MAP["TalkNNpc_USen/B2_Ha/Quest/HA_Quest_CatchFishInsect_End.msbt.json:107"] = (
    "{TAG:0e0028002500040000cd0000}Tôi muốn bồ tèo bắt một chú bọ đang đậu\ntrên bông hoa!{TAG:0e000a00000002001e00} {TAG:0e0028000000040000cd0000}BẤT KỲ loại bọ nào đậu trên\nhoa cũng được tuốt, {TAG:0e006e0005000000}!{TAG:0e00000004000000}{TAG:0e0028003700040000cd0000}Chỉ cần rón rén tiếp cận gần mấy khóm\nhoa đó thôi.{TAG:0e000a0002000000} Cứ vờ như bồ tèo đang tìm cách\ncướp chốt gôn nhà vậy đó!"
)

MAP["TalkNNpc_USen/B2_Ha/Quest/HA_Quest_VisitN_Begin.msbt.json:402"] = (
    "{TAG:0e0028000d00040000cd0000}Đôi khi tôi chỉ muốn thảnh thơi ngồi\nở nhà tán gẫu với một người bạn\ntri kỷ{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Bồ tèo thấy sao? Muốn ghé qua\nchơi không, {TAG:0e006e0005000000}?"
)

MAP["TalkNNpc_USen/B2_Ha/OneRoom/HA_WherearenEvent_Once.msbt.json:064"] = (
    "{TAG:0e0028002000040000cd0000}Bồ tèo sẽ giúp tôi vụ này hả?{TAG:0e000a0003000000} {TAG:0e0028001500040000cd0000}Tuyệt, TUYỆT CÚ MÈO!{TAG:0e000a0003000000}\nTôi biết bồ tèo sẽ không bao giờ bỏ mặc tôi\nbơ vơ một mình mà!{TAG:0e000a0002000000} {TAG:0e0028000200040000cd0000}Cảm ơn nhé, {TAG:0e006e0005000000}!"
)

MAP["TalkNNpc_USen/B2_Ha/HotelGuest/HA_HotelGuest_NoRoom.msbt.json:042"] = (
    "{TAG:0e0028002700040000cd0000}Khoan đã.{TAG:0e000a0002000000} Tôi tưởng bồ tèo đang tụ tập\nđi chơi với mấy bạn tập gym chứ.{TAG:0e000a0002000000} Tôi không\nmuốn làm kỳ đà cản mũi đâu.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Cứ chạy bộ ghé lại đây khi mọi người về nhé.{TAG:0e000a0002000000}\n{TAG:0e0028002200040000cd0000}Tôi đợi được mà, {TAG:0e006e0005000000}."
)

MAP["TalkNNpc_USen/B2_Ha/Spot/HA_Spot_VisitP.msbt.json:100"] = (
    "{TAG:0e0028003700040000cd0000}Tôi ghé lúc này có phiền không? {TAG:0e000a0002000000}Tự dưng tôi hứng lên muốn\nqua chơi, thế là{TAG:0e006e0000000000}{TAG:0e000a0002000000}tôi có mặt ngay nè, {TAG:0e006e0005000000}!"
)

MAP["TalkNNpc_USen/B3_Ko/Approach/KO_ApproachG_Fireworks.msbt.json:003"] = (
    "{TAG:0e0028000c00040000cd0000}{TAG:0e000a0002000000}Chà, bực thật! {TAG:0e000a0001000000}Có vẻ túi đồ của cháu\nchật ních rồi đấy, {TAG:0e006e0006000000}.{TAG:0e00000004000000}{TAG:0e0028003700040000cd0000}Bác bảo này{TAG:0e006e0000000000} Hay là cháu đi dọn bớt đồ\ncho nhẹ túi đi, rồi bác sẽ giữ hộ món này\ncho tới lúc cháu quay lại nhé?"
)

MAP["TalkNNpc_USen/G2_Ge/Free/GE_FreeA_AlwaysA.msbt.json:032"] = (
    "{TAG:0e0028002400040000cd0000}Nghe này nghe này!{TAG:0e000a0002000000} Tớ PHẢI kể cho cậu nghe\nchuyện gì đã xảy ra lần gần nhất tớ đi chơi\nvới {TAG:0e006e000b00020000cd} mới được."
)

MAP["TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_Countdown.msbt.json:073"] = (
    "{TAG:0e0028001500040000cd0000}Được ở bên {TAG:0e006e0003000000}\nngay giây phút đầu năm mới! Tuyệt cú mèo!{TAG:0e00000004000000}Tớ, kiểu, đang VUI QUÁ ĐỖI luôn nè! Nơi chốn\ntớ ở, người tớ ở cùng! Năm nay chắc chắn\nsẽ là năm TUYỆT NHẤT đời!"
)

MAP["TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_BirthdayP_G.msbt.json:006"] = (
    "{TAG:0e0028000200040000cd0000}Tiệc sinh nhật của cậu vui hết nấc luôn,\n{TAG:0e006e0003000000}!{TAG:0e0028001500040000cd0000}{TAG:0e000a0002000000} Tớ khoái được tụ tập chơi đùa\nvới bạn bè vào ngày sinh nhật của họ lắm!"
)

MAP["TalkNNpc_USen/G2_Ge/Conv/GE_Conv_KO.msbt.json:007"] = (
    "Chuẩn không?!{TAG:0e0014000200020003cd}{TAG:0e000a0003000000} Thế rồi, kiểu, cháu đang ngồi chơi\nở nhà {TAG:0e006e000c00020000cd}{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}thì {TAG:0e006e000c00020000cd} bất thình lình tặng cho\ncháu một bộ trang phục lộng lẫy mà cháu đã\ntăm tia suốt mấy tuần liền luôn!\n{TAG:0e0028000300040000cd0000}Trời đất ơi! {TAG:0e000a0002000000}Món quà bất ngờ ngầu xỉu!\nCháu hạnh phúc đến mức, trời ạ, muốn\nXỈU UP XỈU DOWN tại chỗ luôn đó!{TAG:0e0028000100040000cd0000}{TAG:0e0028001c00040003cd0000}{TAG:0e0028000100040003cd0000}"
)

MAP["TalkNNpc_USen/G2_Ge/Select/GE_Select_General.msbt.json:005_03"] = (
    "{TAG:0e0028000b00040000cd0000}Thật á?!{TAG:0e000a0003000000}{TAG:0e0028003400040000cd0000} Cậu định bỏ mặc tớ\nlơ lửng không nói gì thế à?!"
)

MAP["TalkNNpc_USen/G2_Ge/React/GE_React_First_Acquaintance.msbt.json:211_01"] = (
    "{TAG:0e0028001b00040000cd0000}{TAG:0e000a0002000000}Chào {TAG:0e006e0003000000}!{TAG:0e000a00000002002800}{TAG:0e0028000000040000cd0000}\nThật tuyệt khi gặp lại cậu nha.{TAG:0e000a00000002002800}\nNhân tiện thì,{TAG:0e0028003b00040000cd0000}{TAG:0e000a0002000000} giờ tớ sống ở đây rồi đó!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Tớ tình cờ gặp {TAG:0e0073000000020000cd}\ntrong lúc đang la cà ở {TAG:0e000000030002000100}khu cắm trại{TAG:0e00000003000200ffff}.\nTụi tớ bắt đầu buôn chuyện{TAG:0e006e0000000000}{TAG:0e00000004000000}Và thế là chẳng mấy chốc tớ đã quyết định\ndọn về đây luôn! {TAG:0e0028001400040000cd0000}{TAG:0e000a0002000000}Một quyết định cuộc đời\nsiêu ngẫu hứng, nhưng vui hết nấc luôn đó, {TAG:0e006e0006000000}!"
)

MAP["TalkNNpc_USen/G2_Ge/React/GE_React_First_Acquaintance.msbt.json:301_02"] = (
    "{TAG:0e0028002200040000cd0000}Này, {TAG:0e006e0003000000}!{TAG:0e000a0002000000} {TAG:0e000000030002000100}{TAG:0e0028000200040000cd0000}{TAG:0e00000003000200ffff}Cảm ơn vì đã ghé chơi\ncùng tớ ở {TAG:0e000000030002000100}khu cắm trại{TAG:0e00000003000200ffff} nha!{TAG:0e000a0003000000} Tớ còn phải\ndỡ đồ đạc nữa, nhưng giờ tớ đã ở đây rồi!\n{TAG:0e0028003100040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0008000000} TUYỆT VỜI dã man luôn!{TAG:0e000a0002000000}\nHồi cắm trại ở đây tớ đã mê rồi, nhưng giờ\nthì tớ đổ đứ đừ nơi này luôn á!\n{TAG:0e0028002900040000cd0000}Cậu nhất định phải dẫn tớ đi xem TẤT TẦN TẬT\nmấy cảnh đẹp đấy nhé! Tớ cần tìm mấy góc xịn\nđể chụp ảnh bìa cho album ca nhạc mới nè!"
)

MAP["TalkNNpc_USen/G2_Ge/React/GE_React_First_Acquaintance.msbt.json:312_01"] = (
    "{TAG:0e0028001b00040000cd0000}Này, {TAG:0e006e0003000000}!{TAG:0e000a0001000000}\nDạo này cậu thế nào rồi?{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Giờ tớ sống trên đảo {TAG:0e006e0008000000} rồi đó!{TAG:0e00000004000000}{TAG:0e0028002200040000cd0000}{TAG:0e00320003000000}{TAG:0e0073000000020000cd} đã mời tớ\ndọn về đây khi tớ đang la cà chơi\nở {TAG:0e000000030002000100}khu cắm trại{TAG:0e00000003000200ffff} của cậu đó!\n{TAG:0e0028001500040000cd0000}Tớ đã tận hưởng cuộc sống tươi đẹp trên hòn đảo\n{TAG:0e006e0008000000} này được một thời gian rồi,\nvà nó phải gọi là siêu tuyệt vời luôn á, {TAG:0e006e0006000000}!"
)

MAP["TalkNNpc_USen/G2_Ge/React/GE_React_Quest_VisitP.msbt.json:003"] = (
    "{TAG:0e0028003800040000cd0000}Eo ơi. Tớ cảm thấy mình tệ thật đấy\nvì đã không tới chỗ cậu chơi như đã hẹn,\n{TAG:0e006e0003000000}.\nCó chuyện đột xuất quan trọng ập tới mất rồi.{TAG:0e000a0002000000}{TAG:0e0028000c00040000cd0000}\nDù vậy, tớ thật sự rất xin lỗi vì đã cho\ncậu leo cây như thế nha.\n{TAG:0e0028003700040000cd0000}Nhưng nếu cậu vẫn muốn tụ tập, tớ sẽ rất vui\nnếu cậu mời tớ lại vào dịp khác đấy,\n{TAG:0e006e0006000000}."
)

MAP["TalkNNpc_USen/G2_Ge/React/GE_React_Quest_VisitN.msbt.json:001"] = (
    "{TAG:0e0028003400040000cd0000}Ừm thì{TAG:0e006e0000000000} tớ đã đợi cậu ở nhà tớ\nkiểu như{TAG:0e006e0000000000}{TAG:0e0028003b00040000cd0000} DÀI CẢ CỔ LUÔN Á!{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Thôi nào, {TAG:0e006e0003000000}. Cậu chắc chắn\nđã quên béng vụ tụi mình hẹn đi chơi\nvới nhau rồi,{TAG:0e000a0002000000} phải không? {TAG:0e000a0004000000}{TAG:0e000a0002000000}{TAG:0e0028003900040000cd0000}Chán ghê chưa!{TAG:0e000a0002000000}{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Cơ mà tớ tha thứ cho cậu đó.{TAG:0e000a0002000000} Ý tớ là,{TAG:0e000a0001000000}{TAG:0e0028001400040000cd0000} chính tớ cũng suốt ngày\nquên xem mình đang phải có mặt ở đâu\nmà lại, {TAG:0e006e0006000000}!\n{TAG:0e0028000d00040000cd0000}Thậm chí lúc này tớ còn chẳng biết mình có đang\nphải có mặt ở chỗ nào khác không nữa cơ{TAG:0e006e0000000000}"
)

print(f"Part 1 loaded {len(MAP)} items.")
with open("tools/part1_data.json", "w", encoding="utf-8") as f:
    json.dump(MAP, f, ensure_ascii=False, indent=2)
