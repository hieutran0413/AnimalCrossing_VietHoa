import json
import re

TAG_REGEX = re.compile(r"\{TAG:[0-9a-fA-F]+\}")

tests = [
  # 76: HA_React_Beeface [002]
  (
    "{TAG:0e0028002b00040000cd0000}Yeesh{TAG:0e006e0000000000} I feel like I'm looking at\nsomething I really don't wanna see.{TAG:0e00000004000000}{TAG:0e0028001a00040000cd0000}Huh? Oh, it's you?!{TAG:0e000a00000002002800}{TAG:0e0028001200040000cd0000} I thought a\nzombie invasion had started.{TAG:0e000a0002000000} Be\ncareful shakin' those trees, alright?",
    "{TAG:0e0028002b00040000cd0000}Ối giời ơi{TAG:0e006e0000000000} Tớ có cảm giác mình vừa nhìn phải thứ gì đó không nên thấy tí nào.{TAG:0e00000004000000}{TAG:0e0028001a00040000cd0000}Ủa? Ơ, là cậu đấy à?!{TAG:0e000a00000002002800}{TAG:0e0028001200040000cd0000} Tớ lại cứ tưởng thảm họa zombie xâm lăng bắt đầu rồi chứ.{TAG:0e000a0002000000} Đi rung cây thì nhớ cẩn thận ong chích nha cậu!"
  ),
  # 77: KO_FreeB_Spot [122]
  (
    "{TAG:0e0028002700040000cd0000}There's some art that I just don't\nget. {TAG:0e000a0002000000}{TAG:0e0028001b00040000cd0000}There's other art that I don't\nget the first few times I look at it.\n{TAG:0e0028000d00040000cd0000}Kinda like that one piece{TAG:0e006e0000000000}\nI'm talkin' about the\n{TAG:0e0087000d0002000300}, kiddo!\n{TAG:0e0028002500040000cd0000}The more I look at it, the better\nit gets. {TAG:0e000a0004000000}{TAG:0e0028000000040000cd0000}Like me! {TAG:0e000a0002000000}{TAG:0e0028001400040000cd0000}Gahaha!",
    "{TAG:0e0028002700040000cd0000}Có mấy tác phẩm nghệ thuật bác chịu chết chẳng tài nào hiểu nổi. {TAG:0e000a0002000000}{TAG:0e0028001b00040000cd0000}Nhưng cũng có thứ mấy lần đầu ngắm nghía bác chưa ngấm được ngay đâu.\n{TAG:0e0028000d00040000cd0000}Kiểu như cái tác phẩm kia ấy{TAG:0e006e0000000000}\nÝ bác là bức\n{TAG:0e0087000d0002000300} đó, nhóc con!\n{TAG:0e0028002500040000cd0000}Càng ngắm kỹ thì lại càng thấy nó xuất sắc ra phết. {TAG:0e000a0004000000}{TAG:0e0028000000040000cd0000}Y chang như bác vậy đó! {TAG:0e000a0002000000}{TAG:0e0028001400040000cd0000}Kha kha kha!"
  ),
  # 78: KO_React_Watching_Fish [020]
  (
    "{TAG:0e0028003900040000cd0000}This here {TAG:0e00320000000400000103cd}sturgeon's got a loutish\nlook to it. Don't let your guard down!",
    "{TAG:0e0028003900040000cd0000}Con {TAG:0e00320000000400000103cd}cá tầm này trông mặt mũi bặm trợn thô kệch ghê gớm. Chớ có mà mất cảnh giác đấy nhé!"
  ),
  # 79: SP_dgb_Spot_WherearenGarden [119_01]
  (
    "A friend from work told me, {TAG:0e0028002800040000cd0000}\"Take\nbetter care of yourself!\" {TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000}{TAG:0e0028002900040000cd0000}So, um, here\nI am{TAG:0e006e0000000000}working out in my yard.{TAG:0e0028000000040000cd0000}{TAG:0e00000004000000}It's not too bad{TAG:0e006e0000000000}{TAG:0e0028000b00040000cd0000}but sometimes I\nlose track of time and end up late\nfor work.{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Then I have to rush{TAG:0e006e0000000000}and I get all\nsweaty{TAG:0e006e0000000000}and I start to implode{TAG:0e006e0000000000}{TAG:0e000a0003000000}\n{TAG:0e0028003900040000cd0000}How is THAT good for my health?",
    "Một người bạn đồng nghiệp bảo với tôi rằng, {TAG:0e0028002800040000cd0000}\"Hãy biết\nchăm lo cho sức khỏe của mình hơn nhé!\" {TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000}{TAG:0e0028002900040000cd0000}Thế nên, ừm, tôi mới\nở đây{TAG:0e006e0000000000} tập thể dục ngoài sân vườn thế này.{TAG:0e0028000000040000cd0000}{TAG:0e00000004000000}Cũng chẳng tệ lắm{TAG:0e006e0000000000}{TAG:0e0028000b00040000cd0000} cơ mà thỉnh thoảng tôi lại\nquên khuấy mất giờ giấc rồi thành ra đi làm muộn.{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Thế là tôi lại phải vắt chân lên cổ chạy vội{TAG:0e006e0000000000}, mồ hôi mồ kê nhễ nhại{TAG:0e006e0000000000}, người như muốn nổ tung ra luôn{TAG:0e006e0000000000}{TAG:0e000a0003000000}\n{TAG:0e0028003900040000cd0000}Như THẾ THÌ tốt cho sức khỏe chỗ nào cơ chứ?"
  ),
  # 80: SP_owl_Comment_Insect [Insect_00615]
  (
    "{TAG:0e0028000800040000cd0000}Beware the {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}horned atlas{TAG:0e00000003000200ffff}!{TAG:0e000a00000002002800} I tell you,{TAG:0e0028000b00040000cd0000}\nthis rhinoceros beetle is known for\nits violent temperament!\n{TAG:0e0028002900040000cd0000}The males use the three large horns\non their heads to fight amongst each\nother for dominance.\n{TAG:0e0028001300040000cd0000}But it is their young that truly give\nme the cold sweats.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}You see, {TAG:0e0028000c00040000cd0000}their larvae grow so large{TAG:0e000a0001000000} that\neven the most seasoned entomologist\nmay cringe in their presence!{TAG:0e00000004000000}{TAG:0e0028001900040000cd0000}Blech! {TAG:0e000a0001000000}Vile indeed!",
    "{TAG:0e0028000800040000cd0000}Hãy coi chừng loài {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}bọ hung Atlas{TAG:0e00000003000200ffff}!{TAG:0e000a00000002002800} Tôi nói thật đấy,{TAG:0e0028000b00040000cd0000}\nloài bọ cánh cứng này khét tiếng bởi tính khí vô cùng hung bạo!\n{TAG:0e0028002900040000cd0000}Những con đực dùng ba chiếc sừng nhọn hoắt trên đầu để húc nhau tranh giành lãnh địa.\n{TAG:0e0028001300040000cd0000}Thế nhưng chính ấu trùng non nớt của chúng mới là thứ khiến tôi toát cả mồ hôi hột.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Bạn thấy đấy, {TAG:0e0028000c00040000cd0000}ấu trùng của chúng to lớn kinh hoàng đến mức{TAG:0e000a0001000000} ngay cả những nhà côn trùng học dạn dày sương gió nhất cũng phải rùng mình ớn lạnh khi đối diện!{TAG:0e00000004000000}{TAG:0e0028001900040000cd0000}Eo ôi! {TAG:0e000a0001000000}Thật là kinh tởm làm sao!"
  ),
  # 81: SP_CafeSitting_bey [011_21]
  (
    "{TAG:0e0028002500040000cd0000}I love fishing on cold days.{TAG:0e000a00000002002800} {TAG:0e0028000700040000cd0000}Nothin'\nlike workin' up a sweat landing a\nwhopper and then chilling right out!",
    "{TAG:0e0028002500040000cd0000}Tôi cực kỳ khoái câu cá vào những ngày trời lạnh căm căm.{TAG:0e000a00000002002800} {TAG:0e0028000700040000cd0000}Chẳng có gì đã bằng cảm giác đổ mồ hôi sôi nước mắt kéo được một chú cá khổng lồ lên bờ rồi ung dung tận hưởng làn gió mát lạnh sau đó cả!"
  ),
  # 82: SP_otg_04_WherearenEvent [084]
  (
    "{TAG:0e0028002400040000cd0000}Go enjoy a change of pace for as\nlong as you like.{TAG:0e000a00000002002800} I suggest taking\na walk around the whole island.{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Maybe I'll go out for a stroll too.{TAG:0e000a00000002002800}\n{TAG:0e0028003700040000cd0000}I could use the steps{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028001e00040000cd0000}Oh! Speaking of exercise!{TAG:0e000a00000002002800}{TAG:0e0028002900040000cd0000} There are\n{TAG:0e000000030002000100}{TAG:0e00320000000400000403cd}vines {TAG:0e00000003000200ffff}on the cliffs nearby sturdy\nenough for anyone to climb on them.\n{TAG:0e0028003600040000cd0000}You can really work up a sweat doing\nthat!{TAG:0e000a00000002002800}{TAG:0e0028000200040000cd0000} Try climbing them with {TAG:0e000000030002000100}\ue0a0{TAG:0e00000003000200ffff}.\nI bet you'll really enjoy it.{TAG:0e00000004000000}{TAG:0e0028002200040000cd0000}Talk to you later, {TAG:0e006e0001000000}!",
    "{TAG:0e0028002400040000cd0000}Bạn cứ thoải mái đi dạo đổi gió bao lâu tùy thích nhé.{TAG:0e000a00000002002800} Tôi gợi ý bạn nên đi dạo một vòng quanh đảo xem sao.{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Có khi lát nữa tôi cũng ra ngoài đi dạo một chút.{TAG:0e000a00000002002800}\n{TAG:0e0028003700040000cd0000}Vận động chân tay tí cho giãn gân cốt ấy mà{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028001e00040000cd0000}Ồ! Nhắc tới tập thể dục mới nhớ!{TAG:0e000a00000002002800}{TAG:0e0028002900040000cd0000} Mấy chùm\n{TAG:0e000000030002000100}{TAG:0e00320000000400000403cd}dây leo {TAG:0e00000003000200ffff}trên vách đá gần đây chắc chắn lắm, ai cũng có thể đu lên trèo được đấy.\n{TAG:0e0028003600040000cd0000}Leo cái đó vận động đổ mồ hôi đã đời luôn!{TAG:0e000a00000002002800}{TAG:0e0028000200040000cd0000} Bạn thử nhấn {TAG:0e000000030002000100}\ue0a0{TAG:0e00000003000200ffff} để trèo lên xem sao.\nTôi cá là bạn sẽ cực kỳ thích mê cho coi.{TAG:0e00000004000000}{TAG:0e0028002200040000cd0000}Nói chuyện với bạn sau nha, {TAG:0e006e0001000000}!"
  ),
  # 83: MAIL_HA_BirthDayN [103]
  (
    "Thanks for celebrating my birthday\nwith me the other day. I was so\nmoved that you got a present for\nme that I started sweating from my\neyes. And now I want you to have a\nlittle something in return. Enjoy!",
    "Cảm ơn cậu đã đến chung vui sinh nhật\nvới tớ hôm trước nhé. Tớ đã xúc động\nnghẹn ngào trước món quà của cậu\nđến mức mồ hôi túa ra từ cả hai khóe mắt luôn.\nGiờ tớ có chút quà mọn đáp lễ gửi tặng lại cậu nè.\nHy vọng cậu sẽ thích nhé!"
  ),
  # 84: MAIL_HA_Game [102]
  (
    "I got so excited playing that game\nwith you the other day, I think\nI'm STILL sweating from it! Also,\nI've sent you the prize I owe you.\nWe should play again sometime!",
    "Hôm trước chơi trò kia với cậu đã quá xá,\ntới tận giờ người tớ vẫn còn hừng hực mồ hôi\nmồ kê đây này! Nhân tiện thì tớ có gửi kèm\nphần thưởng tớ còn nợ cậu đó nha.\nHôm nào tụi mình lại so tài tiếp nhé!"
  ),
  # 85: MAIL_HA_HHA_BuildCelebration [201]
  (
    "Bring the sweat! –{TAG:0e006e000a000000}",
    "Cháy hết mình nào! –{TAG:0e006e000a000000}"
  ),
  # 86: MAIL_HA_ReMoveIn [106]
  (
    "You sent me a nice letter soon\nafter I got here, and it really meant\na lot to me. In fact, I'd be willing to\nmake you my permanent workout\nbuddy if you think you can handle\nsweating that much.",
    "Cậu gửi cho tớ bức thư ấm áp ghê ngay sau khi\ntớ dọn tới đây, tớ quý lắm luôn đó. Thật lòng thì\ntớ cực kỳ sẵn lòng nhận cậu làm bạn tập thể hình\nruột của tớ trọn đời luôn, nếu cậu tự tin mình\nchịu nổi việc đổ mồ hôi cật lực cỡ đó cùng tớ!"
  ),
  # 87: MAIL_HA_ReSpecial [218]
  (
    "From sweaty {TAG:0e006e000a000000}",
    "Từ người bạn đầm đìa mồ hôi {TAG:0e006e000a000000}"
  ),
  # 88: BO_FreeD_RumorP_Favorite [107_06]
  (
    "{TAG:0e0028000600040000cd0000}Man, that's cool.{TAG:0e000a0002000000} You're not a sports\nperson. {TAG:0e0028002700040000cd0000}{TAG:0e000a0002000000}Getting shoved around by\nsweaty folks ain't for everyone.",
    "{TAG:0e0028000600040000cd0000}Trời ơi, hay quá ta.{TAG:0e000a0002000000} Cậu cũng chẳng khoái thể thao giống tớ nhỉ. {TAG:0e0028002700040000cd0000}{TAG:0e000a0002000000}Cái trò bị cả đám người mồ hôi mồ kê nhễ nhại xô qua đẩy lại đâu phải ai cũng ham hố nổi đâu."
  ),
  # 89: BO_Conv_HA [202]
  (
    "{TAG:0e0028000b00040002cd0000}{TAG:0e0028001400040000cd0000}C'mon, {TAG:0e006e001f00020000cd}!{TAG:0e000a00000002002800}\n{TAG:0e0028003600040000cd0000}Let's break a sweat together!\nIt will be good for you! {TAG:0e00000004000000}{TAG:0e0028000000040002cd0000}{TAG:0e0028001a00040000cd0000}Hey, hold on now.{TAG:0e000a00000002002800}\nThat \"{TAG:0e006e0005000000}\" you just said.\n{TAG:0e0028003b00040000cd0000}That's pretty awesome!{TAG:0e0028002000040002cd0000}{TAG:0e0028000100040002cd0000}",
    "{TAG:0e0028000b00040002cd0000}{TAG:0e0028001400040000cd0000}Thôi nào, {TAG:0e006e001f00020000cd}!{TAG:0e000a00000002002800}\n{TAG:0e0028003600040000cd0000}Tụi mình cùng nhau đổ mồ hôi luyện tập đi nào!\nTốt cho sức khỏe của cậu lắm đấy! {TAG:0e00000004000000}{TAG:0e0028000000040002cd0000}{TAG:0e0028001a00040000cd0000}Khoan đã, dừng lại chút coi.{TAG:0e000a00000002002800}\nCái câu \"{TAG:0e006e0005000000}\" cậu vừa thốt ra ấy.\n{TAG:0e0028003b00040000cd0000}Nghe ngầu đét luôn á!{TAG:0e0028002000040002cd0000}{TAG:0e0028000100040002cd0000}"
  ),
  # 90: BO_React_Shopping_Tailor [002]
  (
    "I bet I could sweat all summer long\nand still not stink up {TAG:0e00320002000000}\n{TAG:0e007d00000002000000}!",
    "Tớ cá là mình có đổ mồ hôi nhễ nhại suốt cả mùa hè\nthì cái {TAG:0e00320002000000}\n{TAG:0e007d00000002000000} này cũng chẳng bị ám mùi hôi đâu!"
  ),
  # 91: BO_React_Watching_Art [006]
  (
    "{TAG:0e0028000f00040000cd0000}I always get kinda sweaty when I\nlook at this painting. {TAG:0e000a0002000000}There's just\ntoo much going on for me!",
    "{TAG:0e0028000f00040000cd0000}Mỗi lần ngắm bức tranh này là người tớ lại toát hết cả mồ hôi hột. {TAG:0e000a0002000000}Trong tranh có nhiều chi tiết rối rắm quá làm đầu tớ load không kịp luôn!"
  ),
  # 92: AN_FreeA_Always [071_01]
  (
    "So get this.{TAG:0e000a0001000000} {TAG:0e0028003100040000cd0000}In the dream, I'd just\nwon the {TAG:0e0087000600020000cd} world\nchampionship, {TAG:0e006e0005000000}.{TAG:0e0028000100040000cd0000}{TAG:0e00000004000000}The crowd's cheering,{TAG:0e000a0001000000} I'm all sweaty,{TAG:0e000a0001000000}\nand who comes up to do the victory\ninterview?{TAG:0e000a0002000000} {TAG:0e0028001c00040000cd0000}{TAG:0e00320003000000}{TAG:0e006e000b00020000cd}!{TAG:0e00000004000000}{TAG:0e0028001300040000cd0000}But it was all{TAG:0e006e0000000000}wrong.{TAG:0e000a0002000000} {TAG:0e00320007000e000400480065000600530068006500} was just\nasking questions about {TAG:0e0087000100020000cd}\nand {TAG:0e0087000800020000cd}.{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Then the next thing I know, {TAG:0e000a0001000000}I'm\nracing {TAG:0e006e000b00020000cd} across a\npool of {TAG:0e0087000100020000cd}.{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Anyway, it gets hazy from there.{TAG:0e000a00000002002800} {TAG:0e0028001200040000cd0000}All\nI know is I woke up REALLY wanting\nto take up {TAG:0e0087000600020000cd}.{TAG:0e000a0001000000} Go figure.",
    "Nghe chị kể nè.{TAG:0e000a0001000000} {TAG:0e0028003100040000cd0000}Trong giấc mơ, chị vừa mới giành chức\nvô địch thế giới môn {TAG:0e0087000600020000cd} xong, {TAG:0e006e0005000000}.{TAG:0e0028000100040000cd0000}{TAG:0e00000004000000}Khán giả reo hò ầm ĩ,{TAG:0e000a0001000000} người chị thì mồ hôi mồ kê nhễ nhại,{TAG:0e000a0001000000}\nvà em đoán xem ai chạy đến phỏng vấn nhà vô địch nào?{TAG:0e000a0002000000} {TAG:0e0028001c00040000cd0000}{TAG:0e00320003000000}{TAG:0e006e000b00020000cd} chứ ai!{TAG:0e00000004000000}{TAG:0e0028001300040000cd0000}Nhưng mọi chuyện cứ thấy{TAG:0e006e0000000000} sai sai thế nào ấy.{TAG:0e000a0002000000} {TAG:0e00320007000e000400480065000600530068006500} toàn hỏi mấy câu dở hơi về {TAG:0e0087000100020000cd}\nvới {TAG:0e0087000800020000cd}.{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Rồi chớp mắt một cái, {TAG:0e000a0001000000}chị lại thấy mình\nđang đua tốc độ với {TAG:0e006e000b00020000cd} băng qua một\nhồ bơi chứa đầy {TAG:0e0087000100020000cd}.{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Dù sao thì đoạn sau bắt đầu mông lung dần.{TAG:0e000a00000002002800} {TAG:0e0028001200040000cd0000}Chị chỉ\nnhớ là lúc tỉnh dậy chị THỰC SỰ cực kỳ muốn\ntập chơi môn {TAG:0e0087000600020000cd}.{TAG:0e000a0001000000} Chẳng hiểu nổi luôn."
  ),
  # 93: AN_FreeA_ClothesN [105_02]
  (
    "{TAG:0e0028003600040000cd0000}There's totally nothing comfier than\nmy {TAG:0e007d000500020000cd}.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Doesn't matter if I'm gardening up a\nsweat outside or just chilling on the\ncouch,{TAG:0e000a0002000000} {TAG:0e0028000200040000cd0000}these clothes rock.",
    "{TAG:0e0028003600040000cd0000}Đúng là chẳng có đồ gì mặc sướng và thoải mái bằng\n{TAG:0e007d000500020000cd} của chị hết.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Bất kể là lúc chị ra ngoài lăn xả làm vườn mồ hôi nhễ nhại hay chỉ lười biếng nằm ườn trên ghế sô-pha,{TAG:0e000a0002000000} {TAG:0e0028000200040000cd0000}bộ cánh này đều đỉnh của chóp luôn."
  ),
  # 94: AN_FreeA_ClothesP [020_02]
  (
    "{TAG:0e0028003300040000cd0000}You look ready to take on the world\nin your {TAG:0e007d000500020000cd}!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Well, conquering the planet is gonna\nwork up a MEGA sweat,{TAG:0e000a0001000000} {TAG:0e0028003700040000cd0000}so remember\nto stay hydrated, {TAG:0e006e0005000000}!",
    "{TAG:0e0028003300040000cd0000}Khoác lên mình bộ {TAG:0e007d000500020000cd} trông em như đã sẵn sàng đi giải cứu cả thế giới vậy!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Cơ mà đi chinh phục địa cầu là sẽ đổ mồ hôi hột siêu cấp vô địch luôn đấy,{TAG:0e000a0001000000} {TAG:0e0028003700040000cd0000}nhớ uống thật nhiều nước nha, {TAG:0e006e0005000000}!"
  ),
  # 95: FU_FreeB_Furniture_Genre [026]
  (
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028001a00040000cd0000}{TAG:0e00320003000000}{TAG:0e00320002000000}{TAG:0e007d00000002000000}?{TAG:0e00000004000000}{TAG:0e000a0002000000}{TAG:0e0028003900040000cd0000}You don't see those being used in\nthe great outdoors too often.{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028001e00040000cd0000}{TAG:0e0028000200040000cd0000}Though I sure wouldn't mind having\none of those around for my next\nseaside speed-reading sesh.\n{TAG:0e0028002000040000cd0000}I'm not kidding. {TAG:0e000a0002000000}Last time I was\nflipping pages so fast,{TAG:0e000a0001000000}{TAG:0e0028001a00040000cd0000} I nearly\nbroke a sweat, {TAG:0e006e0005000000}!",
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028001a00040000cd0000}{TAG:0e00320003000000}{TAG:0e00320002000000}{TAG:0e007d00000002000000} ư?{TAG:0e00000004000000}{TAG:0e000a0002000000}{TAG:0e0028003900040000cd0000}Hiếm khi thấy ai mang món này ra tận ngoài trời sử dụng như thế này lắm đấy.{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028001e00040000cd0000}{TAG:0e0028000200040000cd0000}Dù vậy mình cũng chẳng hề từ chối một món tiện lợi thế này cho buổi luyện đọc sách tốc độ bên bờ biển sắp tới đâu.\n{TAG:0e0028002000040000cd0000}Mình nói thật lòng đấy nha. {TAG:0e000a0002000000}Lần trước mình lật trang sách nhanh đến mức,{TAG:0e000a0001000000}{TAG:0e0028001a00040000cd0000} suýt chút nữa là toát cả mồ hôi hột luôn đó, {TAG:0e006e0005000000}!"
  ),
  # 96: FU_React_Sitting [114]
  (
    "{TAG:0e0028002d00040000cd0000}I'm sweating just sitting here!",
    "{TAG:0e0028002d00040000cd0000}Mới chỉ ngồi yên ở đây thôi mà mồ hôi mình đã túa ra rồi!"
  ),
  # 97: OT_FreeA_AlwaysA [022_02]
  (
    "{TAG:0e0028000b00040000cd0000}I've even given them a try.\nReally, I have, {TAG:0e006e0006000000}.{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}But holding a NookPhone above my\nface,{TAG:0e000a0001000000} trying to get a perfect angle{TAG:0e006e0000000000}{TAG:0e000a0002000000}\n{TAG:0e0028000c00040000cd0000}My arms are like rubber afterwards!\nI say, why work up a sweat{TAG:0e000a0001000000}{TAG:0e0028003500040000cd0000} when you\ncan pay a professional photographer\nto do all the heavy lifting for you?",
    "{TAG:0e0028000b00040000cd0000}Tôi cũng đã từng tự chụp ảnh thử rồi đấy chứ.\nThật lòng đấy, {TAG:0e006e0006000000}.{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Thế nhưng cái cảnh phải giơ cao chiếc NookPhone qua đầu,{TAG:0e000a0001000000} rồi căn ke từng góc chụp sao cho thật hoàn hảo{TAG:0e006e0000000000}{TAG:0e000a0002000000}\n{TAG:0e0028000c00040000cd0000}Chụp xong mà tay tôi mỏi nhừ như cọng bún luôn!\nTôi mới bảo, việc gì phải khổ sở toát mồ hôi mệt xác{TAG:0e000a0001000000}{TAG:0e0028003500040000cd0000} trong khi mình hoàn toàn có thể chi tiền thuê một nhiếp ảnh gia chuyên nghiệp gánh vác mọi khâu nặng nhọc cho mình?"
  ),
  # 98: OT_FreeA_ClothesP [014]
  (
    "{TAG:0e0028001c00040000cd0000}Darling,{TAG:0e000a0001000000} what ARE you thinking?{TAG:0e000a0002000000}\nYour outfit{TAG:0e006e0000000000}{TAG:0e0028002d00040000cd0000}just looking at it is\nmaking me sweat! It is summertime!\n{TAG:0e0028001200040000cd0000}There are fashion DOs and fashion\nDON'Ts. {TAG:0e000a0002000000}And this{TAG:0e006e0000000000}{TAG:0e0028003500040000cd0000}this is a fashion\nYOU MUST BE JOKING.",
    "{TAG:0e0028001c00040000cd0000}Cưng à,{TAG:0e000a0001000000} rốt cuộc cậu đang nghĩ cái gì trong đầu vậy hả?{TAG:0e000a0002000000}\nBộ cánh của cậu{TAG:0e006e0000000000}{TAG:0e0028002d00040000cd0000} mới nhìn thôi là đã làm tôi toát cả mồ hôi hột rồi! Đang giữa mùa hè đấy nhé!\n{TAG:0e0028001200040000cd0000}Thời trang luôn có những quy tắc NÊN và KHÔNG NÊN rõ ràng. {TAG:0e000a0002000000}Còn bộ đồ này{TAG:0e006e0000000000}{TAG:0e0028003500040000cd0000} đích thị là một trò đùa thời trang KHÔNG THỂ TIN NỔI rồi!"
  ),
  # 99: OT_FreeB_Furniture_Genre [033]
  (
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028000f00040000cd0000}Now, wait just a minute! {TAG:0e000a0002000000}Who put\n{TAG:0e00320002000000}{TAG:0e007d00000002000000}\nout here?!{TAG:0e00000004000000}{TAG:0e0014000300020003cd}{TAG:0e0014000300020006cd}{TAG:0e0028002d00040000cd0000}If I get too hot,{TAG:0e000a0001000000} I'll start sweating,{TAG:0e000a0002000000}\nand my makeup will run, and{TAG:0e006e0000000000}{TAG:0e000a0003000000}and{TAG:0e006e0000000000}{TAG:0e000a0003000000}{TAG:0e0028003400040000cd0000}\nactually, that's rather nice{TAG:0e006e0000000000}",
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028000f00040000cd0000}Khoan đã, dừng lại một chút coi! {TAG:0e000a0002000000}Ai lại vứt món\n{TAG:0e00320002000000}{TAG:0e007d00000002000000}\nchỏng chơ ngoài này thế này?!{TAG:0e00000004000000}{TAG:0e0014000300020003cd}{TAG:0e0014000300020006cd}{TAG:0e0028002d00040000cd0000}Nhỡ trời nóng quá,{TAG:0e000a0001000000} tôi sẽ đổ mồ hôi nhễ nhại,{TAG:0e000a0002000000}\nrồi cả lớp phấn trang điểm xinh đẹp của tôi sẽ trôi nhem nhuốc ra mất, và{TAG:0e006e0000000000}{TAG:0e000a0003000000}và{TAG:0e006e0000000000}{TAG:0e000a0003000000}{TAG:0e0028003400040000cd0000}\ncơ mà thực ra ngắm kỹ lại thấy cũng hay ho phết nhỉ{TAG:0e006e0000000000}"
  ),
  # 100: OT_FreeC_FurnitureP_Genre [012]
  (
    "{TAG:0e0028002600040000cd0000}Are you the sporting type?{TAG:0e000a00000002002800}\n{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028002200040000cd0000}You must be, {TAG:0e000a0001000000}since you have your\nown {TAG:0e007d00000002000000}.\n{TAG:0e0028000d00040000cd0000}Maybe I should take a page from\nyour book and take up a sport.{TAG:0e000a0002000000}\nLet's see.{TAG:0e000a0001000000} Perhaps{TAG:0e006e0000000000}{TAG:0e000a00000002000d00}{TAG:0e0028001e00040000cd0000}{TAG:0e000a0002000000}{TAG:0e0087000600020000cd}!\n{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028002700040000cd0000}No.{TAG:0e000a0001000000} No.{TAG:0e000a0001000000} Too much sweating.{TAG:0e000a00000002002800}\n{TAG:0e0028003500040000cd0000}Perspiration is not one of my\nstrong suits, {TAG:0e006e0006000000}.",
    "{TAG:0e0028002600040000cd0000}Cậu thuộc tuýp người đam mê thể thao à?{TAG:0e000a00000002002800}\n{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028002200040000cd0000}Hẳn là vậy rồi,{TAG:0e000a0001000000} khi mà cậu sắm hẳn cho mình\nmột chiếc {TAG:0e007d00000002000000} riêng thế này.\n{TAG:0e0028000d00040000cd0000}Có khi tôi cũng nên học tập cậu\nmà bắt đầu chơi một môn thể thao xem sao nhỉ.{TAG:0e000a0002000000}\nĐể xem nào.{TAG:0e000a0001000000} Hay là{TAG:0e006e0000000000}{TAG:0e000a00000002000d00}{TAG:0e0028001e00040000cd0000}{TAG:0e000a0002000000}môn {TAG:0e0087000600020000cd} đi!\n{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028002700040000cd0000}Thôi.{TAG:0e000a0001000000} Thôi dẹp đi.{TAG:0e000a0001000000} Mồ hôi mồ kê nhễ nhại ghê lắm.{TAG:0e000a00000002002800}\n{TAG:0e0028003500040000cd0000}Đầm đìa mồ hôi không phải là sở trường quý phái của tôi đâu, {TAG:0e006e0006000000}."
  )
]

def validate():
    with open("tools/milestone5_targets.json") as f:
        targets = json.load(f)
    
    assert len(tests) == 25, f"Expected 25 tests, got {len(tests)}"
    rems = {}
    for i, (orig, trans) in enumerate(tests):
        target_idx = 75 + i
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
    print("\nALL 25 items in Part 4 PASSED tag validation!")
    return rems

if __name__ == "__main__":
    validate()
