import json
import re

TAG_REGEX = re.compile(r"\{TAG:[0-9a-fA-F]+\}")

tests = [
  # 1: SP_Ceremony [009]
  (
    "{TAG:0e0028003100040000cd0000}Our fine {TAG:0e006e0008000000} started\nwith nothing more than a single\ntent, and just look at it now.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}That's thanks to everyone's hard\nwork and dedication.{TAG:0e000a00000002002800}{TAG:0e0028001500040000cd0000} I simply can't\nthank you all enough!",
    "{TAG:0e0028003100040000cd0000}Hòn đảo {TAG:0e006e0008000000} tuyệt đẹp của chúng ta những ngày đầu\nchỉ vỏn vẹn một túp lều bạt đơn sơ,\nvậy mà quý vị hãy nhìn thành quả hôm nay xem!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Tất cả là nhờ sự cần lao và cống hiến hết mình của mọi người.{TAG:0e000a00000002002800}{TAG:0e0028001500040000cd0000} Tôi thực sự không biết nói lời cảm ơn quý vị sao cho xiết!"
  ),
  # 2: SP_boc_Spot_WherearenGarden [119_03]
  (
    "{TAG:0e0028003500040000cd0000}Isn't my apron cute? {TAG:0e000a0002000000}I don't like\nto toot my own horn, but I hafta\nadmit it's cute!{TAG:0e000a0002000000}{TAG:0e0028001400040000cd0000} A-heeheehee!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Anyway, I like to tell folks about\nit because Gram-Gram made it for\nme. {TAG:0e000a00000002002800}{TAG:0e0028000400040000cd0000}It matches her pants!{TAG:0e00000004000000}{TAG:0e0028000300040000cd0000}It's nice because I always think\nof her when I look at it. {TAG:0e000a0002000000}So it's like\nshe's never very far away{TAG:0e006e0000000000}",
    "{TAG:0e0028003500040000cd0000}Chiếc tạp dề của em dễ thương hông? {TAG:0e000a0002000000}Em chẳng thích tự khen mình đâu, nhưng quả thật là nó cưng xỉu luôn á!{TAG:0e000a0002000000}{TAG:0e0028001400040000cd0000} Hi-hi-hi!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Em thích khoe với mọi người lắm, vì chiếc tạp dề này là do chính tay bà nội may cho em đó. {TAG:0e000a00000002002800}{TAG:0e0028000400040000cd0000}Họa tiết còn ton-sur-ton với chiếc quần của bà nữa cơ!{TAG:0e00000004000000}{TAG:0e0028000300040000cd0000}Mỗi lần ngắm nhìn nó em lại nhớ đến bà. {TAG:0e000a0002000000}Cảm giác như bà luôn ở cạnh em, chẳng hề cách xa chút nào{TAG:0e006e0000000000}"
  ),
  # 3: SP_owl_25_Museum_Poster [024]
  (
    "{TAG:0e0028002700040000cd0000}Ah yes!{TAG:0e000a0002000000} I sent you another poster.\nThis one is to commemorate the\ncompletion of our{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028000c00040000cd0000}{TAG:0e000000030002000100}bug{TAG:0e00000003000200ffff} collection.{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}At least, I think I sent you a poster\nof the bug collection.{TAG:0e000a00000002002800} {TAG:0e000000020002004b00}{TAG:0e0028002b00040000cd0000}I actually couldn't\nbear to look at it!{TAG:0e000000020002006400}",
    "{TAG:0e0028002700040000cd0000}À đúng rồi!{TAG:0e000a0002000000} Tôi đã gửi cho bạn thêm một tấm áp phích kỷ niệm.\nTấm này là để chúc mừng bảo tàng chúng ta đã hoàn thành xuất sắc{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028000c00040000cd0000} bộ sưu tập {TAG:0e000000030002000100}côn trùng{TAG:0e00000003000200ffff}.{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Ít nhất thì tôi cũng nghĩ mình đã gửi đúng tấm áp phích côn trùng đó.{TAG:0e000a00000002002800} {TAG:0e000000020002004b00}{TAG:0e0028002b00040000cd0000}Nói thật lòng là tôi chẳng dám mở mắt ra nhìn nó lấy một giây nữa là!{TAG:0e000000020002006400}"
  ),
  # 4: SP_chy_HotelGuest [101_01]
  (
    "{TAG:0e0028001c00040000cd0000}Oh, hello again. {TAG:0e000a0002000000}You came to visit me.{TAG:0e000a0002000000}\nA-as I said you could,{TAG:0e000a0001000000} of course.{TAG:0e00000004000000}{TAG:0e0028001e00040000cd0000}If you're here to check on the room,{TAG:0e000a0001000000}\nI can promise as a fellow artist that\nI'll take exquisite care of it!{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}And naturally you're welcome to\nstay and relax as long as you like.",
    "{TAG:0e0028001c00040000cd0000}Ồ, xin chào bạn hiền. {TAG:0e000a0002000000}Bạn ghé qua thăm tôi đấy à.{TAG:0e000a0002000000}\nĐ-đúng như lời tôi đã mời,{TAG:0e000a0001000000} tất nhiên rồi.{TAG:0e00000004000000}{TAG:0e0028001e00040000cd0000}Nếu bạn tới để xem qua căn phòng,{TAG:0e000a0001000000}\ntôi xin lấy danh dự của một người nghệ sĩ hứa sẽ giữ gìn căn phòng này thật tinh tươm và hoàn mỹ!{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Và bạn cứ tự nhiên nán lại thư giãn bao lâu tùy thích nhé."
  ),
  # 5: SP_kpp_Spot_WherearenGarden [111_03]
  (
    "{TAG:0e0028000700040000cd0000}Thanks so much fer the terrific home!{TAG:0e000a00000002002800}\n{TAG:0e0028000600040000cd0000}Thar be nothin' like puttin' yer feet\nup fer an after-dinner cucumber.",
    "{TAG:0e0028000700040000cd0000}Cảm ơn nhóc nhiều lắm vì một tổ ấm tuyệt vời thế này!{TAG:0e000a00000002002800}\n{TAG:0e0028000600040000cd0000}Ăn tối xong xuôi mà được gác chân lên nghỉ ngơi nhâm nhi một quả dưa chuột thì đời chẳng còn gì bằng."
  ),
  # 6: SP_owl_Comment_DiveFish [DiveFish_07303]
  (
    "{TAG:0e0028000c00040000cd0000}While {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}sea pigs{TAG:0e00000003000200ffff} may sound rather adorable,{TAG:0e000a0002000000}\nthey are, in fact, {TAG:0e0028000b00040000cd0000}a species of deep-sea\ncucumber!{TAG:0e000a00000002002800}{TAG:0e0028002900040000cd0000}\nTheir plump, oval bodies are lined with\ntube feet, giving them the look of\nfat, little swine.{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Though they graze along the ocean\nfloor, sucking up scum, {TAG:0e000a0002000000}{TAG:0e0028000800040000cd0000}do NOT consider\nthem a delicacy!\n{TAG:0e0028001800040000cd0000}Their skin is coated with a toxic poison\nknown as holothurin.{TAG:0e000a0002000000}{TAG:0e0028000900040000cd0000} Indeed, they are\nperilous porkers to be sure!{TAG:0e00000004000000}{TAG:0e0028001700040000cd0000}Blech! {TAG:0e000a0001000000}Putrid porkers at that!",
    "{TAG:0e0028000c00040000cd0000}Tuy {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}lợn biển{TAG:0e00000003000200ffff} nghe tên có vẻ khá đáng yêu,{TAG:0e000a0002000000}\nnhưng thực chất chúng lại là {TAG:0e0028000b00040000cd0000}một loài hải sâm sống dưới đáy biển sâu!{TAG:0e000a00000002002800}{TAG:0e0028002900040000cd0000}\nCơ thể bầu dục béo tròn của chúng mọc đầy những ống chân nhỏ li ti, trông chẳng khác nào những chú ỉn mập mạp.{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Dù chúng chỉ đi dạo kiếm ăn dọc đáy biển và hút các cặn bã hữu cơ, {TAG:0e000a0002000000}{TAG:0e0028000800040000cd0000}nhưng TUYỆT ĐỐI ĐỪNG xem chúng là món cao lương mỹ vị!\n{TAG:0e0028001800040000cd0000}Lớp da của chúng chứa đầy một loại độc tố nguy hiểm gọi là holothurin.{TAG:0e000a0002000000}{TAG:0e0028000900040000cd0000} Quả thực, chúng là những 'chú lợn' cực kỳ nguy hiểm!{TAG:0e00000004000000}{TAG:0e0028001700040000cd0000}Eo ôi! {TAG:0e000a0001000000}Lại còn gớm ghiếc nữa chứ!"
  ),
  # 7: SP_owl_Comment_DiveFish [DiveFish_06920]
  (
    "{TAG:0e0028002900040000cd0000}The {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}firefly squid{TAG:0e00000003000200ffff} is a fascinating\nlittle cephalopod.{TAG:0e000a00000002002800}{TAG:0e0028000700040000cd0000} It shines with\nbioluminescent light{TAG:0e000a0001000000}{TAG:0e006e0000000000}\n{TAG:0e0028001c00040000cd0000}Its arms, {TAG:0e000a0001000000}eyes,{TAG:0e000a0001000000} and mantle all produce\na soft blue glow!{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Why does it glow?{TAG:0e000a0002000000} It may be trying to\nattract prey,{TAG:0e000a0001000000} or perhaps signal a mate.{TAG:0e00000004000000}{TAG:0e0028001600040000cd0000}Or it may be counter-illuminating!\nThat is, {TAG:0e0028002900040000cd0000}it shines just bright enough\nto blend in with the light from above.\n{TAG:0e0028000200040000cd0000}In that way, it escapes predators in\nthe dark.{TAG:0e000a0002000000}{TAG:0e0028000700040000cd0000} Oh, to be gifted with such\nsplendid camouflage!",
    "{TAG:0e0028002900040000cd0000}Loài {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}mực đom đóm{TAG:0e00000003000200ffff} là một sinh vật chân đầu\nnhỏ bé vô cùng kỳ thú.{TAG:0e000a00000002002800}{TAG:0e0028000700040000cd0000} Cơ thể chúng có khả năng\nphát quang sinh học{TAG:0e000a0001000000}{TAG:0e006e0000000000}\n{TAG:0e0028001c00040000cd0000}Từ xúc tu, {TAG:0e000a0001000000}mắt,{TAG:0e000a0001000000} cho tới lớp màng áo đều tỏa ra\nánh sáng xanh lam dịu nhẹ!{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Vì sao chúng lại phát sáng ư?{TAG:0e000a0002000000} Có thể là để nhử con mồi,{TAG:0e000a0001000000} hoặc để phát tín hiệu cho bạn tình.{TAG:0e00000004000000}{TAG:0e0028001600040000cd0000}Hoặc cũng có thể là cơ chế phát quang ngược để ngụy trang!\nNghĩa là, {TAG:0e0028002900040000cd0000}chúng phát sáng vừa đủ để hòa lẫn vào ánh sáng chiếu từ mặt nước xuống.\n{TAG:0e0028000200040000cd0000}Bằng cách đó, chúng lẩn trốn kẻ săn mồi trong bóng tối sâu thẳm.{TAG:0e000a0002000000}{TAG:0e0028000700040000cd0000} Chao ôi, được ban tặng tài ngụy trang tuyệt diệu dường ấy thật đáng ngưỡng mộ!",
  ),
  # 8: ZK_Conv_FU [104]
  (
    "{TAG:0e0028001500040000cd0000}Don't worry your pretty little head\nabout it!{TAG:0e000a00000002002800}{TAG:0e0028000700040000cd0000} The process is effortless\nfor an artist such as myself, {TAG:0e006e0005000000}.",
    "{TAG:0e0028001500040000cd0000}Cậu đừng bận tâm làm chi cho mệt cái đầu nhỏ xinh đẹp đó!{TAG:0e000a00000002002800}{TAG:0e0028000700040000cd0000} Quá trình sáng tạo đó với một người nghệ sĩ tầm cỡ như tôi thì dễ như trở bàn tay ấy mà, {TAG:0e006e0005000000}."
  ),
  # 9: ZK_Spot_WherearenAmiibo [201_02]
  (
    "{TAG:0e0028000000040000cd0000}Let's just take the conversation to\nthat other person's vacation home!{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}I think it would be super fun to\nhead over together and see what\nit's like over there, {TAG:0e006e0006000000}!\n{TAG:0e0028001500040000cd0000}Lead the way, my friend!{TAG:0e000a0002000000} The great\nunknown awaits!",
    "{TAG:0e0028000000040000cd0000}Tụi mình sang thẳng ngôi nhà nghỉ dưỡng của người đó rồi tiếp tục trò chuyện đi!{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Tôi nghĩ sẽ vui hết nấc nếu tụi mình cùng nhau ghé qua xem bên ấy bài trí ra sao đấy, {TAG:0e006e0006000000}!\n{TAG:0e0028001500040000cd0000}Dẫn đường đi nào, bạn hiền!{TAG:0e000a0002000000} Chân trời mới lạ đang vẫy gọi chúng ta!"
  ),
  # 10: OBJ_Snowman [004_01]
  (
    "{TAG:0e0028003a00040000cd0000}Did you just...roll my head on the\nground?!{TAG:0e00000004000000}{TAG:0e0028001700040000cd0000}You need to roll the body to make it\nbigger, not the head! {TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000}Ugh, now I'm\nall top-heavy!",
    "{TAG:0e0028003a00040000cd0000}Có phải... cậu vừa lăn phần đầu của tôi dưới đất không đấy?!{TAG:0e00000004000000}{TAG:0e0028001700040000cd0000}Cậu phải lăn phần thân cho to ra chứ ai lại đi lăn phần đầu bao giờ! {TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000}Trời ơi, giờ trông tôi đầu to đít teo, nặng trịch phần trên rồi này!"
  ),
  # 11: BO_FreeC_FurnitureP_Theme [007]
  (
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028000200040000cd0000}Oh yeah,{TAG:0e000a0002000000} I really dig stuff like\nthis {TAG:0e007d00000002000000}.{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028000400040000cd0000}{TAG:0e000a0002000000}It can make anybody's house feel\nlike a vacation destination!",
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028000200040000cd0000}Chuẩn luôn,{TAG:0e000a0002000000} tớ cực kỳ khoái mấy món đồ kiểu như\nchiếc {TAG:0e007d00000002000000} này nè.{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028000400040000cd0000}{TAG:0e000a0002000000}Có nó là căn nhà của ai trông cũng ngập tràn không khí nghỉ dưỡng sang xịn liền!"
  ),
  # 12: BO_Quest_CatchFishInsect_Begin [023]
  (
    "{TAG:0e0028002900040000cd0000}I want to record a cicada's screams.{TAG:0e000a0004000000}\nSo I can play them during the winter,\nand {TAG:0e0028000200040000cd0000}make it feel like summer!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Can ya catch one for me?{TAG:0e000a00000002002800} {TAG:0e0028000700040000cd0000}{TAG:0e000a0002000000}Any\ncicada's cool. {TAG:0e000a0004000000}They all scream\nthe same thing all summer long!{TAG:0e0028000600040000cd0000}",
    "{TAG:0e0028002900040000cd0000}Tớ muốn thu âm lại tiếng ve sầu kêu râm ran.{TAG:0e000a0004000000}\nĐể mùa đông lạnh giá mở lên nghe,\nvà {TAG:0e0028000200040000cd0000}cho có không khí mùa hè ấm áp!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Cậu bắt giùm tớ một con ve được không?{TAG:0e000a00000002002800} {TAG:0e0028000700040000cd0000}{TAG:0e000a0002000000}Ve nào\ncũng được hết á. {TAG:0e000a0004000000}Suốt cả mùa hè con nào kêu nghe cũng y xì nhau mà!{TAG:0e0028000600040000cd0000}"
  ),
  # 13: AN_FreeC_FurnitureP_Genre [030]
  (
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028000700040000cd0000}Whoa, sweet! {TAG:0e000a0002000000}I love your\n{TAG:0e007d00000002000000}!{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028002500040000cd0000}I dig how you make your place feel\nfun to live in, {TAG:0e006e0005000000}!",
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028000700040000cd0000}U oa, đỉnh đấy! {TAG:0e000a0002000000}Chị thích chiếc\n{TAG:0e007d00000002000000} của em lắm nhé!{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028002500040000cd0000}Chị rất kết cách em decor khiến cho tổ ấm của mình lúc nào cũng tràn ngập niềm vui sống động thế này, {TAG:0e006e0005000000}!"
  ),
  # 14: FU_FreeA_Always [024]
  (
    "{TAG:0e0028002900040000cd0000}The latest writing tools come with all\nkinds of features,{TAG:0e000a0002000000} so {TAG:0e0028000600040000cd0000}there's bound\nto be one for just about anyone{TAG:0e000a0001000000}{TAG:0e006e0000000000}\n{TAG:0e0028002500040000cd0000}For me,{TAG:0e000a0002000000} there was that one special\npencil,{TAG:0e000a0002000000} the one {TAG:0e0028000600040000cd0000}that made me care\nabout what I use to write with.\n{TAG:0e0028003100040000cd0000}The softness of the graphite in that\npencil made writing feel so good{TAG:0e000a0001000000}{TAG:0e006e0000000000}\n{TAG:0e0028000200040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0005000000},{TAG:0e000a0002000000} it was inspiring!",
    "{TAG:0e0028002900040000cd0000}Mấy dụng cụ viết lách thời nay có đủ loại tính năng xịn sò,{TAG:0e000a0002000000} thế nên {TAG:0e0028000600040000cd0000}chắc chắn ai cũng\nsẽ tìm được một món vừa ý cho mình{TAG:0e000a0001000000}{TAG:0e006e0000000000}\n{TAG:0e0028002500040000cd0000}Với mình,{TAG:0e000a0002000000} từng có một chiếc bút chì\nđặc biệt,{TAG:0e000a0002000000} chính chiếc bút đó {TAG:0e0028000600040000cd0000}đã khiến mình bắt đầu chú ý\nvà nâng niu những cây bút mình dùng để viết lách.\n{TAG:0e0028003100040000cd0000}Nét chì than mềm mại êm ái của nó khiến cảm giác lướt bút trên trang giấy trở nên tuyệt vời vô cùng{TAG:0e000a0001000000}{TAG:0e006e0000000000}\n{TAG:0e0028000200040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0005000000},{TAG:0e000a0002000000} quả thực tràn đầy cảm hứng!"
  ),
  # 15: HA_FreeC_FurnitureP_Theme [015]
  (
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028000200040000cd0000}I'm surprised how much I love your\n{TAG:0e007d00000002000000}.{TAG:0e000a0002000000} {TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}The\nmaterial feels super nice!",
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028000200040000cd0000}Tớ cũng bất ngờ là mình lại mê chiếc\n{TAG:0e007d00000002000000} của cậu đến thế đấy.{TAG:0e000a0002000000} {TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}Chất\nliệu sờ vào êm ái cực kỳ luôn!"
  ),
  # 16: SP_plo_Spot_WherearenOrder [002]
  (
    "{TAG:0e0028002200040000cd0000}You're the expert!{TAG:0e000a0002000000} I'm gonna count\non you not to wing it.",
    "{TAG:0e0028002200040000cd0000}Bạn đúng là chuyên gia thực thụ!{TAG:0e000a0002000000} Tôi trông cậy hoàn toàn vào sự tỉ mỉ của bạn, đừng làm ẩu đấy nhé."
  ),
  # 17: SP_mol_Spot_WherearenGarden [129_07]
  (
    "{TAG:0e0028002500040000cd0000}And while you're at it,{TAG:0e000a0001000000} why don't you\nfix this room up nice too?{TAG:0e000a00000002002800} {TAG:0e0028002200040000cd0000}Countin'\non ya!",
    "{TAG:0e0028002500040000cd0000}Và nhân tiện đang ở đây,{TAG:0e000a0001000000} sao bạn không tiện tay\ntân trang lại luôn căn phòng này cho thật đẹp nhỉ?{TAG:0e000a00000002002800} {TAG:0e0028002200040000cd0000}Trông cậy\ncả vào bạn đấy nhé!"
  ),
  # 18: FU_GEvent_Easter [113]
  (
    "{TAG:0e0028001500040000cd0000}How wonderful! {TAG:0e000a0002000000}I knew I could count\non you. {TAG:0e000a0002000000}Now then, which eggs are\nyou going to trade to me?",
    "{TAG:0e0028001500040000cd0000}Tuyệt vời quá! {TAG:0e000a0002000000}Mình biết là có thể tin tưởng và trông cậy\nvào bạn mà. {TAG:0e000a0002000000}Nào, bạn định đổi những quả trứng nào với mình thế?"
  ),
  # 19: SP_owl_00_Common [1001]
  (
    "{TAG:0e0028000200040000cd0000}I shall take good care of it, {TAG:0e000a0002000000}you\nmay be sure.{TAG:0e00000004000000}{TAG:0e0028002200040000cd0000}Now then, {TAG:0e000a0002000000}is there anything else I can\nassist you with today?",
    "{TAG:0e0028000200040000cd0000}Tôi sẽ chăm sóc món hiện vật này thật cẩn thận,{TAG:0e000a0002000000} bạn cứ yên tâm nhé.{TAG:0e00000004000000}{TAG:0e0028002200040000cd0000}Bây giờ, {TAG:0e000a0002000000}tôi có thể hỗ trợ gì thêm cho bạn nữa không?"
  ),
  # 20: MAIL_OT_SendPresent [207]
  (
    "Take care of it, {TAG:0e006e000a000000}",
    "Nhớ giữ gìn nó cẩn thận nhé, {TAG:0e006e000a000000}"
  ),
  # 21: BO_Quest_VisitN_Trade [203]
  (
    "{TAG:0e0028000200040000cd0000}I've took real good care of it, so\nit's not smelly or too sticky!{TAG:0e000a00000002002800}\n{TAG:0e0028002200040000cd0000}You take care of it too, OK?",
    "{TAG:0e0028000200040000cd0000}Tớ đã giữ gìn nó cẩn thận lắm rồi đó, nên\nnó chẳng hề bị hôi hay dính dớp tí nào đâu!{TAG:0e000a00000002002800}\n{TAG:0e0028002200040000cd0000}Cậu nhận về cũng nhớ giữ gìn cẩn thận nha, chịu không?"
  ),
  # 22: AN_Select_Present [410]
  (
    "{TAG:0e0028000600040000cd0000}This bug is really cool and all, {TAG:0e000a0002000000}but\nI'm not sure I'm the right gal to\ntake care of it, {TAG:0e006e0005000000}.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}You should show it to {TAG:0e000000030002000300}Blathers{TAG:0e00000003000200ffff}. {TAG:0e000a0002000000}I'm\nsure he'll be really happy{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028003600040000cd0000}after his\nfreak-out, that is.",
    "{TAG:0e0028000600040000cd0000}Chú bọ này trông ngầu đét thật đấy, {TAG:0e000a0002000000}nhưng\nchị không chắc mình là người thích hợp để\nchăm sóc nó đâu, {TAG:0e006e0005000000}.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Em nên mang nó qua cho {TAG:0e000000030002000300}Blathers{TAG:0e00000003000200ffff} xem đi. {TAG:0e000a0002000000}Chắc chắn\nlà bác ấy sẽ mừng rớt nước mắt luôn đấy{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028003600040000cd0000}tất nhiên là sau khi hết cơn hoảng loạn đã nhé."
  ),
  # 23: SP_kpp_Amiibo [101]
  (
    "{TAG:0e0028000200040000cd0000}Heh,{TAG:0e000a0002000000}{TAG:0e0028002400040000cd0000} what is it ye be needin' from ol'\n{TAG:0e000000030002000300}Kapp'n{TAG:0e00000003000200ffff}?{TAG:0e000a00000002002800}{TAG:0e000a0002000000}{TAG:0e0028001d00040000cd0000} Eh? Vacation home?{TAG:0e000a0002000000} Sounds\nbetter'n buried treasure{TAG:0e006e0000000000}\n{TAG:0e0028002500040000cd0000}I'll toss me lot in on that.{TAG:0e000a00000002002800}{TAG:0e0028002900040000cd0000} But ye'll be\nmakin' it a refuge grand enough fer\nthree generations o' me kin!{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}I'll set sail and head on over now to\nhear yer tall tale.{TAG:0e000a00000002002800}{TAG:0e0028000200040000cd0000} This home'll come\nstocked with lots o' cucumbers, yar?",
    "{TAG:0e0028000200040000cd0000}Hè hè,{TAG:0e000a0002000000}{TAG:0e0028002400040000cd0000} nhóc con có việc gì cần tới lão già\n{TAG:0e000000030002000300}Kapp'n{TAG:0e00000003000200ffff} này thế?{TAG:0e000a00000002002800}{TAG:0e000a0002000000}{TAG:0e0028001d00040000cd0000} Hả? Nhà nghỉ dưỡng á?{TAG:0e000a0002000000} Nghe còn bùi tai\nhơn cả kho báu chôn giấu ấy chứ{TAG:0e006e0000000000}\n{TAG:0e0028002500040000cd0000}Lão đồng ý hai tay hai chân luôn.{TAG:0e000a00000002002800}{TAG:0e0028002900040000cd0000} Nhưng nhóc phải\nthiết kế nó thành một chốn nghỉ ngơi bề thế đủ chỗ\ncho cả ba thế hệ nhà lão cùng hưởng đấy nhé!{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Lão sẽ giương buồm phi thuyền qua đó ngay để\nnghe nhóc trình bày kế hoạch.{TAG:0e000a00000002002800}{TAG:0e0028000200040000cd0000} Căn nhà này chắc chắn phải trữ sẵn thật nhiều dưa leo đấy, đúng không nào?"
  ),
  # 24: SP_kps_Spot_WherearenGarden [111_02]
  (
    "Dad loooves cucumbers,{TAG:0e000a0002000000}{TAG:0e0028000400040000cd0000} but I like\nwatermelon more.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Dad does make yummy cucumber\nstew though.{TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000}",
    "Bố thích mê dưa leo luôn,{TAG:0e000a0002000000}{TAG:0e0028000400040000cd0000} nhưng em thì lại thích\ndưa hấu hơn nhiều cơ.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Cơ mà món canh dưa leo hầm bố nấu\nthì ngon tuyệt cú mèo luôn á.{TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000}"
  ),
  # 25: DIALOG_Region [Item_14300]
  (
    "Event: {TAG:0e000000030002000100}Obon{TAG:0e00000003000200ffff}\nCelebrated mainly in Japan, it is said\nthat ancestral spirits will visit the living\nbeginning on August 13th, arriving on\ncreatures made from cucumber and\neggplant before departing once\nmore on the 16th.",
    "Sự kiện: {TAG:0e000000030002000100}Lễ hội Obon{TAG:0e00000003000200ffff}\nĐược tổ chức chủ yếu tại Nhật Bản. Tương truyền\nrằng linh hồn tổ tiên sẽ về thăm dương gian từ\nngày 13 tháng 8 trên lưng những linh vật cưỡi\nlàm bằng dưa leo và cà tím, rồi lại khởi hành\ntrở về thế giới bên kia vào ngày 16."
  )
]

def validate():
    with open("tools/milestone5_targets.json") as f:
        targets = json.load(f)
    
    assert len(tests) == 25, f"Expected 25 tests, got {len(tests)}"
    rems = {}
    for i, (orig, trans) in enumerate(tests):
        it = targets[i]
        tags_orig = TAG_REGEX.findall(orig)
        tags_trans = TAG_REGEX.findall(trans)
        assert tags_orig == tags_trans, f"Tag mismatch at item {i+1}: {tags_orig} vs {tags_trans}"
        key = f"{it['file']}:{it['label']}"
        rems[key] = {
            "file": it["file"],
            "label": it["label"],
            "src": it["src"],
            "new_text": trans,
            "category": it["category"]
        }
        print(f"Item {i+1}: PASSED ({len(tags_trans)} tags)")
    print("\nALL 25 items in Part 1 PASSED tag validation!")
    return rems

if __name__ == "__main__":
    validate()
