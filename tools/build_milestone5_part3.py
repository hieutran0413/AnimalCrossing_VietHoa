import json
import re

TAG_REGEX = re.compile(r"\{TAG:[0-9a-fA-F]+\}")

tests = [
  # 51: ZK_ApproachG_Easter [002]
  (
    "{TAG:0e0028000d00040000cd0000}I wonder what other recipes are out\nthere,{TAG:0e000a0002000000} lurking in the shadows,{TAG:0e000a0002000000}\njust waiting to be discovered.\n{TAG:0e0028001e00040000cd0000}{TAG:0e000a0002000000}This is just the type of intrigue that\nmy soon-to-be-written\nautobiography has been missing!",
    "{TAG:0e0028000d00040000cd0000}Không hiểu ngoài kia còn có những công thức nào khác nữa nhỉ,{TAG:0e000a0002000000} đang ẩn mình trong bóng tối,{TAG:0e000a0002000000} chờ đợi được ta khám phá.\n{TAG:0e0028001e00040000cd0000}{TAG:0e000a0002000000}Đó chính xác là nét lôi cuốn kỳ bí mà cuốn tự truyện sắp ra lò của tôi bấy lâu nay còn thiếu sót!"
  ),
  # 52: ZK_Quest_TreasureHunt_Begin [007]
  (
    "{TAG:0e0028000b00040000cd0000}Oh, wait{TAG:0e006e0000000000}it's the middle of the\nnight! {TAG:0e000a0002000000}{TAG:0e0028002700040000cd0000}We can't do a treasure hunt\nin the dark.{TAG:0e000a0002000000} Maybe another time?",
    "{TAG:0e0028000b00040000cd0000}Ấy, khoan đã{TAG:0e006e0000000000} trời đã khuya khoắt rồi cơ à! {TAG:0e000a0002000000}{TAG:0e0028002700040000cd0000}Tụi mình đâu thể mò mẫm truy tìm kho báu giữa đêm hôm tối tăm thế này.{TAG:0e000a0002000000} Để dịp khác nhé?"
  ),
  # 53: HA_FreeA_First01 [007]
  (
    "{TAG:0e0028002500040000cd0000}There's something cool about\nworking out in the dark.{TAG:0e000a00000002002800} {TAG:0e0028003700040000cd0000}Tough\nto see my muscles though.",
    "{TAG:0e0028002500040000cd0000}Tập luyện thể hình giữa đêm tối trông ngầu phết đấy chứ.{TAG:0e000a00000002002800} {TAG:0e0028003700040000cd0000}Có điều hơi khó để ngắm múi cơ bắp cuồn cuộn của tớ thôi."
  ),
  # 54: HA_FreeA_First02 [007]
  (
    "{TAG:0e0028002500040000cd0000}There's something cool about\nworking out in the dark.{TAG:0e000a00000002002800} {TAG:0e0028003700040000cd0000}Tough\nto see my muscles though.",
    "{TAG:0e0028002500040000cd0000}Tập luyện thể hình giữa đêm tối trông ngầu phết đấy chứ.{TAG:0e000a00000002002800} {TAG:0e0028003700040000cd0000}Có điều hơi khó để ngắm múi cơ bắp cuồn cuộn của tớ thôi."
  ),
  # 55: HA_Quest_TreasureHunt_Begin [106]
  (
    "{TAG:0e0028001a00040000cd0000}Wait. What?!{TAG:0e000a0002000000} I just realized how late\nit is!{TAG:0e000a0002000000}{TAG:0e0028001200040000cd0000} You can't look for treasure in\nthe dark!{TAG:0e000a0002000000} That's not fair to you.{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}We'll try again some other time.",
    "{TAG:0e0028001a00040000cd0000}Khoan đã. Cái gì cơ?!{TAG:0e000a0002000000} Tớ mới sực nhận ra trời đã muộn thế này rồi!{TAG:0e000a0002000000}{TAG:0e0028001200040000cd0000} Cậu làm sao mà mò kho báu giữa đêm tối mịt mùng được!{TAG:0e000a0002000000} Thế thì bất công cho cậu quá.{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Tụi mình để dịp khác chơi lại nhé."
  ),
  # 56: KO_FreeA_First01 [007]
  (
    "Walkin' outside in the dark,{TAG:0e000a0002000000} huh?{TAG:0e000a0002000000}\n{TAG:0e0028002500040000cd0000}I couldn't sleep,{TAG:0e000a0002000000} neither{TAG:0e000a0001000000}{TAG:0e006e0000000000}",
    "Cháu cũng đi dạo ngoài trời giữa đêm hôm khuya khoắt thế này à,{TAG:0e000a0002000000} hả?{TAG:0e000a0002000000}\n{TAG:0e0028002500040000cd0000}Bác cũng trằn trọc mãi chẳng chợp mắt nổi đây{TAG:0e000a0002000000}{TAG:0e000a0001000000}{TAG:0e006e0000000000}"
  ),
  # 57: KO_FreeA_First02 [007]
  (
    "Walkin' outside in the dark too?{TAG:0e000a00000002001e00}\n{TAG:0e0028001200040000cd0000}Ah,{TAG:0e000a0001000000} who needs sleep,{TAG:0e000a0002000000} {TAG:0e006e0005000000}.",
    "Cháu cũng lang thang ngoài trời giữa đêm hôm khuya khoắt à?{TAG:0e000a00000002001e00}\n{TAG:0e0028001200040000cd0000}Ài dào,{TAG:0e000a0001000000} ngủ nghê làm gì cho mệt xác,{TAG:0e000a0002000000} {TAG:0e006e0005000000}."
  ),
  # 58: KO_FreeD_RumorP_Favorite [107_04]
  (
    "{TAG:0e0028003900040000cd0000}Not a film fan,{TAG:0e000a0002000000} huh?{TAG:0e000a0003000000} Gotcha.{TAG:0e000a0002000000}\nGuess we don't all got hours to\nkill {TAG:0e0028001200040000cd0000}in the dark{TAG:0e000a0002000000} in some theater{TAG:0e000a0001000000}{TAG:0e006e0000000000}",
    "{TAG:0e0028003900040000cd0000}Cháu không khoái xem phim lắm,{TAG:0e000a0002000000} hả?{TAG:0e000a0003000000} Bác hiểu mà.{TAG:0e000a0002000000}\nĐâu phải ai cũng rảnh rỗi ngồi giết thời gian\nhàng tiếng đồng hồ {TAG:0e0028001200040000cd0000}trong rạp chiếu tối om{TAG:0e000a0002000000} đâu chứ{TAG:0e000a0001000000}{TAG:0e006e0000000000}"
  ),
  # 59: KO_GreetV_Field1 [004]
  (
    "{TAG:0e0028002000040000cd0000}Hey there, {TAG:0e006e0003000000}!{TAG:0e000a0002000000}\n{TAG:0e0028003b00040000cd0000}Be careful walkin' in the dark!{TAG:0e000a0f0002000001}",
    "{TAG:0e0028002000040000cd0000}Chào cháu, {TAG:0e006e0003000000}!{TAG:0e000a0002000000}\n{TAG:0e0028003b00040000cd0000}Đi đứng giữa trời tối mịt nhớ cẩn thận đấy nhé!{TAG:0e000a0f0002000001}"
  ),
  # 60: KO_Spot_Cafe_Normal [106]
  (
    "{TAG:0e0028003a00040000cd0000}Y'know, I've been tryin' to cut back\nhow much coffee I drink lately.{TAG:0e000a00000002002800} {TAG:0e0028003100040000cd0000}But\nthen that smell hits me, and{TAG:0e006e0000000000}{TAG:0e0028000100040000cd0000}{TAG:0e00000004000000}It's like the world goes a rich shade\nof brown.{TAG:0e000a0002000000} {TAG:0e0028001a00040000cd0000}Then I come to, and there's\na half-empty mug in front of me!",
    "{TAG:0e0028003a00040000cd0000}Cháu biết không, dạo gần đây bác đã cố kiêng bớt cà phê rồi đấy chứ.{TAG:0e000a00000002002800} {TAG:0e0028003100040000cd0000}Thế nhưng\ncứ hễ ngửi thấy cái mùi hương quyến rũ ấy là{TAG:0e006e0000000000}{TAG:0e0028000100040000cd0000}{TAG:0e00000004000000}Cả thế giới xung quanh bác như ngả sang một màu nâu nồng nàn say đắm.{TAG:0e000a0002000000} {TAG:0e0028001a00040000cd0000}Đến lúc bác hoàn hồn tỉnh lại thì chiếc tách trước mặt đã vơi mất một nửa rồi!"
  ),
  # 61: MAIL_GE_ReSpecial [118]
  (
    "{TAG:0e00320003000000}{TAG:0e006e0003000000}, you're the only\nperson I know who would give\nsomeone a fossil as a prezzie.\nAND THAT IS COOL! If I look at\nit long enough, it kinda feels like\nI'm looking back through time!",
    "{TAG:0e00320003000000}{TAG:0e006e0003000000} ơi, cậu là người duy nhất\nmà tớ biết lại chọn hóa thạch làm quà tặng đấy.\nVÀ ĐIỀU ĐÓ NGẦU DÃ MAN LUÔN! Càng ngắm nghía\nmón quà này lâu, tớ lại càng có cảm giác như\nmình đang du hành ngược thời gian về tiền sử vậy!"
  ),
  # 62: BO_Conv_FU [007]
  (
    "{TAG:0e0028000300040002cd0000}{TAG:0e000a0002000000}It smelled so good, I don't need to\nlook at it! {TAG:0e0028000200040003cd0000}{TAG:0e000a0002000000}I just need to eat it!{TAG:0e0028000100040003cd0000}",
    "{TAG:0e0028000300040002cd0000}{TAG:0e000a0002000000}Món này thơm nức mũi thế này thì việc gì phải ngắm nghía làm chi nữa! {TAG:0e0028000200040003cd0000}{TAG:0e000a0002000000}Tớ chỉ việc chén một phát hết veo luôn thôi!{TAG:0e0028000100040003cd0000}"
  ),
  # 63: BO_React_Watching_Fish [010]
  (
    "Man, {TAG:0e00320000000400000103cd}Napoleonfish have tiny little\neyes, and big crazy foreheads!{TAG:0e000a0003000000}\nJust look at it! {TAG:0e000a0003000000}So crazy big!",
    "Trời đất ơi, {TAG:0e00320000000400000103cd}cá Napoleon có đôi mắt tí hon\nnhưng cái trán thì to tướng dị thường luôn kìa!{TAG:0e000a0003000000}\nCậu nhìn nó mà xem! {TAG:0e000a0003000000}To khủng khiếp thật đó!"
  ),
  # 64: AN_FreeC_FurnitureN_Genre [039]
  (
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028000b00040000cd0000}Be honest{TAG:0e006e0000000000} Is it weird that I've got\n{TAG:0e00320002000000}{TAG:0e007d00000002000000}?{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028002500040000cd0000}Like, {TAG:0e000a0001000000}sure, I don't use footwear, but\nI still love looking at it.{TAG:0e000a0002000000} Maybe that is\nkinda weird. {TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028003700040000cd0000}But so what?{TAG:0e000a0002000000} I'm weird.",
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028000b00040000cd0000}Nói thật lòng đi{TAG:0e006e0000000000} Em có thấy kỳ quặc không khi chị lại sở hữu\n{TAG:0e00320002000000}{TAG:0e007d00000002000000}?{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028002500040000cd0000}Kiểu như,{TAG:0e000a0001000000} đúng là chị chẳng bao giờ đi giày dép thật, nhưng chị vẫn mê ngắm chúng lắm.{TAG:0e000a0002000000} Có khi thế lại\nhơi kỳ dị thật chăng. {TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028003700040000cd0000}Nhưng mà thì sao chứ?{TAG:0e000a0002000000} Chị vốn dĩ kỳ quặc sẵn rồi mà!"
  ),
  # 65: AN_Quest_CatchFishInsect_Begin [028]
  (
    "I saw a cool bug on a tree stump just\nnow,{TAG:0e000a0002000000} {TAG:0e0028001f00040000cd0000}but I got so excited that\nI chased it off{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e00000004000000}{TAG:0e0028000c00040000cd0000}All I wanted was to look at it!{TAG:0e000a00000002002800} {TAG:0e0028001e00040000cd0000}{TAG:0e000a0002000000}Oh!{TAG:0e000a0002000000}\nMaybe you could help. {TAG:0e000a0002000000}You know\nyour way around a net, right?{TAG:0e00000004000000}{TAG:0e0028002200040000cd0000}If you see a bug on a stump, {TAG:0e000a0002000000}go for\nit! {TAG:0e000a0002000000}{TAG:0e0028002900040000cd0000}Any ol' bug will do, so long as\nyou see it hangin' out on a stump!",
    "Chị vừa mới thấy một chú bọ trông hay ho dã man trên gốc cây xong,{TAG:0e000a0002000000} {TAG:0e0028001f00040000cd0000}nhưng hí hửng quá thế là\nchị lỡ tay làm nó sợ bay mất tiêu{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e00000004000000}{TAG:0e0028000c00040000cd0000}Người ta chỉ muốn ngắm nghía nó tí thôi mà!{TAG:0e000a00000002002800} {TAG:0e0028001e00040000cd0000}{TAG:0e000a0002000000}Á!{TAG:0e000a0002000000}\nHay là em giúp chị một tay đi. {TAG:0e000a0002000000}Tài vung vợt bắt bọ của em thì đỉnh khỏi bàn rồi, đúng không nào?{TAG:0e00000004000000}{TAG:0e0028002200040000cd0000}Nếu thấy con bọ nào đậu trên gốc cây, {TAG:0e000a0002000000}thì chộp ngay lấy\nnó nhé! {TAG:0e000a0002000000}{TAG:0e0028002900040000cd0000}Bọ nào cũng được tuốt, miễn là em thấy nó đang bám trên gốc cây là ô kê la liền!"
  ),
  # 66: OT_FreeC_FurnitureN_Genre [035]
  (
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}My {TAG:0e007d00000002000000}{TAG:0e006e0000000000}\nwhen I look at it,{TAG:0e000a0001000000}{TAG:0e0028000c00040000cd0000} it brings back\nso many memories{TAG:0e006e0000000000}\n{TAG:0e0028000500040000cd0000}I should probably get rid of it,{TAG:0e000a0001000000} but I\ncan't bear the thought of not seeing\nit around{TAG:0e006e0000000000}{TAG:0e000a0001000000} {TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028000600040000cd0000}Terribly silly,{TAG:0e000a0001000000} I know.",
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}Món đồ {TAG:0e007d00000002000000} của tôi này{TAG:0e006e0000000000}\nmỗi khi ngắm nhìn nó,{TAG:0e000a0001000000}{TAG:0e0028000c00040000cd0000} bao nhiêu ký ức xưa cũ lại ùa về{TAG:0e006e0000000000}\n{TAG:0e0028000500040000cd0000}Đáng lẽ tôi nên dứt khoát bỏ nó đi,{TAG:0e000a0001000000} thế nhưng tôi lại chẳng đành lòng khi nghĩ đến cảnh không còn được nhìn thấy nó bên mình nữa{TAG:0e006e0000000000}{TAG:0e000a0001000000} {TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028000600040000cd0000}Tôi biết là nghe có vẻ ngớ ngẩn ghê gớm,{TAG:0e000a0001000000} đúng không?"
  ),
  # 67: OT_FreeD_RumorP_Action [117]
  (
    "{TAG:0e0028000b00040000cd0000}I heard you had a rough time of it\nyesterday{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028001200040000cd0000}what with one tool after\nanother breaking.\n{TAG:0e0028000200040000cd0000}But look on the bright\nside, {TAG:0e006e0006000000}!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}With each tool you broke,{TAG:0e000a00000002000d00} you made\n{TAG:0e006e0008000000}{TAG:0e000a0002000000} {TAG:0e0028001800040000cd0000}a more fabulous\nplace to live.",
    "{TAG:0e0028000b00040000cd0000}Tôi nghe nói hôm qua cậu đã có một ngày khá chật vật đấy nhỉ{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028001200040000cd0000}khi mà hết dụng cụ này đến dụng cụ khác cứ lần lượt gãy tan tành.\n{TAG:0e0028000200040000cd0000}Nhưng hãy nhìn vào mặt tích cực đi nào,\n{TAG:0e006e0006000000}!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Với mỗi món dụng cụ mà cậu làm hỏng,{TAG:0e000a00000002000d00} cậu đã góp phần biến\n{TAG:0e006e0008000000}{TAG:0e000a0002000000} {TAG:0e0028001800040000cd0000}thành một nơi đáng sống và lộng lẫy hơn biết bao đấy."
  ),
  # 68: OT_Select_Present [112]
  (
    "{TAG:0e0028000d00040000cd0000}Such an interesting piece{TAG:0e006e0000000000}\n{TAG:0e0028002500040000cd0000}I suppose I should have {TAG:0e000000030002000300}Blathers{TAG:0e00000003000200ffff}\ntake a look at it at some point.",
    "{TAG:0e0028000d00040000cd0000}Một món đồ thật thú vị làm sao{TAG:0e006e0000000000}\n{TAG:0e0028002500040000cd0000}Có lẽ khi nào rảnh tôi nên nhờ {TAG:0e000000030002000300}Blathers{TAG:0e00000003000200ffff}\nghé mắt giám định qua một chút xem sao."
  ),
  # 69: OT_FacilityEvent_School [107_01]
  (
    "If it grows beautifully,{TAG:0e0028000700040000cd0000} I hope you'll\nthink of me whenever you look at\nit, {TAG:0e006e0006000000}!\n{TAG:0e0028001200040000cd0000}If it becomes withered and sad, I\nhope you'll think of someone else.",
    "Nếu cái cây này đơm hoa nở nhành xinh đẹp,{TAG:0e0028000700040000cd0000} tôi hy vọng mỗi khi ngắm nhìn nó,\ncậu sẽ nhớ đến tôi nhé, {TAG:0e006e0006000000}!\n{TAG:0e0028001200040000cd0000}Còn nếu chẳng may nó héo úa ủ rũ, thì xin cậu hãy nghĩ đến ai đó khác giùm tôi nha."
  ),
  # 70: OT_React_Watching_Art [009]
  (
    "{TAG:0e0028002900040000cd0000}It's extraordinary how much beauty\nand sorrow has been captured by\nthis one painting.\n{TAG:0e0028003400040000cd0000}My goodness, but I do feel awash in\nemotions each time I look at it,\n{TAG:0e006e0006000000}.",
    "{TAG:0e0028002900040000cd0000}Thật phi thường khi biết bao vẻ đẹp kiêu sa và nỗi u sầu lại cùng được gói gọn trong bức tranh này.\n{TAG:0e0028003400040000cd0000}Trời ơi, mỗi lần chiêm ngưỡng kiệt tác này lòng tôi lại trào dâng muôn vàn cảm xúc,\n{TAG:0e006e0006000000}."
  ),
  # 71: ZK_FreeB_ItemP [019]
  (
    "{TAG:0e0028002000040000cd0000}Is that a pinwheel you've got there?{TAG:0e000a0002000000}\nIt's such a simple toy{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028003b00040000cd0000}and yet so\ncaptivating, {TAG:0e006e0005000000}{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Ugh, I've got to stop looking at it.{TAG:0e000a00000002002800}{TAG:0e0028001200040000cd0000}\nI'll get hypnotized and buy {TAG:0e00320002000000}\n{TAG:0e0087000500020000cd} online.{TAG:0e000a0002000000} Again.",
    "{TAG:0e0028002000040000cd0000}Món cậu đang cầm trên tay là chiếc chong chóng đấy à?{TAG:0e000a0002000000}\nMột món đồ chơi thoạt nhìn đơn sơ{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028003b00040000cd0000} nhưng lại cuốn hút\nđến kỳ lạ luôn đấy, {TAG:0e006e0005000000}{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Ái chà chà, tôi phải dứt mắt ra thôi.{TAG:0e000a00000002002800}{TAG:0e0028001200040000cd0000}\nKẻo lại bị thôi miên rồi lên mạng chốt đơn {TAG:0e00320002000000}\n{TAG:0e0087000500020000cd} mất.{TAG:0e000a0002000000} Lại một lần nữa cho xem."
  ),
  # 72: ZK_ApproachF_First [006_01]
  (
    "{TAG:0e0028000700040000cd0000}{TAG:0e00320003000000}{TAG:0e00320002000000}{TAG:0e007d00000002000000}!\n{TAG:0e000a0002000000}Voila!{TAG:0e000a00000002002800}{TAG:0e0028003500040000cd0000} I hope you know how hard it is\nto acquire this kind of thing.\n{TAG:0e0028000000040000cd0000}Put it anywhere you want!{TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000} By a tree,\nin your house, on a hill{TAG:0e006e0000000000}{TAG:0e0028001800040000cd0000} Anywhere!{TAG:0e00000004000000}{TAG:0e0028003200040000cd0000}As long as you look at it every day\nand think of me,{TAG:0e000a0002000000} I'll be happy.",
    "{TAG:0e0028000700040000cd0000}{TAG:0e00320003000000}{TAG:0e00320002000000}{TAG:0e007d00000002000000} đây!\n{TAG:0e000a0002000000}Tuyệt phẩm chưa nào!{TAG:0e000a00000002002800}{TAG:0e0028003500040000cd0000} Cậu cũng biết để săn được món đồ đẳng cấp cỡ này trầy trật lắm chứ chẳng đùa đâu.\n{TAG:0e0028000000040000cd0000}Cứ đặt nó ở bất kỳ đâu cậu thích nhé!{TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000} Cạnh gốc cây, trong nhà, trên sườn đồi{TAG:0e006e0000000000}{TAG:0e0028001800040000cd0000} Bất cứ xó xỉnh nào!{TAG:0e00000004000000}{TAG:0e0028003200040000cd0000}Miễn sao ngày nào cậu cũng ngắm nghía nó và nhớ tới tôi là được rồi,{TAG:0e000a0002000000} thế là tôi mãn nguyện lắm rồi."
  ),
  # 73: ZK_React_GEvent_Christmas [001_02]
  (
    "{TAG:0e0028003400040000cd0000}Normally I get really excited about\nthings before I get them{TAG:0e006e0000000000}then I end\nup disappointed after I get them.{TAG:0e00000004000000}{TAG:0e0028002000040000cd0000}But that gift you delivered to me\nyesterday?{TAG:0e000a00000002002800} {TAG:0e0028000300040000cd0000}I'm still alllll about it.{TAG:0e000a0002000000}\nI can't stop looking at it!",
    "{TAG:0e0028003400040000cd0000}Bình thường trước khi có được món gì tôi hay hào hứng phát cuồng lên{TAG:0e006e0000000000} rồi nhận về tay xong lại thấy thất vọng tràn trề.{TAG:0e00000004000000}{TAG:0e0028002000040000cd0000}Nhưng món quà hôm qua cậu mang tặng tôi ấy hả?{TAG:0e000a00000002002800} {TAG:0e0028000300040000cd0000}Tới tận giờ tôi vẫn mê mẩn dã man luôn nè.{TAG:0e000a0002000000}\nCứ ngắm nghía mãi không dứt ra nổi đây!"
  ),
  # 74: HA_FreeC_FurnitureP_Genre [034]
  (
    "{TAG:0e0028003200040000cd0000}Whoa! You seriously put up a poster\nof me, {TAG:0e006e0005000000}?{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}I hope that every time you look at it,\nyou hear me yell,{TAG:0e000a0002000000} {TAG:0e0028002800040000cd0000}{TAG:0e000a0002000000}\"One more set!{TAG:0e000a0002000000} You\ngot this!\"{TAG:0e000a00000002002800} {TAG:0e0028002500040000cd0000}'Cause that's what I'd say.",
    "{TAG:0e0028003200040000cd0000}U oa! Cậu thực sự treo cả tấm áp phích của tớ lên tường luôn hả, {TAG:0e006e0005000000}?{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Tớ hy vọng mỗi lần ngắm nhìn nó, cậu sẽ nghe thấy tiếng tớ hét thật to bên tai,{TAG:0e000a0002000000} {TAG:0e0028002800040000cd0000}{TAG:0e000a0002000000}\"Thêm một hiệp nữa nào!{TAG:0e000a0002000000} Cố lên, làm được mà!\"{TAG:0e000a00000002002800} {TAG:0e0028002500040000cd0000}Vì chắc chắn tớ sẽ cổ vũ cậu y chang vậy đó!"
  ),
  # 75: HA_GEvent_Harvest [004_03]
  (
    "{TAG:0e0028003b00040000cd0000}All the food looks AMAZING!{TAG:0e000a0002000000} Just\nlooking at it is making my eyes bulge\nmore than my biceps, {TAG:0e006e0005000000}!",
    "{TAG:0e0028003b00040000cd0000}Món nào trông cũng NGON ĐỈNH CHÓP luôn!{TAG:0e000a0002000000} Mới chỉ ngắm nghía thôi mà mắt tớ đã trố to còn hơn cả múi cơ bắp tay rồi nè, {TAG:0e006e0005000000}!"
  )
]

def validate():
    with open("tools/milestone5_targets.json") as f:
        targets = json.load(f)
    
    assert len(tests) == 25, f"Expected 25 tests, got {len(tests)}"
    rems = {}
    for i, (orig, trans) in enumerate(tests):
        target_idx = 50 + i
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
    print("\nALL 25 items in Part 3 PASSED tag validation!")
    return rems

if __name__ == "__main__":
    validate()
