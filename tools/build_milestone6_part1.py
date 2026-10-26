import json
import re

tag_re = re.compile(r"\{TAG:[^}]+\}")

tests = [
  # 1: OT_GEvent_BirthdayP_G [015]
  (
    "{TAG:0e0028001b00040000cd0000}Oooh, {TAG:0e000a0001000000}your birthday is February \n29th?! So you're a leap baby, then!{TAG:0e00000004000000}{TAG:0e0028001500040000cd0000}A birthday that comes but once\nevery four years somehow feels\nespecially special.\n{TAG:0e0028000000040000cd0000}When the next leap day finally\narrives,{TAG:0e000a0001000000} {TAG:0e0028002200040000cd0000}I want to be the first in\nline to wish you a happy birthday!",
    "{TAG:0e0028001b00040000cd0000}Ôi chao, {TAG:0e000a0001000000}sinh nhật của bạn rơi vào ngày 29\ntháng Hai ư?! Ra bạn là người sinh vào năm nhuận sao!{TAG:0e00000004000000}{TAG:0e0028001500040000cd0000}Một ngày sinh nhật mà cứ bốn năm mới có một lần quả thực mang lại cảm giác vô cùng đặc biệt.\n{TAG:0e0028000000040000cd0000}Đến ngày 29 tháng Hai tiếp theo,{TAG:0e000a0001000000} {TAG:0e0028002200040000cd0000}tôi nhất định sẽ là người đầu tiên xếp hàng để gửi lời chúc mừng sinh nhật đến bạn!"
  ),
  # 2: OT_GEvent_BirthdayP [007]
  (
    "{TAG:0e0028002500040000cd0000}Well, as you know, it's not a proper\nbirthday without cake. {TAG:0e000a0002000000}Even in cup\nform, naturally.\n{TAG:0e0028003900040000cd0000}That means cake for everyone,\nif you catch my drift{TAG:0e006e0000000000}",
    "{TAG:0e0028002500040000cd0000}À mà này, sinh nhật chuẩn chỉnh thì không thể nào thiếu bánh kem được. {TAG:0e000a0002000000}Dù là bánh dạng cupcake nhỏ xinh, dĩ nhiên rồi.\n{TAG:0e0028003900040000cd0000}Nghĩa là phải có phần bánh cho tất cả mọi người, nếu bạn hiểu ý tôi đấy{TAG:0e006e0000000000}"
  ),
  # 3: ZK_Conv_FU [201]
  (
    "{TAG:0e0028003900040000cd0000}So you see, it's easy to maintain a\nmysterious aura if you do completely\nunpredictable things occasionally.\n{TAG:0e0028000500040000cd0000}You catch my drift, {TAG:0e006e0005000000}?",
    "{TAG:0e0028003900040000cd0000}Em thấy đấy, duy trì một phong thái bí ẩn kỳ thực rất dễ nếu thỉnh thoảng ta làm những điều không ai lường trước được.\n{TAG:0e0028000500040000cd0000}Em hiểu ý anh chứ, {TAG:0e006e0005000000}?"
  ),
  # 4: KO_React_Watching_Art [009]
  (
    "{TAG:0e0028000b00040000cd0000}Aw, geez{TAG:0e006e0000000000} This one's a masterpiece,\nbut I'm not gonna hang it over the\nmantle, if you catch my drift{TAG:0e006e0000000000}",
    "{TAG:0e0028000b00040000cd0000}Ôi dào{TAG:0e006e0000000000} Bức này đúng là một kiệt tác thật đấy, nhưng lão chẳng đời nào treo nó trang trọng ngay trên lò sưởi đâu, nếu nhóc hiểu ý lão{TAG:0e006e0000000000}"
  ),
  # 5: STR_ItemName_02_Dishes [Dishes_14129]
  (
    "{TAG:0e00320000000400000403cd}pancakes",
    "{TAG:0e00320000000400000403cd}bánh kếp"
  ),
  # 6: STR_ItemName_02_Dishes [Dishes_14130]
  (
    "{TAG:0e00320000000400000403cd}coconut pancakes",
    "{TAG:0e00320000000400000403cd}bánh kếp dừa"
  ),
  # 7: STR_ItemName_02_Dishes [Dishes_14132]
  (
    "{TAG:0e00320000000400000403cd}fruit-topped pancakes",
    "{TAG:0e00320000000400000403cd}bánh kếp phủ hoa quả"
  ),
  # 8: STR_Remake_FabricColor [Ftr_13744_3]
  (
    "Pancakes",
    "Bánh kếp"
  ),
  # 9: FU_Spot_Museum_Art [200_03]
  (
    "{TAG:0e0028000400040000cd0000}Can you believe that\n{TAG:0e006e0008000000} has a museum{TAG:0e000a0001000000}\nwith a bonafide art gallery?\n{TAG:0e0028001600040000cd0000}And that it's open 24 hours!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}If {TAG:0e000000030002000300}Blathers{TAG:0e00000003000200ffff} served pancakes and egg\ncreams,{TAG:0e000a0002000000} this place would quickly\nbecome my home away from home!{TAG:0e0028001400040000cd0000}",
    "{TAG:0e0028000400040000cd0000}Cậu có tin nổi không,\nhòn đảo {TAG:0e006e0008000000} có hẳn một bảo tàng{TAG:0e000a0001000000}\nvới khu trưng bày nghệ thuật thực thụ luôn đó!\n{TAG:0e0028001600040000cd0000}Lại còn mở cửa suốt 24 giờ nữa chứ!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Giá như bác {TAG:0e000000030002000300}Blathers{TAG:0e00000003000200ffff} mà phục vụ thêm bánh kếp và đồ uống kem trứng sữa nữa,{TAG:0e000a0002000000} thì nơi này chắc chắn sẽ thành ngôi nhà thứ hai của mình mất thôi!{TAG:0e0028001400040000cd0000}"
  ),
  # 10: ZK_Conv_FU [103]
  (
    "{TAG:0e0028002700040000cd0000}No, no, no{TAG:0e006e0000000000} It doesn't work like\nthat. {TAG:0e000a0002000000}{TAG:0e0028000800040000cd0000}Pancakes are always breakfast,\nno matter when you eat them.\n{TAG:0e0028001b00040000cd0000}{TAG:0e0028001600040000cd0000}Especially when you eat them for\ndinner.{TAG:0e000a00000002002800} {TAG:0e0028001300040000cd0000}Wait, now I'm confused{TAG:0e006e0000000000}",
    "{TAG:0e0028002700040000cd0000}Không, không, không đâu em ơi{TAG:0e006e0000000000} Nguyên lý ẩm thực đâu có vận hành như thế. {TAG:0e000a0002000000}{TAG:0e0028000800040000cd0000}Bánh kếp sinh ra vĩnh viễn là món ăn sáng, bất kể em thưởng thức nó vào thời điểm nào trong ngày.\n{TAG:0e0028001b00040000cd0000}{TAG:0e0028001600040000cd0000}Nhất là những khi em dùng nó cho bữa tối nữa.{TAG:0e000a00000002002800} {TAG:0e0028001300040000cd0000}Ủa khoan, chính anh cũng bắt đầu lú lẫn luôn rồi nè{TAG:0e006e0000000000}"
  ),
  # 11: GE_FreeC_FurnitureN_Genre [011]
  (
    "{TAG:0e0028000700040000cd0000}Isn't my{TAG:0e001400020002000acd} {TAG:0e007d00000002000000}\ntrès fabuloso? {TAG:0e000a00000002001e00}Yeah{TAG:0e006e0000000000}I'm kind of\nREALLY into cooking things lately.{TAG:0e00000004000000}{TAG:0e0014000300020006cd}Food. Mostly.{TAG:0e00000004000000}{TAG:0e0028001500040000cd0000}I slapped out a stack of pancakes the\nother day? Whipped cream, fruit,\nsyrup, peanut butter{TAG:0e006e0000000000}the works!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}And{TAG:0e006e0000000000}BONUS! Almost half of them\nweren't burned too badly!",
    "{TAG:0e0028000700040000cd0000}Món{TAG:0e001400020002000acd} {TAG:0e007d00000002000000} của tớ trông đỉnh chóp ghê chưa? {TAG:0e000a00000002001e00}Chuẩn luôn{TAG:0e006e0000000000}dạo này tớ CỰC KỲ đam mê chuyện bếp núc đấy nhé.{TAG:0e00000004000000}{TAG:0e0014000300020006cd}Nấu đồ ăn là chính thôi.{TAG:0e00000004000000}{TAG:0e0028001500040000cd0000}Hôm nọ tớ làm hẳn một chồng bánh kếp cao ngất luôn á! Nào là kem tươi, hoa quả, si-rô, bơ đậu phộng{TAG:0e006e0000000000}đầy đủ không thiếu món gì!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Chưa kể{TAG:0e006e0000000000}ĐIỂM CỘNG to đùng là: gần một nửa số bánh không bị cháy khét lẹt!"
  ),
  # 12: KO_Quest_Sick_Cured [002]
  (
    "{TAG:0e0028003400040000cd0000}Thanks for comin' to visit when\nI was outta commission, kiddo.{TAG:0e000a0003000000}\nIt meant a lot. 'Course{TAG:0e000a0001000000}{TAG:0e006e0000000000}\n{TAG:0e0028003600040000cd0000}That {TAG:0e000000030002000100}medicine{TAG:0e00000003000200ffff} {TAG:0e0073000000020000cd}\nbrought me helped a bit{TAG:0e000a0001000000}{TAG:0e006e0000000000}",
    "{TAG:0e0028003400040000cd0000}Cảm ơn nhóc đã ghé thăm lúc lão bị ốm nằm liệt giường nhé, nhóc con.{TAG:0e000a0003000000}\nLão quý lắm đấy. Dĩ nhiên rồi{TAG:0e000a0001000000}{TAG:0e006e0000000000}\n{TAG:0e0028003600040000cd0000}Gói {TAG:0e000000030002000100}thuốc{TAG:0e00000003000200ffff} mà {TAG:0e0073000000020000cd}\nmang qua cũng giúp lão đỡ hơn nhiều đấy{TAG:0e000a0001000000}{TAG:0e006e0000000000}"
  ),
  # 13: KO_WherearenEvent_Once [001]
  (
    "{TAG:0e0028000000040000cd0000}I really appreciate how much effort\nyou put into my vacation home,\n{TAG:0e006e0003000000}.{TAG:0e000a0002000000} {TAG:0e0028002500040000cd0000}It means a lot.",
    "{TAG:0e0028000000040000cd0000}Lão thực sự cảm kích bao công sức nhóc đã bỏ ra để dựng ngôi nhà nghỉ dưỡng cho lão,\n{TAG:0e006e0003000000}.{TAG:0e000a0002000000} {TAG:0e0028002500040000cd0000}Lão quý lắm đấy."
  ),
  # 14: SP_gulB [110]
  (
    "{TAG:0e0028003200040000cd0000}I got hit by a dire need for some\nemergency shut-eye{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}I'm counting on ye! {TAG:0e000a00000002002800}{TAG:0e0028002200040000cd0000}Keep searchin'\nfor me lost {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}communicator{TAG:0e00000003000200ffff}!",
    "{TAG:0e0028003200040000cd0000}Cơn buồn ngủ khẩn cấp bỗng dưng ập đến khiến hai mí mắt ta díp lại rồi{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Ta trông cậy cả vào ngươi đấy! {TAG:0e000a00000002002800}{TAG:0e0028002200040000cd0000}Hãy tiếp tục tìm kiếm chiếc {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}máy liên lạc{TAG:0e00000003000200ffff} bị thất lạc của ta nhé!"
  ),
  # 15: SP_gulB [022]
  (
    "{TAG:0e0028000d00040000cd0000}Me gut says me {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}communicator\n{TAG:0e00000003000200ffff}is {TAG:0e000000030002000100}in a nearby ocean{TAG:0e00000003000200ffff}!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Me crew is surely searchin' for me,\nso I should keep lookout. {TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000}Gots to\nbe on land for that, ye savvy?{TAG:0e00000004000000}{TAG:0e0028002800040000cd0000}That means it's up to ye to swim\nabout and find me{TAG:0e000000030002000100} {TAG:0e00320000000400000103cd}communicator{TAG:0e00000003000200ffff}.\nI'm countin' on ye, matey!{TAG:0e00000004000000}{TAG:0e0028002000040000cd0000}Oh, and make sure there's room in\nyour pockets before ye hunt, {TAG:0e000a00000002002800}{TAG:0e0028001400040000cd0000}else\nyou'll be blunderin' yer plunderin'!",
    "{TAG:0e0028000d00040000cd0000}Trực giác mách bảo ta rằng chiếc {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}máy liên lạc\n{TAG:0e00000003000200ffff}đang nằm {TAG:0e000000030002000100}dưới vùng biển gần đây{TAG:0e00000003000200ffff}!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Thủy thủ đoàn chắc chắn đang lùng sục tìm ta,\nnên ta phải ở đây canh chừng tín hiệu. {TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000}Muốn thế thì ta\nphải ở trên bờ, ngươi hiểu chứ?{TAG:0e00000004000000}{TAG:0e0028002800040000cd0000}Nghĩa là việc bơi ra ngoài kia mò chiếc{TAG:0e000000030002000100} {TAG:0e00320000000400000103cd}máy liên lạc{TAG:0e00000003000200ffff}\nphải nhờ cả vào ngươi rồi. Ta trông cậy vào ngươi đấy, anh bạn!{TAG:0e00000004000000}{TAG:0e0028002000040000cd0000}À, và nhớ dọn sẵn chỗ trống trong túi đồ\ntrước khi đi lặn nhé, {TAG:0e000a00000002002800}{TAG:0e0028001400040000cd0000}kẻo công sức vớt đồ lại hoá xôi hỏng bỏng không đấy!"
  ),
  # 16: SP_gulB [023]
  (
    "{TAG:0e0028000d00040000cd0000}If yer wonderin' where me ol'\n{TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}communicator{TAG:0e00000003000200ffff} may be, {TAG:0e000a00000002002800}{TAG:0e0028002900040000cd0000}it's surely\n{TAG:0e000000030002000100}sunken offshore of this very island{TAG:0e00000003000200ffff}!{TAG:0e000a00000002002800}{TAG:0e000000020002004b00}{TAG:0e00000004000000}{TAG:0e0028002a00040000cd0000}Sunk like me piratin' career if I don't\nget it back, arrr!{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}{TAG:0e000000020002006400}I'm countin' on ye, matey.{TAG:0e000a00000002002800} {TAG:0e0028003b00040000cd0000}You're me\nonly hope!{TAG:0e00000004000000}{TAG:0e0028002000040000cd0000}Oh, {TAG:0e000a0002000000}and free up yer pockets first!\n{TAG:0e000a00000002002800}{TAG:0e0028001400040000cd0000}No sense huntin' me {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}communicator\n{TAG:0e00000003000200ffff}if ye can't bring 'er aboard. {TAG:0e000a0002000000}HAR!",
    "{TAG:0e0028000d00040000cd0000}Nếu ngươi đang thắc mắc chiếc {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}máy liên lạc{TAG:0e00000003000200ffff} cũ của ta nằm đâu, {TAG:0e000a00000002002800}{TAG:0e0028002900040000cd0000}thì chắc chắn nó đã\n{TAG:0e000000030002000100}chìm nghỉm ngoài khơi hòn đảo này{TAG:0e00000003000200ffff} rồi!{TAG:0e000a00000002002800}{TAG:0e000000020002004b00}{TAG:0e00000004000000}{TAG:0e0028002a00040000cd0000}Chìm sâu như sự nghiệp cướp biển của ta nếu ta không tìm lại được nó vậy, arrr!{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}{TAG:0e000000020002006400}Ta trông cậy cả vào ngươi đấy, anh bạn.{TAG:0e000a00000002002800} {TAG:0e0028003b00040000cd0000}Ngươi là niềm hy vọng\nduy nhất của ta!{TAG:0e00000004000000}{TAG:0e0028002000040000cd0000}À, {TAG:0e000a0002000000}nhớ dọn trống túi đồ trước nhé!\n{TAG:0e000a00000002002800}{TAG:0e0028001400040000cd0000}Đi mò chiếc {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}máy liên lạc\n{TAG:0e00000003000200ffff}sẽ chẳng có nghĩa lý gì nếu ngươi chẳng còn chỗ nào nhét vào cả. {TAG:0e000a0002000000}HÁ HÁ!"
  ),
  # 17: SP_mka_Spot_WherearenGarden [119_01]
  (
    "{TAG:0e0028002600040000cd0000}I've always heard this expression\nabout not having enough room to\nswing a cat, but I gotta say{TAG:0e006e0000000000}\n{TAG:0e0028003100040000cd0000}I have no idea what it means. Like,\nat all.{TAG:0e000a0002000000}{TAG:0e0028002900040000cd0000} I have plenty of room for a\nswing set or to swing dance{TAG:0e006e0000000000}",
    "{TAG:0e0028002600040000cd0000}Tôi xưa nay toàn nghe câu thành ngữ\nchật đến mức không đủ chỗ vung một con mèo,\nnhưng tôi phải thú thật là{TAG:0e006e0000000000}\n{TAG:0e0028003100040000cd0000}tôi chẳng hiểu câu đó nghĩa là cái quái gì cả.\nTuyệt đối không luôn.{TAG:0e000a0002000000}{TAG:0e0028002900040000cd0000} Chỗ này của tôi thừa sức đặt một chiếc xích đu hay khiêu vũ điệu swing ấy chứ{TAG:0e006e0000000000}"
  ),
  # 18: SYS_PhoneApp2 [050_04]
  (
    "{TAG:0e00640005000000}The island shop? {TAG:0e000a0002000000}Piece of mud pie.{TAG:0f0064000500}",
    "{TAG:0e00640005000000}Cửa hàng trên đảo á? {TAG:0e000a0002000000}Dễ như trở bàn tay ấy mà.{TAG:0f0064000500}"
  ),
  # 19: SP_mnc_03_WherearenOrder [603]
  (
    "{TAG:0e0028002000040000cd0000}Or if you want to talk to someone\nwho already has a vacation home,{TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000}\ntake a seat,{TAG:0e000a00000002002800}{TAG:0e0028000600040000cd0000} and I'll call 'em up.\n{TAG:0e0028002200040000cd0000}OK, we're counting on you!",
    "{TAG:0e0028002000040000cd0000}Hoặc nếu bạn muốn trao đổi với khách hàng\nđã sở hữu nhà nghỉ dưỡng rồi,{TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000}\ncứ ngồi xuống ghế nhé,{TAG:0e000a00000002002800}{TAG:0e0028000600040000cd0000} để tôi gọi điện liên hệ cho họ.\n{TAG:0e0028002200040000cd0000}Được rồi, tụi tôi trông cậy cả vào bạn đấy!"
  ),
  # 20: SP_gul [023]
  (
    "{TAG:0e0028000000040000cd0000}If you can find {TAG:0e000000030002000100}{TAG:0e005a00000002000000} {TAG:0e0032000800240000000a0070006100720074007300080070006100720074000a0070006100720074007300}{TAG:0e00000003000200ffff}, I should\nbe able to fix my communicator.{TAG:0e000a00000002002800}\n{TAG:0e0028000700040000cd0000}I'm counting on you, skipper!",
    "{TAG:0e0028000000040000cd0000}Nếu bạn có thể tìm thấy {TAG:0e000000030002000100}{TAG:0e005a00000002000000} {TAG:0e0032000800240000000a0070006100720074007300080070006100720074000a0070006100720074007300}{TAG:0e00000003000200ffff}, tôi chắc chắn\nsẽ sửa lại được máy liên lạc của mình.{TAG:0e000a00000002002800}\n{TAG:0e0028000700040000cd0000}Tôi trông cậy cả vào bạn đấy, thuyền trưởng!"
  ),
  # 21: SP_plo_Spot_WherearenGarden [111_01]
  (
    "{TAG:0e0028002900040000cd0000}I deliver mail for a living, which is a\npretty tough gig.{TAG:0e000a0002000000}{TAG:0e0028002700040000cd0000} Working in all sorts\nof weather, hardly a day off{TAG:0e006e0000000000}\n{TAG:0e000000020002004b00}Everyone has an opinion about when they think\ntheir mail should arriv{TAG:0e000000020002006400}{TAG:0e000000020002004b00}e{TAG:0e006e0000000000}{TAG:0e000000020002006400}{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}But I'm OK with all that.{TAG:0e000a0002000000} Because\neveryone counts on me,{TAG:0e0028001800040000cd0000} and I'm the\nonly one who can deliver.{TAG:0e000a0002000000} {TAG:0e000000020002004b00}Nailed it.{TAG:0e000000020002006400}",
    "{TAG:0e0028002900040000cd0000}Tôi mưu sinh bằng nghề đưa thư, một công việc\nkhá là vất vả trắc trở.{TAG:0e000a0002000000}{TAG:0e0028002700040000cd0000} Bất kể nắng mưa gió bão\ntôi đều phải bay, hiếm khi có ngày nghỉ ngơi{TAG:0e006e0000000000}\n{TAG:0e000000020002004b00}Ai cũng đều có ý kiến riêng về giờ giấc thư của họ phải đượ{TAG:0e000000020002006400}{TAG:0e000000020002004b00}c phát tới nơi{TAG:0e006e0000000000}{TAG:0e000000020002006400}{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Nhưng tôi thấy hoàn toàn ổn với mọi điều đó.{TAG:0e000a0002000000} Bởi vì\nmọi người đều tin tưởng trông cậy vào tôi,{TAG:0e0028001800040000cd0000} và tôi là\nngười duy nhất có thể hoàn thành xuất sắc nhiệm vụ.{TAG:0e000a0002000000} {TAG:0e000000020002004b00}Chuẩn chỉ luôn.{TAG:0e000000020002006400}"
  ),
  # 22: SP_kpm [7302]
  (
    "{TAG:0e0028002900040000cd0000}So,{TAG:0e000a0002000000} fer that, {TAG:0e000a0001000000}I've put together{TAG:0e0028000000040000cd0000} a list\no' {TAG:0e000000030002000100}room themes{TAG:0e00000003000200ffff}.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}It'd mean a lot if ye could decorate\nta match a theme!",
    "{TAG:0e0028002900040000cd0000}Thế nên,{TAG:0e000a0002000000} vì điều đó, {TAG:0e000a0001000000}bà đã tổng hợp{TAG:0e0028000000040000cd0000} một danh sách\ncác {TAG:0e000000030002000100}chủ đề phòng{TAG:0e00000003000200ffff}.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Bà sẽ mừng lắm nếu các cháu có thể bài trí căn phòng\ncho thật ăn khớp với một chủ đề đấy!"
  ),
  # 23: SP_fox [003]
  (
    "{TAG:0e0028001b00040000cd0000}{TAG:0e000a00000002002800}Look at that!{TAG:0e000a0002000000} {TAG:0e00320003000000}{TAG:0e006e0001000000}!\nYou found me!{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}It means a lot to me that you came.{TAG:0e000a0002000000}\nDid I mention the Cousin's Discount\nyet? {TAG:0e0028000300040000cd0000}'Cause you're gettin' it!",
    "{TAG:0e0028001b00040000cd0000}{TAG:0e000a00000002002800}Trông kìa!{TAG:0e000a0002000000} {TAG:0e00320003000000}{TAG:0e006e0001000000}!\nNgười anh em tìm thấy tôi rồi nhé!{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Người anh em cất công ghé thăm khiến tôi cảm kích khôn xiết.{TAG:0e000a0002000000}\nTôi đã nói qua về Mức Giá Ưu Đãi Cho Anh Em Họ\nchưa nhỉ? {TAG:0e0028000300040000cd0000}Vì người anh em chắc chắn sẽ nhận được mức giá đó đấy!"
  ),
  # 24: SP_dgb [111_02]
  (
    "{TAG:0e0028000b00040000cd0000}I've never been good with words{TAG:0e006e0000000000}{TAG:0e000a0003000000}\n{TAG:0e0028002700040000cd0000}Whenever I get company, I struggle\nto keep the conversation going{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}W-what I'm trying to say is, um{TAG:0e006e0000000000}\nthe fact that you always take time\nto listen to me is{TAG:0e006e0000000000} {TAG:0e000a0003000000}{TAG:0e0028003400040000cd0000}{TAG:0e000000020002004b00}Well, it means a lot.{TAG:0e000000020002006400}",
    "{TAG:0e0028000b00040000cd0000}Tôi xưa nay vốn chẳng hề khéo ăn nói{TAG:0e006e0000000000}{TAG:0e000a0003000000}\n{TAG:0e0028002700040000cd0000}Mỗi lần có khách đến chơi, tôi toàn lúng túng\nchẳng biết tiếp chuyện ra sao cho hay{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Đ-điều tôi muốn nói là, ừm{TAG:0e006e0000000000}\nviệc bạn luôn kiên nhẫn dành thời gian\nlắng nghe tôi tâm sự là{TAG:0e006e0000000000} {TAG:0e000a0003000000}{TAG:0e0028003400040000cd0000}{TAG:0e000000020002004b00}Thật lòng, tôi cảm kích vô cùng.{TAG:0e000000020002006400}"
  ),
  # 25: SP_hgs [046]
  (
    "{TAG:0e0014000200020006cd}{TAG:0e0028000600040000cd0000}It means a lot to me and {TAG:0e000000030002000300}Mabel {TAG:0e00000003000200ffff}that\nyou always make the time to stop\nby, {TAG:0e006e0001000000}.",
    "{TAG:0e0014000200020006cd}{TAG:0e0028000600040000cd0000}Em và {TAG:0e000000030002000300}Mabel {TAG:0e00000003000200ffff}cảm kích vô cùng\nkhi bạn luôn dành thời gian ghé qua tiệm,\n{TAG:0e006e0001000000}."
  )
]

def validate():
    with open("tools/milestone6_targets_verified.json", "r", encoding="utf-8") as f:
        targets = json.load(f)
    
    assert len(tests) == 25
    res = {}
    for i, (src, dst) in enumerate(tests):
        t = targets[i]
        src_tags = tag_re.findall(src)
        dst_tags = tag_re.findall(dst)
        raw_tags = tag_re.findall(t["src"])
        
        assert src.strip() == t["src"].strip(), f"Item {i+1} src mismatch!"
        assert src_tags == dst_tags, f"Item {i+1} tags mismatch between test src and dst!"
        assert raw_tags == dst_tags, f"Item {i+1} tags mismatch between raw src and dst!"
        print(f"Item {i+1}: PASSED ({len(src_tags)} tags)")
        
        key = f"{t['file']}:{t['label']}"
        res[key] = {
            "file": t["file"],
            "label": t["label"],
            "category": t.get("category", ""),
            "old_src": t["src"],
            "old_dst": t["dst"],
            "new_text": dst
        }
    print("\nALL 25 items in Part 1 PASSED tag validation!")
    return res

if __name__ == "__main__":
    validate()
