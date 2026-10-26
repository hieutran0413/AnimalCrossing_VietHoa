import json
import re

TAG_REGEX = re.compile(r"\{TAG:[0-9a-fA-F]+\}")

tests = [
  # 26: DIALOG_Region [Item_14339]
  (
    "Event: {TAG:0e000000030002000100}Obon{TAG:0e00000003000200ffff}\nCelebrated mainly in Japan, it is said\nthat ancestral spirits will visit the living\nbeginning on August 13th, arriving on\ncreatures made from cucumber and\neggplant before departing once\nmore on the 16th.",
    "Sự kiện: {TAG:0e000000030002000100}Lễ hội Obon{TAG:0e00000003000200ffff}\nĐược tổ chức chủ yếu tại Nhật Bản. Tương truyền\nrằng linh hồn tổ tiên sẽ về thăm dương gian từ\nngày 13 tháng 8 trên lưng những linh vật cưỡi\nlàm bằng dưa leo và cà tím, rồi lại khởi hành\ntrở về thế giới bên kia vào ngày 16."
  ),
  # 27: STR_ItemName_00_Ftr [Ftr_14300]
  (
    "{TAG:0e00320000000400000103cd}cucumber horse",
    "{TAG:0e00320000000400000103cd}ngựa dưa leo"
  ),
  # 28: FU_FreeA_ClothesP [220]
  (
    "{TAG:0e0028000600040000cd0000}Well, now! {TAG:0e000a0001000000}Don't you just make the\nsweetest little kappa.{TAG:0e000a0002000000} I really like\nyour outfit today, {TAG:0e006e0003000000}!{TAG:0e00000004000000}Let's see{TAG:0e006e0000000000} Kappas like cucumbers.{TAG:0e000a0002000000}\nI don't have any, but{TAG:0e006e0000000000}{TAG:0e000a0002000000} {TAG:0e0028001400040000cd0000}Oh! {TAG:0e000a0001000000}Silly me.{TAG:0e000a0002000000}\nI already forgot it's just a costume.",
    "{TAG:0e0028000600040000cd0000}Ôi chao! {TAG:0e000a0001000000}Bạn hóa trang thành chú kappa trông đáng yêu quá chừng.{TAG:0e000a0002000000} Mình thực sự rất thích\nbộ đồ hôm nay của bạn đó, {TAG:0e006e0003000000}!{TAG:0e00000004000000}Để xem nào{TAG:0e006e0000000000} Kappa rất thích ăn dưa leo.{TAG:0e000a0002000000}\nMình thì lại chẳng có quả nào ở đây, nhưng mà{TAG:0e006e0000000000}{TAG:0e000a0002000000} {TAG:0e0028001400040000cd0000}Ôi! {TAG:0e000a0001000000}Lẩm cẩm quá.{TAG:0e000a0002000000}\nMình lại quên khuấy mất đây chỉ là đồ hóa trang thôi."
  ),
  # 29: BO_Spot_WherearenMainField [202]
  (
    "{TAG:0e0028000600040000cd0000}OK!{TAG:0e000a0002000000} But now why do I suddenly feel\nlike I've got butterflies in my tummy?{TAG:0e000a00000002002800}\n{TAG:0e0028001400040000cd0000}A huh huh huh!{TAG:0e000a0002000000} Butterflies tickle!",
    "{TAG:0e0028000600040000cd0000}Được luôn!{TAG:0e000a0002000000} Nhưng sao tự nhiên tớ lại thấy nôn nao\nnhư có bầy bươm bướm bay lượn trong bụng thế này nhỉ?{TAG:0e000a00000002002800}\n{TAG:0e0028001400040000cd0000}A ha ha ha!{TAG:0e000a0002000000} Bươm bướm làm nhột quá chừng!"
  ),
  # 30: SP_sza_50_IslandEvaluation [021]
  (
    "{TAG:0e0028002900040000cd0000}According to recent feedback,\nthe general sentiment is that this\nisland lacks {TAG:0e000000030002000100}appealing scenery{TAG:0e00000003000200ffff}.\n{TAG:0e0028000d00040000cd0000}Well, I think there's only one way\nto respond to this information{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028001e00040000cd0000}{TAG:0e000a0002000000}{TAG:0e00000004000000}{TAG:0e0028000300040000cd0000}{TAG:0e000000030002000100}Decorate the entire island{TAG:0e00000003000200ffff},\nhead to toe{TAG:0e006e0000000000}{TAG:0e0028003200040000cd0000}{TAG:0e000a0002000000}or stream to sea!",
    "{TAG:0e0028002900040000cd0000}Theo các phản hồi gần đây,\nấn tượng chung của mọi người là hòn đảo của chúng ta\nvẫn còn thiếu {TAG:0e000000030002000100}cảnh quan hấp dẫn{TAG:0e00000003000200ffff}.\n{TAG:0e0028000d00040000cd0000}Và tôi tin rằng chỉ có một cách duy nhất\nđể chúng ta đáp lại những góp ý này{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028001e00040000cd0000}{TAG:0e000a0002000000}{TAG:0e00000004000000}{TAG:0e0028000300040000cd0000}{TAG:0e000000030002000100}Trang hoàng lại toàn bộ hòn đảo{TAG:0e00000003000200ffff},\ntừ đầu đến chân{TAG:0e006e0000000000}{TAG:0e0028003200040000cd0000}{TAG:0e000a0002000000}, từ đầu nguồn ra tới tận biển khơi!"
  ),
  # 31: SP_hgc [010]
  (
    "{TAG:0e0028000200040000cd0000}There you go. It's {TAG:0e00320002000000}\n{TAG:0e000000030002000100}{TAG:0e007d00000002000000}{TAG:0e00000003000200ffff}.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}All you have to do is keep this\npiece in mind as you put together\n{TAG:0e00320002000000}{TAG:0e000000030002000100}{TAG:0e008c000300020000cd}{TAG:0e00000003000200ffff} outfit.\nIf you're not sure what to do,{TAG:0e0028002200040000cd0000}\njust wear something that would\ngo well with it.\n{TAG:0e0028000300040000cd0000}If you coordinate everything from\nhead to toe, that would be sooo\n\"fab.\"\n{TAG:0e0028003700040000cd0000}Well, that's what they say in the\nfashion business, anyway.",
    "{TAG:0e0028000200040000cd0000}Của bạn đây. Món này là {TAG:0e00320002000000}\n{TAG:0e000000030002000100}{TAG:0e007d00000002000000}{TAG:0e00000003000200ffff}.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Bạn chỉ cần lấy món đồ này làm điểm nhấn khi phối\n{TAG:0e00320002000000}{TAG:0e000000030002000100}{TAG:0e008c000300020000cd}{TAG:0e00000003000200ffff} cho trang phục của mình.\nNếu bạn chưa biết bắt đầu từ đâu,{TAG:0e0028002200040000cd0000}\ncứ chọn mặc thêm những món thật ăn rơ với nó là được.\n{TAG:0e0028000300040000cd0000}Nếu bạn phối đồ ton-sur-ton từ đầu đến chân,\nthì bộ cánh sẽ cực kỳ \"thời thượng\" luôn đấy.\n{TAG:0e0028003700040000cd0000}À mà, đó là cách giới thời trang vẫn hay khen ngợi thôi nhé."
  ),
  # 32: BO_HotelGuest [91002_01]
  (
    "{TAG:0e0028001a00040000cd0000}Whoa,{TAG:0e000a0001000000} are you really inviting me to a\nhotel?{TAG:0e000a0002000000} And a VIP room, even?!{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Of course I wanna go!{TAG:0e000a0002000000} {TAG:0e0028002500040000cd0000}I'll throw some\nclean-ish clothes in a bag and head\nover there right away, {TAG:0e006e0006000000}!",
    "{TAG:0e0028001a00040000cd0000}U oa,{TAG:0e000a0001000000} cậu thực sự mời tớ đến khách sạn nghỉ ngơi hả?{TAG:0e000a0002000000} Lại còn là phòng VIP nữa cơ á?!{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Tất nhiên là tớ muốn đi rồi!{TAG:0e000a0002000000} {TAG:0e0028002500040000cd0000}Tớ sẽ nhét vội mấy bộ đồ tương đối sạch vào túi rồi phi qua đó ngay đây, {TAG:0e006e0006000000}!"
  ),
  # 33: AN_HotelGuest_NoRoom [021_01]
  (
    "{TAG:0e0028000000040000cd0000}So, get this{TAG:0e006e0000000000}{TAG:0e000a0001000000} {TAG:0e0028003700040000cd0000}I just kinda impulsively\nstood up and came here, and I didn't\nbook a place to stay.{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}I'd really hoped to hang out a little\nlonger, but I probably oughta start\nheading home soon.",
    "{TAG:0e0028000000040000cd0000}Khổ nỗi thế này này{TAG:0e006e0000000000}{TAG:0e000a0001000000} {TAG:0e0028003700040000cd0000}Chị cao hứng xách ba lô lên đi luôn mà chẳng hề đặt phòng trước gì cả.{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Chị cũng muốn ở lại chơi thêm chút nữa lắm, nhưng chắc sắp phải rục rịch quay về nhà rồi."
  ),
  # 34: AN_HotelGuest_NoRoom [1021_01]
  (
    "{TAG:0e0028000000040000cd0000}So, get this{TAG:0e006e0000000000}{TAG:0e000a0001000000} {TAG:0e0028003700040000cd0000}I just kinda impulsively\nstood up and came here, and I didn't\nbook a place to stay.{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}I'd really hoped to hang out a little\nlonger, but I probably oughta start\nheading home soon.",
    "{TAG:0e0028000000040000cd0000}Khổ nỗi thế này này{TAG:0e006e0000000000}{TAG:0e000a0001000000} {TAG:0e0028003700040000cd0000}Chị cao hứng xách ba lô lên đi luôn mà chẳng hề đặt phòng trước gì cả.{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Chị cũng muốn ở lại chơi thêm chút nữa lắm, nhưng chắc sắp phải rục rịch quay về nhà rồi."
  ),
  # 35: FU_Facility_KKFes [200_03]
  (
    "{TAG:0e0028001a00040000cd0000}Oh, don't mind me.{TAG:0e000a0002000000}{TAG:0e0028000600040000cd0000} You should head\nover to the festival if you can.",
    "{TAG:0e0028001a00040000cd0000}Ồ, bạn đừng bận tâm về mình nhé.{TAG:0e000a0002000000}{TAG:0e0028000600040000cd0000} Nếu được thì bạn hãy ghé qua tham gia lễ hội đi nào."
  ),
  # 36: FU_React_Watching_Art [015]
  (
    "{TAG:0e0028002000040000cd0000}The form of this {TAG:0e00320000000400000203cd}ancient statue!{TAG:0e000a00000002002800}\n{TAG:0e0028002500040000cd0000}Those head-to-toe designs!{TAG:0e000a00000002002800}\n{TAG:0e0028003100040000cd0000}And that unwavering stare!\n{TAG:0e0028003200040000cd0000}Why,{TAG:0e000a0001000000} it's just the cutest masterpiece\nI ever did see. {TAG:0e000a0003000000}{TAG:0e0028000400040000cd0000}I just want to pinch\nthose little cheeks!",
    "{TAG:0e0028002000040000cd0000}Đường nét của bức {TAG:0e00320000000400000203cd}tượng cổ này thật tuyệt!{TAG:0e000a00000002002800}\n{TAG:0e0028002500040000cd0000}Những hoa văn tinh xảo phủ từ đầu đến chân!{TAG:0e000a00000002002800}\n{TAG:0e0028003100040000cd0000}Lại thêm ánh nhìn kiên định, không hề nao núng kia nữa!\n{TAG:0e0028003200040000cd0000}Chao ôi,{TAG:0e000a0001000000} đây đích thị là kiệt tác dễ thương nhất mà mình từng thấy luôn đó. {TAG:0e000a0003000000}{TAG:0e0028000400040000cd0000}Chỉ muốn véo nhẹ đôi má bụ bẫm đó ghê!"
  ),
  # 37: OT_GEvent_BirthdayN_H [008]
  (
    "{TAG:0e0028001200040000cd0000}Oh, don't worry your pretty little\nhead about it.{TAG:0e00000004000000}{TAG:0e0028003400040000cd0000}Just having you here is all the gift\nI need. {TAG:0e000a0002000000}{TAG:0e0028000b00040000cd0000}Despite how desperately I\ncould use a new {TAG:0e0087000500020000cd}{TAG:0e006e0000000000}",
    "{TAG:0e0028001200040000cd0000}Ôi dào, cậu đừng bận tâm làm chi cho mệt cái đầu xinh đẹp đó.{TAG:0e00000004000000}{TAG:0e0028003400040000cd0000}Chỉ cần có cậu hiện diện ở đây là món quà quý nhất với tôi rồi. {TAG:0e000a0002000000}{TAG:0e0028000b00040000cd0000}Mặc dù thâm tâm tôi thì đang cực kỳ khao khát một chiếc {TAG:0e0087000500020000cd} mới tinh đó nha{TAG:0e006e0000000000}"
  ),
  # 38: SP_sza_01_MainCall [027]
  (
    "{TAG:0e0028002900040000cd0000}Also, that about does it for today's\nbroadcast!{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}As a friendly reminder,{TAG:0e000a0001000000} there's no\nrunning on the pier, make sure you\nstay hydrated,{TAG:0e000a0001000000} and...{TAG:0e00000004000000}{TAG:0e0028000100040000cd0000}keep out of the dark areas behind the\n{TAG:0e000000030002000100}Resident Services{TAG:0e00000003000200ffff} tent!",
    "{TAG:0e0028002900040000cd0000}Và bản tin buổi sáng hôm nay xin được khép lại tại đây!{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Xin gửi một lời nhắc nhở thân thiện đến mọi người:{TAG:0e000a0001000000} tuyệt đối không chạy nhảy trên cầu tàu, hãy nhớ uống đủ nước,{TAG:0e000a0001000000} và...{TAG:0e00000004000000}{TAG:0e0028000100040000cd0000}tránh xa những góc khuất tối tăm phía sau lều của {TAG:0e000000030002000100}Trung tâm Cư dân{TAG:0e00000003000200ffff} nhé!"
  ),
  # 39: SP_owl_11_Fish_Freshwater [018_01]
  (
    "{TAG:0e0028000a00040000cd0000}It's a little unsettling how they slither\naround in the dark, don't you think?{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Fascinating, of course,{TAG:0e000a0002000000} but unsettling.",
    "{TAG:0e0028000a00040000cd0000}Cái cách chúng luồn lách trườn bò trong bóng tối quả thực khiến người ta có chút rợn người, bạn có nghĩ vậy không?{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Dĩ nhiên là hết sức thú vị rồi,{TAG:0e000a0002000000} nhưng vẫn làm người ta gai người lắm."
  ),
  # 40: SP_CafeSitting_owp [021_03]
  (
    "{TAG:0e0028000600040000cd0000}Isn't it such a comfort on a dark\nnight to spot a building with\nlights on?{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Building lights are like the stars\nof the land,{TAG:0e000a0002000000} twinkling out their\ncomforting beacon of hope.",
    "{TAG:0e0028000600040000cd0000}Giữa một đêm tối mịt mùng, nhìn thấy một ngôi nhà sáng đèn mang lại cảm giác ấm áp lạ kỳ đúng không bạn?{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Ánh đèn từ những ô cửa sổ chẳng khác nào những vì sao trên mặt đất,{TAG:0e000a0002000000} lấp lánh như ngọn hải đăng bình yên thắp lên niềm hy vọng."
  ),
  # 41: SP_CafeSitting_ows [021_03]
  (
    "{TAG:0e0028000600040000cd0000}Isn't it such a comfort on a dark\nnight to spot a building with\nlights on?{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Building lights are like the stars\nof the land,{TAG:0e000a0002000000} twinkling out their\ncomforting beacon of hope.",
    "{TAG:0e0028000600040000cd0000}Giữa một đêm tối mịt mùng, nhìn thấy một ngôi nhà sáng đèn mang lại cảm giác ấm áp lạ kỳ đúng không bạn?{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Ánh đèn từ những ô cửa sổ chẳng khác nào những vì sao trên mặt đất,{TAG:0e000a0002000000} lấp lánh như ngọn hải đăng bình yên thắp lên niềm hy vọng."
  ),
  # 42: STR_ItemName_00_Ftr [Ftr_14215]
  (
    "{TAG:0e00320000000400000403cd}glow-in-the-dark stickers",
    "{TAG:0e00320000000400000403cd}nhãn dán dạ quang"
  ),
  # 43: MAIL_BO_SendNormal [101]
  (
    "I had a dream that me and you\nclimbed a mountain! In the dark!\nAt the top was a couch. We sat and\nate snacks and watched the sun\ncome up. It was real chill and fun.",
    "Tớ mơ thấy tớ và cậu cùng nhau\nleo núi đó! Giữa đêm tối mịt luôn!\nTrên đỉnh núi lại có một chiếc ghế sô-pha.\nThế là hai đứa ngồi ăn bánh kẹo\nvà ngắm mặt trời mọc. Cực kỳ chill và vui hết sẩy luôn!"
  ),
  # 44: MAIL_OT_SendPresent [102]
  (
    "You know, it's not good for your\neyes to work in the dark. That goes\nfor reading, studying, playing\ngames...all of it! Which is why I got\nyou this! I hope it helps when you\nfind yourself up into the wee hours.",
    "Cậu biết đấy, làm việc trong bóng tối chẳng tốt cho mắt chút nào đâu. Từ đọc sách, học bài cho tới chơi game... tất tần tật luôn! Đó là lý do tôi gửi tặng cậu món quà này đây! Hy vọng nó sẽ có ích những lúc cậu phải thức khuya nhé."
  ),
  # 45: BO_FreeA_AlwaysA [012]
  (
    "{TAG:0e0028000f00040000cd0000}What if a ghost started to tickle me\nin the dark?!{TAG:0e00000004000000}{TAG:0e0028001000040000cd0000}I don't LIKE being tickled by ghosts!",
    "{TAG:0e0028000f00040000cd0000}Nhỡ giữa đêm hôm tối tăm có con ma nào lao tới cù lét tớ thì sao?!{TAG:0e00000004000000}{TAG:0e0028001000040000cd0000}Tớ KHÔNG THÍCH bị ma cù lét tí nào đâu!"
  ),
  # 46: BO_FreeA_AlwaysA [013]
  (
    "{TAG:0e0028001200040000cd0000}What if a vampire shark was sneakin'\naround my house in the dark?{TAG:0e00000004000000}{TAG:0e0028001000040000cd0000}Ya can't see vampire sharks in the\ndark!{TAG:0e000a0002000000} Ya can't hear 'em in the dark!{TAG:0e00000004000000}In the dark, ya can't even prove\nthey're real!{TAG:0e000a00000002002800} {TAG:0e0028001300040000cd0000}And if they're not real{TAG:0e006e0000000000}\n{TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000}{TAG:0e000a0002000000}Then{TAG:0e006e0000000000}{TAG:0e0028002600040000cd0000}{TAG:0e000a0002000000}what am I scared of?{TAG:0e00000004000000}{TAG:0e000a000a000000}{TAG:0e0028000f00040000cd0000}{TAG:0e000a0002000000}{TAG:0e000a000c000000}NOTHING MAKES SENSE IN\nTHE DARK!",
    "{TAG:0e0028001200040000cd0000}Nhỡ có con cá mập ma cà rồng nào đang lén lút rình rập quanh nhà tớ trong bóng tối thì sao?{TAG:0e00000004000000}{TAG:0e0028001000040000cd0000}Trời tối om thì làm sao mà thấy cá mập ma cà rồng được!{TAG:0e000a0002000000} Giữa đêm đen cũng làm sao mà nghe thấy tiếng chúng được!{TAG:0e00000004000000}Trong bóng tối mịt mùng, mình còn chẳng thể chứng minh nổi là chúng có thật hay không nữa là!{TAG:0e000a00000002002800} {TAG:0e0028001300040000cd0000}Mà nếu chúng đã không có thật{TAG:0e006e0000000000}\n{TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000}{TAG:0e000a0002000000}Thế thì{TAG:0e006e0000000000}{TAG:0e0028002600040000cd0000}{TAG:0e000a0002000000}rốt cuộc tớ đang sợ cái quái gì vậy cà?{TAG:0e00000004000000}{TAG:0e000a000a000000}{TAG:0e0028000f00040000cd0000}{TAG:0e000a0002000000}{TAG:0e000a000c000000}CỨ ĐÊM TỐI LÀ CHẲNG CÓ GÌ HỢP LÝ CẢ!"
  ),
  # 47: BO_FreeA_Week [106_03]
  (
    "{TAG:0e0028001e00040000cd0000}{TAG:0e000a0002000000}I'll play lost cave explorer!{TAG:0e000a00000002002800}{TAG:0e0028002900040000cd0000}{TAG:0e000a0002000000} That's\nwhen I get under my bed and crawl\naround in the dark.{TAG:0e00000004000000}I find lotsa treasures, like toys{TAG:0e006e0000000000}and\nsnacks. I usually set up camp in\nthere and play for a while.\nI come out of the cave when the\nsun comes up! {TAG:0e000a0004000000}{TAG:0e0028003500040000cd0000}Grandpa taught me\nthat game.",
    "{TAG:0e0028001e00040000cd0000}{TAG:0e000a0002000000}Tớ sẽ chơi trò thám hiểm hang động bị lạc!{TAG:0e000a00000002002800}{TAG:0e0028002900040000cd0000}{TAG:0e000a0002000000} Đó là\nkhi tớ chui tọt xuống gầm giường rồi bò\nlom khom trong bóng tối.{TAG:0e00000004000000}Tớ tìm thấy biết bao nhiêu là kho báu, như đồ chơi{TAG:0e006e0000000000} với\nbánh kẹo nè. Tớ hay dựng trại trong\nđó rồi ngồi chơi cả buổi luôn.\nĐến khi mặt trời lên tớ mới chịu chui ra khỏi hang! {TAG:0e000a0004000000}{TAG:0e0028003500040000cd0000}Ông nội dạy tớ\ntrò đó đấy."
  ),
  # 48: BO_FreeB_Weather [022_02]
  (
    "{TAG:0e0028001e00040000cd0000}I meant to warn ya{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e000a0002000000} Don't play tag\nin the dark!{TAG:0e000a00000002003200} The trees cheat!",
    "{TAG:0e0028001e00040000cd0000}Tớ tính dặn cậu trước điều này nè{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e000a0002000000} Đừng có chơi đuổi bắt\ngiữa đêm tối nha!{TAG:0e000a00000002003200} Mấy cái cây chơi ăn gian lắm đó!"
  ),
  # 49: FU_FreeB_Weather [020_02]
  (
    "{TAG:0e0028000600040000cd0000}I'm glad I could find you in the dark.",
    "{TAG:0e0028000600040000cd0000}Mình thật vui vì đã tìm thấy bạn giữa đêm tối thế này."
  ),
  # 50: ZK_FreeC_FurnitureN_Genre [017]
  (
    "{TAG:0e0028002000040000cd0000}Ah, {TAG:0e000a0002000000}I see you've taken a shine to\nmy {TAG:0e007d00000002000000}.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}I've always believed that the right\nlighting makes all the difference\nwhen it comes to home decor.\n{TAG:0e0028003900040000cd0000}Can you imagine what life was\nlike before electricity?{TAG:0e000a0002000000} No lamps.{TAG:0e000a0002000000}\nNo chandeliers.{TAG:0e000a0002000000}{TAG:0e0028001a00040000cd0000} No sconces!\n{TAG:0e0028002a00040000cd0000}It must've been so gloomy.{TAG:0e000a0002000000}\nEveryone sitting in the dark,{TAG:0e000a0002000000}{TAG:0e0028000e00040000cd0000} reading\nby the glow of their smartphones.",
    "{TAG:0e0028002000040000cd0000}À há, {TAG:0e000a0002000000}tôi thấy cậu có vẻ đã chấm món\n{TAG:0e007d00000002000000} này của tôi rồi đấy.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Tôi luôn tin rằng ánh sáng chuẩn chỉnh\nchính là linh hồn tạo nên sự khác biệt\nđẳng cấp trong trang trí nội thất.\n{TAG:0e0028003900040000cd0000}Cậu có tưởng tượng nổi cuộc sống thời chưa\ncó điện sẽ ra sao không?{TAG:0e000a0002000000} Không đèn bàn.{TAG:0e000a0002000000}\nKhông đèn chùm lộng lẫy.{TAG:0e000a0002000000}{TAG:0e0028001a00040000cd0000} Chẳng có cả đèn gắn tường!\n{TAG:0e0028002a00040000cd0000}Chắc hẳn là ảm đạm vô cùng.{TAG:0e000a0002000000}\nMọi người phải ngồi mò mẫm trong bóng tối,{TAG:0e000a0002000000}{TAG:0e0028000e00040000cd0000} rồi đọc sách\ndưới ánh sáng le lói từ màn hình điện thoại thông minh."
  )
]

def validate():
    with open("tools/milestone5_targets.json") as f:
        targets = json.load(f)
    
    assert len(tests) == 25, f"Expected 25 tests, got {len(tests)}"
    rems = {}
    for i, (orig, trans) in enumerate(tests):
        target_idx = 25 + i
        it = targets[target_idx]
        tags_orig = TAG_REGEX.findall(orig)
        tags_trans = TAG_REGEX.findall(trans)
        assert tags_orig == tags_trans, f"Tag mismatch at item {target_idx+1}: {tags_orig} vs {tags_trans}"
        key = f"{it['file']}:{it['label']}"
        rems[key] = {
            "file": it["file"],
            "label": it["label"],
            "src": it["src"],
            "new_text": trans,
            "category": it["category"]
        }
        print(f"Item {target_idx+1}: PASSED ({len(tags_trans)} tags)")
    print("\nALL 25 items in Part 2 PASSED tag validation!")
    return rems

if __name__ == "__main__":
    validate()
