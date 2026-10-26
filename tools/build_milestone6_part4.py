import json
import re

tag_re = re.compile(r"\{TAG:[^}]+\}")

tests = [
  # 76: AN_Conv_HA [103]
  (
    "{TAG:0e0028003900040000cd0000}I'm gonna level with you{TAG:0e006e0000000000}{TAG:0e000a00000002002800} {TAG:0e0028002700040000cd0000}Those\nwords don't mean anything to me.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}I just wanna be able to stand up\nstraight after a day in the garden.{TAG:0e000a0002000000}\nCan you help me?",
    "{TAG:0e0028003900040000cd0000}Nói thật lòng với cậu nhé{TAG:0e006e0000000000}{TAG:0e000a00000002002800} {TAG:0e0028002700040000cd0000}Mấy thuật ngữ\nđao to búa lớn đó chị chẳng hiểu mô tê gì đâu.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Chị chỉ muốn có thể đứng thẳng lưng dậy\nsau một ngày cặm cụi cuốc đất làm vườn thôi.{TAG:0e000a0002000000}\nCậu giúp chị được không?"
  ),
  # 77: AN_Quest_Delivery_After [405]
  (
    "{TAG:0e0028001d00040000cd0000}Get outta here{TAG:0e006e0000000000}{TAG:0e000a0002000000} You OPENED it?!{TAG:0e000a0002000000}\nDon't you get what that box meant\nto me and {TAG:0e0073000100020000cd}?{TAG:0e00000004000000}{TAG:0e0028000800040000cd0000}Everything might be square between\nme and {TAG:0e0073000100020000cd}, {TAG:0e000a0002000000}{TAG:0e0028000800040000cd0000}but you\nand me are on thin ice, {TAG:0e006e0005000000}!",
    "{TAG:0e0028001d00040000cd0000}Thật không thể tin nổi{TAG:0e006e0000000000}{TAG:0e000a0002000000} Nhóc dám TỰ Ý BÓC HỘP RA Ư?!{TAG:0e000a0002000000}\nNhóc không hiểu chiếc hộp quà đó quan trọng thế nào\nvới chị và {TAG:0e0073000100020000cd} sao?{TAG:0e00000004000000}{TAG:0e0028000800040000cd0000}Mọi hiểu lầm có thể đã giải quyết xong xuôi giữa\nchị và {TAG:0e0073000100020000cd}, {TAG:0e000a0002000000}{TAG:0e0028000800040000cd0000}nhưng giữa nhóc\nvới chị thì nhóc liệu mà cẩn thận cái thân đấy, {TAG:0e006e0005000000}!"
  ),
  # 78: AN_Quest_Sick_End [007]
  (
    "{TAG:0e0028002b00040000cd0000}You here to check up on me?{TAG:0e000a0002000000}\nCOUGH! COUGH!{TAG:0e00000004000000}{TAG:0e0028000500040000cd0000}Thanks! {TAG:0e000a0002000000}That means a lot.{TAG:0e0028000100040000cd0000}",
    "{TAG:0e0028002b00040000cd0000}Nhóc sang đây để hỏi thăm sức khỏe chị đấy à?{TAG:0e000a0002000000}\nKHỤ! KHỤ!{TAG:0e00000004000000}{TAG:0e0028000500040000cd0000}Cảm ơn nhóc nhé! {TAG:0e000a0002000000}Chị cảm kích tấm lòng của nhóc lắm.{TAG:0e0028000100040000cd0000}"
  ),
  # 79: AN_Quest_LostProperty_End [050]
  (
    "{TAG:0e0028002900040000cd0000}I lost a book somewhere. {TAG:0e000a0002000000}No clue\nwhere, {TAG:0e000a0002000000}but it'd mean a lot to me if\nyou found it, {TAG:0e006e0005000000}.",
    "{TAG:0e0028002900040000cd0000}Chị bị rơi mất cuốn sách ở đâu đó rồi. {TAG:0e000a0002000000}Chẳng rõ\nlà rớt ở đâu nữa, {TAG:0e000a0002000000}nhưng nếu nhóc mà tìm lại được giùm chị thì chị biết ơn nhóc nhiều lắm, {TAG:0e006e0005000000}."
  ),
  # 80: AN_Quest_CatchFishInsect_End [026]
  (
    "{TAG:0e0028002000040000cd0000}Kind of a big fish to give up, huh?{TAG:0e000a0002000000}\nMakes sense to me.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Well, if you reel in somethin' else\nI might want, {TAG:0e000a0002000000}come get me. {TAG:0e000a0002000000}{TAG:0e0028002200040000cd0000}I'll take\nany freshwater critter you got!",
    "{TAG:0e0028002000040000cd0000}Con cá to thế này mà nhượng lại cho người khác thì tiếc thật đấy nhỉ?{TAG:0e000a0002000000}\nChị hiểu mà.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Thôi thì, nếu nhóc câu được con gì khác\nmà chị thích, {TAG:0e000a0002000000}cứ chạy qua tìm chị nhé. {TAG:0e000a0002000000}{TAG:0e0028002200040000cd0000}Bất kỳ loài cá nước ngọt nào nhóc đem tới chị cũng nhận hết!"
  ),
  # 81: AN_Facility_Tailor [103_03]
  (
    "{TAG:0e0028002700040000cd0000}This high-fashion stuff just doesn't\nmake sense to me.{TAG:0e000a00000002002800}{TAG:0e0028002600040000cd0000} Where did they\neven get the idea for these?",
    "{TAG:0e0028002700040000cd0000}Mấy cái mốt thời trang cao cấp này chị nhìn chẳng thấy thẩm thấu nổi gì cả.{TAG:0e000a00000002002800}{TAG:0e0028002600040000cd0000} Rốt cuộc người ta\nlấy ý tưởng quái dị từ đâu ra để thiết kế mấy bộ này vậy trời?"
  ),
  # 82: AN_HotelGuest_NoRoom [021_02]
  (
    "{TAG:0e0028000000040000cd0000}I only came for a quick day trip,{TAG:0e000a0001000000} {TAG:0e0028001f00040000cd0000}but\nnow my vacation brain's yelling at me\nfor not booking a room for the night.{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}It's OK, I guess.{TAG:0e000a0001000000} It'll mean more to\ncheck out on my next trip.{TAG:0e000a0002000000} Still{TAG:0e006e0000000000}",
    "{TAG:0e0028000000040000cd0000}Chị vốn chỉ định đi du ngoạn trong ngày rồi về thôi,{TAG:0e000a0001000000} {TAG:0e0028001f00040000cd0000}thế nhưng\ngiờ máu nghỉ dưỡng nổi lên làm chị tự trách mình\nsao không đặt phòng ở lại qua đêm cho sướng.{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Mà thôi cũng chẳng sao.{TAG:0e000a0001000000} Để dành khám phá thêm vào chuyến đi sau có khi lại háo hức hơn.{TAG:0e000a0002000000} Dù vậy{TAG:0e006e0000000000}"
  ),
  # 83: AN_HotelGuest_NoRoom [1021_02]
  (
    "{TAG:0e0028000000040000cd0000}I only came for a quick day trip,{TAG:0e000a0001000000} {TAG:0e0028001f00040000cd0000}but\nnow my vacation brain's yelling at me\nfor not booking a room for the night.{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}It's OK, I guess.{TAG:0e000a0001000000} It'll mean more to\ncheck out on my next trip.{TAG:0e000a0002000000} Still{TAG:0e006e0000000000}",
    "{TAG:0e0028000000040000cd0000}Chị vốn chỉ định đi du ngoạn trong ngày rồi về thôi,{TAG:0e000a0001000000} {TAG:0e0028001f00040000cd0000}thế nhưng\ngiờ máu nghỉ dưỡng nổi lên làm chị tự trách mình\nsao không đặt phòng ở lại qua đêm cho sướng.{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Mà thôi cũng chẳng sao.{TAG:0e000a0001000000} Để dành khám phá thêm vào chuyến đi sau có khi lại háo hức hơn.{TAG:0e000a0002000000} Dù vậy{TAG:0e006e0000000000}"
  ),
  # 84: AN_React_MoveOut [001]
  (
    "{TAG:0e0028002000040000cd0000}Hey, {TAG:0e006e0003000000}!{TAG:0e000a0002000000} Glad you\ncame by.{TAG:0e000a00000002002800} {TAG:0e0028003200040000cd0000}It's been real,{TAG:0e000a0002000000} but I've\nfinally decided it's time to move on.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Thanks a bunch for the advice the\nother day.{TAG:0e000a0002000000} It really meant a lot.{TAG:0e00000004000000}{TAG:0e0028003800040000cd0000}Um,{TAG:0e000a0002000000} I wish I could leave you with a\nsmile, but{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028000b00040000cd0000}yeah, I'm really gonna\nmiss you, {TAG:0e006e0005000000}.{TAG:0e00000004000000}{TAG:0e0028001000040000cd0000}Don't forget me, alright?",
    "{TAG:0e0028002000040000cd0000}Chào nhóc, {TAG:0e006e0003000000}!{TAG:0e000a0002000000} Mừng là nhóc\nđã ghé qua chào chị.{TAG:0e000a00000002002800} {TAG:0e0028003200040000cd0000}Ở đây vui thật đấy,{TAG:0e000a0002000000} nhưng cuối cùng\nchị cũng quyết định đã đến lúc phải cất bước lên đường rồi.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Cảm ơn nhóc rất nhiều vì lời khuyên chân thành hôm nọ nhé.{TAG:0e000a0002000000} Lời khuyên đó có ý nghĩa quý giá với chị lắm.{TAG:0e00000004000000}{TAG:0e0028003800040000cd0000}Ừm,{TAG:0e000a0002000000} chị cũng muốn tiễn biệt nhóc bằng một nụ cười rạng rỡ, nhưng mà{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028000b00040000cd0000}haizz, chị chắc chắn sẽ nhớ nhóc nhiều lắm đấy, {TAG:0e006e0005000000}.{TAG:0e00000004000000}{TAG:0e0028001000040000cd0000}Đừng quên chị đấy nhé, biết chưa?"
  ),
  # 85: AN_React_Watching_Insect [008]
  (
    "This thing's such a vivid purple{TAG:0e006e0000000000}{TAG:0e000a0002000000}\nOh! {TAG:0e000a0002000000}It's a {TAG:0e00320000000400000103cd}great purple emperor.{TAG:0e000a0002000000}\nYeah, that makes sense, then.",
    "Sinh vật này có sắc tím rực rỡ ghê chưa kìa{TAG:0e006e0000000000}{TAG:0e000a0002000000}\nỒ! {TAG:0e000a0002000000}Thì ra là loài bướm {TAG:0e00320000000400000103cd}great purple emperor.{TAG:0e000a0002000000}\nỪ, thảo nào mà màu tím trông quý phái thế."
  ),
  # 86: FU_FreeD_RumorP_Action [158]
  (
    "{TAG:0e0028002000040000cd0000}Did you sleep at all last night?{TAG:0e000a0002000000}{TAG:0e0028003400040000cd0000} Oh,\nit's just I heard that you drank a ton\nof coffee yesterday, is all.\n{TAG:0e0028000600040000cd0000}But I can't say I blame you. The café\ndoes brew a mean cup.{TAG:0e000a0002000000} {TAG:0e0028000400040000cd0000}It's worth the\nsleep deprivation, {TAG:0e006e0006000000}!",
    "{TAG:0e0028002000040000cd0000}Đêm qua bạn có chợp mắt được chút nào không đấy?{TAG:0e000a0002000000}{TAG:0e0028003400040000cd0000} À,\ntại mình nghe nói hôm qua bạn uống nhiều cà phê lắm, nên hỏi thăm vậy thôi.\n{TAG:0e0028000600040000cd0000}Nhưng mình cũng không trách bạn đâu. Cà phê ở quán bác Brewster pha ngon đỉnh chóp thật sự.{TAG:0e000a0002000000} {TAG:0e0028000400040000cd0000}Có phải mất ngủ một chút cũng bõ công thưởng thức, {TAG:0e006e0006000000}!"
  ),
  # 87: FU_FreeC_FurnitureP_Genre [028]
  (
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028001a00040000cd0000}My picture, {TAG:0e006e0003000000}!{TAG:0e000a00000002002800}\nYou have it in your home!{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028003200040000cd0000}Sorry. {TAG:0e000a0001000000}It just means so much to\nme, {TAG:0e006e0006000000}.",
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028001a00040000cd0000}Ảnh chụp của mình kìa, {TAG:0e006e0003000000}!{TAG:0e000a00000002002800}\nBạn trưng bày nó trang trọng trong nhà bạn luôn!{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028003200040000cd0000}Xin lỗi bạn nha. {TAG:0e000a0001000000}Nhìn thấy bạn trân trọng bức ảnh như vậy mình xúc động và hạnh phúc lắm, {TAG:0e006e0006000000}."
  ),
  # 88: FU_FreeC_RoomG [002]
  (
    "{TAG:0e0028000200040000cd0000}So here's{TAG:0e000a0001000000} where you sleep at night!{TAG:0e00000004000000}{TAG:0e0028000500040000cd0000}You make a little more sense to me{TAG:0e000a0002000000}\nnow that I can see{TAG:0e000a0001000000} how you live.",
    "{TAG:0e0028000200040000cd0000}Hóa ra đây{TAG:0e000a0001000000} là nơi bạn ngả lưng ngủ mỗi đêm!{TAG:0e00000004000000}{TAG:0e0028000500040000cd0000}Mình cảm giác hiểu thêm phần nào về con người bạn rồi đó{TAG:0e000a0002000000}\nkhi được tận mắt ngắm nhìn{TAG:0e000a0001000000} không gian sống ấm cúng của bạn."
  ),
  # 89: FU_GEvent_ChristmasEve [059]
  (
    "{TAG:0e0028003700040000cd0000}I know I could give you a gift at any\ntime, but it means more to me on Toy Day.{TAG:0e000a0002000000} {TAG:0e0028002200040000cd0000}Thanks for indulging me!",
    "{TAG:0e0028003700040000cd0000}Mình biết là ngày nào mình cũng có thể tặng quà cho bạn được, nhưng trao quà đúng Ngày Hội Đồ Chơi lại mang ý nghĩa đặc biệt hơn nhiều đối với mình.{TAG:0e000a0002000000} {TAG:0e0028002200040000cd0000}Cảm ơn bạn đã chiều theo ý mình nhé!"
  ),
  # 90: FU_GEvent_ChristmasEve [158]
  (
    "{TAG:0e0028001c00040000cd0000}You got me{TAG:0e006e0000000000}cash? {TAG:0e000a00000002002800}{TAG:0e0028000b00040000cd0000}I don't know\nabout this{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000500040000cd0000}I thought you were going to give me\nsomething meaningful that I'd always\nbe able to remember you by.{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Money isn't exactly what I had in\nmind, {TAG:0e006e0006000000}.",
    "{TAG:0e0028001c00040000cd0000}Bạn tặng mình{TAG:0e006e0000000000}tiền mặt sao? {TAG:0e000a00000002002800}{TAG:0e0028000b00040000cd0000}Mình chẳng biết nói sao nữa{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000500040000cd0000}Mình cứ ngỡ bạn sẽ trao tặng cho mình một kỷ vật ý nghĩa để mình có thể luôn nhớ về bạn mỗi khi ngắm nhìn cơ.{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Tiền mặt thực sự không phải là thứ mình mong đợi trong dịp này, {TAG:0e006e0006000000}."
  ),
  # 91: FU_GEvent_Harvest [1011_02]
  (
    "{TAG:0e0028000b00040000cd0000}I'm short on the {TAG:0e008c001a0002000000}\nI need for this dish. {TAG:0e000a0002000000}{TAG:0e0028002a00040000cd0000}Isn't that\nalways the way?{TAG:0e00000004000000}{TAG:0e0028003400040000cd0000}It would mean a lot to me if I could\nborrow some from you. {TAG:0e000a00000002002800}I'll give you\nsomething from my pantry in return!",
    "{TAG:0e0028000b00040000cd0000}Mình đang bị thiếu mất món {TAG:0e008c001a0002000000}\ncần thiết cho món ăn này. {TAG:0e000a0002000000}{TAG:0e0028002a00040000cd0000}Lúc nào cũng dính phải tình cảnh trớ trêu như vậy nhỉ?{TAG:0e00000004000000}{TAG:0e0028003400040000cd0000}Mình sẽ biết ơn bạn nhiều lắm nếu được bạn cho mượn một ít. {TAG:0e000a00000002002800}Mình sẽ đổi lại cho bạn một món khác từ chạn bếp của mình để đáp lễ nha!"
  ),
  # 92: FU_GEvent_Harvest [2010]
  (
    "{TAG:0e0028002900040000cd0000}The food in the plaza was lovely.\nIt fed me down to my soul, if that\nmakes sense. {TAG:0e000a00000002002800}{TAG:0e0028000300040000cd0000}I love Turkey Day!{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Fresh ingredients, good meals, a nice\nday with my neighbors{TAG:0e006e0000000000} {TAG:0e000a0002000000}{TAG:0e0028001500040000cd0000}Yep, this is\none for the diary, {TAG:0e006e0006000000}.",
    "{TAG:0e0028002900040000cd0000}Món ăn ngoài quảng trường ngon tuyệt cú mèo luôn.\nNó sưởi ấm và xoa dịu đến tận sâu trong tâm hồn mình ấy, nếu ví von như thế nghe có vẻ hợp lý. {TAG:0e000a00000002002800}{TAG:0e0028000300040000cd0000}Mình yêu Lễ Tạ Ơn Turkey Day quá đi mất!{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Nguyên liệu tươi ngon, bữa ăn ấm cúng, một ngày chan hòa bên bà con lối xóm{TAG:0e006e0000000000} {TAG:0e000a0002000000}{TAG:0e0028001500040000cd0000}Chắc chắn rồi, ngày này xứng đáng được ghi nhớ trong nhật ký, {TAG:0e006e0006000000}."
  ),
  # 93: FU_ApproachC_Want [115]
  (
    "{TAG:0e0028000300040000cd0000}Thank you so,{TAG:0e000a0002000000} so much!{TAG:0e000a00000002002800} You can't\nknow{TAG:0e000a0001000000} how much this means to me!",
    "{TAG:0e0028000300040000cd0000}Cảm ơn bạn nhiều,{TAG:0e000a0002000000} nhiều lắm luôn nha!{TAG:0e000a00000002002800} Bạn không thể\nbiết được{TAG:0e000a0001000000} mình trân quý món đồ này nhường nào đâu!"
  ),
  # 94: FU_ApproachC_Want [205]
  (
    "{TAG:0e0028001500040000cd0000}You have no idea how much this\nmeans to me,{TAG:0e000a0002000000} {TAG:0e006e0003000000}!{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0005000000},{TAG:0e000a0002000000} I'll treasure this.{TAG:0e0028000600040000cd0000}",
    "{TAG:0e0028001500040000cd0000}Bạn không tưởng tượng nổi mình hạnh phúc\nvà trân quý món này đến mức nào đâu,{TAG:0e000a0002000000} {TAG:0e006e0003000000}!{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0005000000},{TAG:0e000a0002000000} mình nhất định sẽ nâng niu giữ gìn cẩn thận.{TAG:0e0028000600040000cd0000}"
  ),
  # 95: FU_Quest_Delivery_Cloth [201]
  (
    "{TAG:0e0028002500040000cd0000}Makes sense that {TAG:0e0073000100020001cd}{TAG:0e000a0002000000}\nwould know {TAG:0e0028000300040000cd0000}what looks\ngood on me.",
    "{TAG:0e0028002500040000cd0000}Chẳng trách mà {TAG:0e0073000100020001cd}{TAG:0e000a0002000000}\nlại tinh ý biết rõ {TAG:0e0028000300040000cd0000}mẫu đồ nào\nmặc lên sẽ tôn dáng mình đến thế."
  ),
  # 96: FU_Quest_Delivery_Begin [104]
  (
    "{TAG:0e0028001500040000cd0000}Oh, this means so much!{TAG:0e000a00000002002800}\nThank you.{TAG:0e000a00000002001e00} {TAG:0e0028000600040000cd0000}Here's the gift.",
    "{TAG:0e0028001500040000cd0000}Ôi, bạn nhận lời giúp mình mừng quá chừng!{TAG:0e000a00000002002800}\nCảm ơn bạn nhiều nha.{TAG:0e000a00000002001e00} {TAG:0e0028000600040000cd0000}Món quà cần gửi đây nhé."
  ),
  # 97: FU_React_First_Acquaintance [302_01]
  (
    "{TAG:0e0028002200040000cd0000}Good to see you,{TAG:0e000a0002000000} {TAG:0e006e0003000000}!{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Thanks for making me feel welcome{TAG:0e000a0002000000}\nwhile I was staying at the {TAG:0e000000030002000100}campsite{TAG:0e00000003000200ffff}. {TAG:0e00000004000000}{TAG:0e0028003400040000cd0000}It meant a lot to me{TAG:0e000a0002000000} when you said\nI should move here,{TAG:0e000a0002000000} {TAG:0e006e0005000000}.{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}You inspired me{TAG:0e000a0002000000} to become an actual\nresident of {TAG:0e006e0009000000}!{TAG:0e0028000600040000cd0000}",
    "{TAG:0e0028002200040000cd0000}Rất vui được gặp lại bạn,{TAG:0e000a0002000000} {TAG:0e006e0003000000}!{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Cảm ơn bạn đã luôn đón tiếp mình nồng hậu{TAG:0e000a0002000000}\ntrong suốt thời gian mình ghé chơi {TAG:0e000000030002000100}khu cắm trại{TAG:0e00000003000200ffff} nhé. {TAG:0e00000004000000}{TAG:0e0028003400040000cd0000}Mình thực sự cảm kích vô cùng{TAG:0e000a0002000000} khi nghe bạn ngỏ lời mời\nmình chuyển về đây sinh sống,{TAG:0e000a0002000000} {TAG:0e006e0005000000}.{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Chính bạn đã truyền cảm hứng{TAG:0e000a0002000000} để mình chính thức trở thành\nmột cư dân của đảo {TAG:0e006e0009000000} đấy!{TAG:0e0028000600040000cd0000}"
  ),
  # 98: FU_React_MoveOut [002]
  (
    "{TAG:0e0028000200040000cd0000}I was hoping we could talk before \nI left the island,{TAG:0e000a0002000000} {TAG:0e006e0003000000}.{TAG:0e00000004000000}{TAG:0e0028003400040000cd0000}Your advice meant a lot to me{TAG:0e000a0002000000}\nwhen I was trying to decide\n{TAG:0e0028002500040000cd0000}whether I should move.\n{TAG:0e0028003400040000cd0000}I'm a little sad to be leaving,{TAG:0e000a0002000000} but\n{TAG:0e0028000700040000cd0000}I'll be hoping for the best for you!{TAG:0e0028000600040000cd0000}",
    "{TAG:0e0028000200040000cd0000}Mình cứ mong được trò chuyện với bạn đôi câu\ntrước khi rời đảo,{TAG:0e000a0002000000} {TAG:0e006e0003000000}.{TAG:0e00000004000000}{TAG:0e0028003400040000cd0000}Lời khuyên của bạn có ý nghĩa vô cùng lớn đối với mình{TAG:0e000a0002000000}\ntrong lúc mình đang băn khoăn trăn trở\n{TAG:0e0028002500040000cd0000}liệu có nên chuyển đi nơi khác hay không.\n{TAG:0e0028003400040000cd0000}Dù có chút bùi ngùi tiếc nuối khi phải chia tay,{TAG:0e000a0002000000} nhưng\n{TAG:0e0028000700040000cd0000}mình luôn cầu chúc những điều tuyệt vời nhất sẽ đến với bạn!{TAG:0e0028000600040000cd0000}"
  ),
  # 99: FU_Spot_MysteryTour [006]
  (
    "{TAG:0e0028003b00040000cd0000}Move to {TAG:0e006e0009000000}?{TAG:0e000a0003000000}\n{TAG:0e0028002000040000cd0000}That's{TAG:0e000a0001000000}{TAG:0e006e0000000000}an interesting idea!{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}You know,{TAG:0e000a0002000000} I think I might've gotten in\ntouch with your island about moving\nthere a while ago,{TAG:0e000a0002000000} {TAG:0e006e0005000000}{TAG:0e000a0001000000}{TAG:0e006e0000000000}\n{TAG:0e0028001400040000cd0000}What are the odds that I'd run into\nsomeone from {TAG:0e006e0009000000}\nhere?\n{TAG:0e0028000600040000cd0000}Anyway,{TAG:0e000a0002000000} your support means a lot.{TAG:0e000a0002000000}\n{TAG:0e0028002900040000cd0000}I think I'll start packing to move{TAG:0e000a0002000000} as\nsoon as I get back from this tour!",
    "{TAG:0e0028003b00040000cd0000}Chuyển đến đảo {TAG:0e006e0009000000} ở ư?{TAG:0e000a0003000000}\n{TAG:0e0028002000040000cd0000}Đó quả là{TAG:0e000a0001000000}{TAG:0e006e0000000000}một ý tưởng vô cùng thú vị!{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Bạn biết không,{TAG:0e000a0002000000} hình như hồi trước mình từng tìm hiểu\nvà liên hệ về việc chuyển đến sống ở đảo của bạn rồi đó,{TAG:0e000a0002000000} {TAG:0e006e0005000000}{TAG:0e000a0001000000}{TAG:0e006e0000000000}\n{TAG:0e0028001400040000cd0000}Đúng là duyên số kỳ diệu khi mình lại tình cờ gặp gỡ\nđược người từ hòn đảo {TAG:0e006e0009000000}\nngay tại nơi này nhỉ?\n{TAG:0e0028000600040000cd0000}Dù sao thì,{TAG:0e000a0002000000} sự ủng hộ nhiệt tình của bạn mang ý nghĩa rất lớn với mình.{TAG:0e000a0002000000}\n{TAG:0e0028002900040000cd0000}Mình sẽ bắt tay vào thu dọn đồ đạc để dọn nhà{TAG:0e000a0002000000} ngay\nkhi trở về sau chuyến du lịch bí ẩn này luôn!"
  ),
  # 100: OT_FreeA_Always [022_02]
  (
    "{TAG:0e0028002900040000cd0000}It delves deep into the wild and crazy\nlife of a beloved-yet-controversial\n{TAG:0e0087000600020001cd} star.\nOf course,{TAG:0e000a0001000000} {TAG:0e0028002700040000cd0000}I don't normally go in for\nstories about {TAG:0e0087000600020001cd}. {TAG:0e000a00000002002800}{TAG:0e0028003200040000cd0000}But,{TAG:0e000a0001000000} I\nconfess, {TAG:0e000a0001000000}I find the show enthralling.\n{TAG:0e0028001b00040000cd0000}It nearly inspired me to try the sport\nmyself!{TAG:0e000a00000002002800}{TAG:0e0028000000040000cd0000} Alas, I'm allergic to sweating.{TAG:0e000a0002000000}\n{TAG:0e0028001200040000cd0000}I suppose it just wasn't meant to be.",
    "{TAG:0e0028002900040000cd0000}Bộ phim đào sâu vào cuộc đời đầy cuồng nhiệt và sóng gió\ncủa một ngôi sao {TAG:0e0087000600020001cd} vừa được săn đón lại vừa chịu nhiều tranh cãi.\nDĩ nhiên,{TAG:0e000a0001000000} {TAG:0e0028002700040000cd0000}bình thường tôi chẳng hề hứng thú với\nmấy câu chuyện về {TAG:0e0087000600020001cd} đâu. {TAG:0e000a00000002002800}{TAG:0e0028003200040000cd0000}Nhưng,{TAG:0e000a0001000000} tôi\nphải thú thật là, {TAG:0e000a0001000000}tôi thấy chương trình này lôi cuốn đến kỳ lạ.\n{TAG:0e0028001b00040000cd0000}Nó gần như truyền cảm hứng thôi thúc tôi đích thân thử sức với bộ môn thể thao đó luôn đấy!{TAG:0e000a00000002002800}{TAG:0e0028000000040000cd0000} Than ôi, cơ địa tôi lại dị ứng với việc đổ mồ hôi nhễ nhại.{TAG:0e000a0002000000}\n{TAG:0e0028001200040000cd0000}Tôi e là đôi bên vốn dĩ chẳng có duyên phận với nhau rồi."
  )
]

def validate():
    with open("tools/milestone6_targets_verified.json", "r", encoding="utf-8") as f:
        targets = json.load(f)
    
    assert len(tests) == 25
    res = {}
    for i, (src, dst) in enumerate(tests):
        target_idx = i + 75
        t = targets[target_idx]
        src_tags = tag_re.findall(src)
        dst_tags = tag_re.findall(dst)
        raw_tags = tag_re.findall(t["src"])
        
        assert src.strip() == t["src"].strip(), f"Item {target_idx+1} src mismatch!\nGot: {repr(src.strip())}\nExp: {repr(t['src'].strip())}"
        assert src_tags == dst_tags, f"Item {target_idx+1} tags mismatch between test src and dst!"
        assert raw_tags == dst_tags, f"Item {target_idx+1} tags mismatch between raw src and dst!"
        print(f"Item {target_idx+1}: PASSED ({len(src_tags)} tags)")
        
        key = f"{t['file']}:{t['label']}"
        res[key] = {
            "file": t["file"],
            "label": t["label"],
            "category": t.get("category", ""),
            "old_src": t["src"],
            "old_dst": t["dst"],
            "new_text": dst
        }
    print("\nALL 25 items in Part 4 PASSED tag validation!")
    return res

if __name__ == "__main__":
    validate()
