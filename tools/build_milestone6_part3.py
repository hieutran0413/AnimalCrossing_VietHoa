import json
import re

tag_re = re.compile(r"\{TAG:[^}]+\}")

tests = [
  # 51: MAIL_KO_ReLong [102]
  (
    "So I just finished readin' that book\nyou wrote. Seriously, it's nice to\nhave someone send me a note\nthat actually means somethin'.\nThanks for makin' an effort, kiddo.\nHere's somethin' in return. Enjoy!",
    "Lão vừa đọc xong cả 'cuốn sách' mà nhóc cất công viết cho lão đấy. Nói thật lòng, thật ấm lòng khi nhận được một lá thư chan chứa bao tâm tình thực sự như vậy. Cảm ơn nhóc đã bỏ nhiều tâm huyết nhé, nhóc con. Có chút quà mọn gửi tặng lại nhóc đây. Chúc nhóc thích nó!"
  ),
  # 52: MAIL_KO_ReLong [104]
  (
    "I read every single word in your\nlong letter, and appreciated all of\nit, even the spaces! Writin' letters\nis a bit of a lost art these days,\nso I really hope you stick with it!\nIt sure meant a lot to me, kiddo.",
    "Lão đã đọc từng câu từng chữ trong bức thư dài dằng dặc của nhóc, và lão trân quý từng nét chữ một, ngay cả những khoảng ngắt dòng! Viết thư tay thời nay quả là một nét đẹp dần mai một, nên lão thực lòng mong nhóc cứ tiếp tục phát huy nhé! Bức thư này mang lại nhiều cảm xúc ý nghĩa cho lão lắm đấy, nhóc con."
  ),
  # 53: MAIL_KO_FortuneFriendship [101]
  (
    "I'm sorry if I caught you by surprise\nearlier. Here's the doodad I was\ntrying to give you. Call it a little\nthank-you for always lookin' out\nfor me, kiddo. It means a lot.",
    "Lão xin lỗi nếu lúc nãy có làm nhóc bị bất ngờ giật mình nhé. Đây là món đồ mà lão cứ định tặng nhóc mãi. Cứ xem như chút lòng thành cảm ơn nhóc vì đã luôn quan tâm săn sóc đến lão già này, nhóc con ạ. Lão quý tấm lòng của nhóc lắm."
  ),
  # 54: MAIL_KO_ReSpecial [120]
  (
    "Truth be told, I already had one of\nthose fancy wall-hangin' thingies\nthat you sent me. But this one is\nnewer than the old one, so up it\nwent! Now, go ahead and hang this\non YOUR wall...if that makes sense.",
    "Nói thật lòng thì, lão đã có sẵn một cái đồ treo tường kiểu cách y hệt cái nhóc gửi tặng rồi. Nhưng cái này trông mới toanh hơn cái cũ của lão, nên lão đã treo phắt nó lên tường rồi! Giờ thì, nhóc cứ cầm lấy món này mà treo lên tường nhà BẠN nhé... nếu thấy hợp lý và vừa mắt."
  ),
  # 55: BO_FreeB_Furniture_Genre [029]
  (
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028000200040000cd0000}Was someone playing outside with\ntheir {TAG:0e007d00000002000000}?{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028002500040000cd0000}I don't blame 'em. {TAG:0e000a0002000000}{TAG:0e0028000600040000cd0000}This stuff is way\nmore fun outside where there's\nplenty of room!{TAG:0e00000004000000}{TAG:0e0028003400040000cd0000}Every time folks invite me to play\noutside though{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028000c00040000cd0000}outside's so big,\nI never know where they mean!",
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028000200040000cd0000}Có ai đó vừa đem món {TAG:0e007d00000002000000}\nra ngoài chơi đấy à?{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028002500040000cd0000}Tớ cũng chẳng trách họ đâu. {TAG:0e000a0002000000}{TAG:0e0028000600040000cd0000}Mấy thứ này đem ra ngoài trời chơi vui hơn hẳn vì tha hồ có nhiều không gian rộng rãi!{TAG:0e00000004000000}{TAG:0e0028003400040000cd0000}Nhưng mỗi lần có ai rủ tớ ra ngoài chơi{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028000c00040000cd0000}thì bên ngoài rộng mênh mông quá, tớ chẳng biết người ta bảo ra chỗ nào luôn!"
  ),
  # 56: BO_FreeA_Always [031_02]
  (
    '{TAG:0e0028002900040000cd0000}There\'s a weird rumor goin\' around{TAG:0e006e0000000000}{TAG:0e000a00000002002800}\nSome folks? {TAG:0e000a0002000000}They\'re saying none of\nthis is real.{TAG:0e000a00000002005000} {TAG:0e0028002700040000cd0000}{TAG:0e0028001b00040001cd0000}{TAG:0e000a0002000000}None of it.{TAG:0e00000004000000}They say the island is just a game.{TAG:0e000a0002000000}\n{TAG:0e0028002600040000cd0000}And everything we say? {TAG:0e000a0002000000}Or do?{TAG:0e000a0002000000}{TAG:0e0028002000040000cd0000}{TAG:0e000a0002000000} It\'s\njust to amuse somebody else!{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}{TAG:0e000a0002000000}And{TAG:0e006e0000000000}{TAG:0e000a0002000000}I dunno. {TAG:0e000a0002000000}{TAG:0e0028002a00040000cd0000}I kinda maybe believe\nit?{TAG:0e000a00000002002800} {TAG:0e0028003900040000cd0000}{TAG:0e000a0002000000}SO many things would make more\nsense, ya know?{TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}{TAG:0e000a0002000000}Have ya ever thought fruit grows way\ntoo fast?{TAG:0e000a0002000000} And ain\'t it weird that trees\nall have three kinds of wood?{TAG:0e00000004000000}{TAG:0e0028003800040000cd0000}And have ya ever noticed there\'s\npretty music everywhere?{TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000} It\'s great,\nbut it\'s weird{TAG:0e006e0000000000}{TAG:0e00000004000000}And does {TAG:0e000000030002000300}Tom Nook{TAG:0e00000003000200ffff} make {TAG:0e0028001a00040000cd0000}{TAG:0e000a0002000000}ANY kind\nof sense to you?!{TAG:0e00000004000000}{TAG:0e0028003500040000cd0000}"Yeah, I\'ll buy your seashells so you\ncan give me back my own money to\npay off a house I\'m selling to you!"{TAG:0e00000004000000}I mean{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028001d00040000cd0000}{TAG:0e000a0002000000}WHAT?{TAG:0e00000004000000}{TAG:0e0028000f00040000cd0000}It\'s all so obvious! {TAG:0e000a0002000000}Our lives are fake!\n{TAG:0e000a0002000000}We all shoulda saw it a loooong time\nago! {TAG:0e000a0002000000}A long old time ago{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}{TAG:0e0028001300040001cd0000}{TAG:0e000a00000002005000}{TAG:0e0028001400040000cd0000}{TAG:0e000a0002000000}A huh huh huh! {TAG:0e0028002600040001cd0000}{TAG:0e000a0002000000}I\'m joking! It\'s a\njoke! Nobody said that!{TAG:0e000a0002000000} You oughta\nsee the look on your face!{TAG:0e00000004000000}{TAG:0e0028000000040001cd0000}{TAG:0e0028002900040000cd0000}I ate six bags of chips last night\nand fell asleep with the TV on{TAG:0e006e0000000000}{TAG:0e000a00000002005000}\n{TAG:0e0028001400040000cd0000}{TAG:0e000a0002000000}I had real weird dreams.',
    '{TAG:0e0028002900040000cd0000}Đang có một lời đồn kỳ quặc lan truyền khắp nơi đấy{TAG:0e006e0000000000}{TAG:0e000a00000002002800}\nVài người á? {TAG:0e000a0002000000}Họ bảo chẳng có điều gì ở đây\nlà có thật cả.{TAG:0e000a00000002005000} {TAG:0e0028002700040000cd0000}{TAG:0e0028001b00040001cd0000}{TAG:0e000a0002000000}Tuyệt nhiên không.{TAG:0e00000004000000}Họ bảo cả hòn đảo này chỉ là một trò chơi thôi.{TAG:0e000a0002000000}\n{TAG:0e0028002600040000cd0000}Và mọi điều chúng mình nói? {TAG:0e000a0002000000}Hay làm?{TAG:0e000a0002000000}{TAG:0e0028002000040000cd0000}{TAG:0e000a0002000000} Đều chỉ\nđể mua vui cho một ai đó thôi!{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}{TAG:0e000a0002000000}Và{TAG:0e006e0000000000}{TAG:0e000a0002000000}tớ chẳng biết nữa. {TAG:0e000a0002000000}{TAG:0e0028002a00040000cd0000}Hình như tớ cũng hơi bị tin\nđiều đó rồi đấy?{TAG:0e000a00000002002800} {TAG:0e0028003900040000cd0000}{TAG:0e000a0002000000}Bởi vì giải thích thế thì QUÁ NHIỀU thứ bỗng trở nên\nhợp lý luôn, cậu thấy không?{TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}{TAG:0e000a0002000000}Cậu có bao giờ thắc mắc trái cây lớn\nnhanh bất thường chưa?{TAG:0e000a0002000000} Rồi chẳng phải kỳ lạ lắm sao khi chặt cây nào cũng chỉ ra đúng ba loại gỗ?{TAG:0e00000004000000}{TAG:0e0028003800040000cd0000}Và cậu có để ý thấy ở đâu cũng có\ntiếng nhạc du dương vang lên không?{TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000} Nghe hay đấy,\nnhưng kỳ lạ hết sức{TAG:0e006e0000000000}{TAG:0e00000004000000}Và cách làm ăn của bác {TAG:0e000000030002000300}Tom Nook{TAG:0e00000003000200ffff} nghe có {TAG:0e0028001a00040000cd0000}{TAG:0e000a0002000000}HỢP LÝ CHÚT NÀO\nvới cậu không cơ chứ?!{TAG:0e00000004000000}{TAG:0e0028003500040000cd0000}"Ừ, ta sẽ mua vỏ sò của cậu để cậu dùng chính tiền của ta trả nợ tiền nhà mà ta bán cho cậu!"{TAG:0e00000004000000}Ý tớ là{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028001d00040000cd0000}{TAG:0e000a0002000000}CÁI QUÁI GÌ VẬY?!{TAG:0e00000004000000}{TAG:0e0028000f00040000cd0000}Mọi thứ rõ rành rành ra đó rồi! {TAG:0e000a0002000000}Cuộc sống của tụi mình chỉ là giả tạo thôi!\n{TAG:0e000a0002000000}Đáng lẽ tụi mình phải nhận ra điều đó từ lâu lắắắm\nrồi mới phải! {TAG:0e000a0002000000}Từ xa xưa lắm rồi{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}{TAG:0e0028001300040001cd0000}{TAG:0e000a00000002005000}{TAG:0e0028001400040000cd0000}{TAG:0e000a0002000000}A ha ha ha! {TAG:0e0028002600040001cd0000}{TAG:0e000a0002000000}Tớ đùa đấy! Đùa thôi mà!\nChẳng ai đồn thế đâu!{TAG:0e000a0002000000} Giá mà cậu nhìn thấy nét mặt ngơ ngác của cậu lúc nãy!{TAG:0e00000004000000}{TAG:0e0028000000040001cd0000}{TAG:0e0028002900040000cd0000}Đêm qua tớ xơi hết sạch sáu gói bim bim khoai tây rồi ngủ quên khi TV vẫn còn bật{TAG:0e006e0000000000}{TAG:0e000a00000002005000}\n{TAG:0e0028001400040000cd0000}{TAG:0e000a0002000000}Nên tớ mơ toàn mấy giấc mơ kỳ quặc thôi.'
  ),
  # 57: BO_GEvent_Halloween [019]
  (
    "{TAG:0e0028003500040000cd0000}Pretty nice of me to give away {TAG:0e000000030002000100}{TAG:0e00320000000400000403cd}candy\n{TAG:0e00000003000200ffff}for free, huh? {TAG:0e000a00000002003200}{TAG:0e0028000700040000cd0000}It's worth it if it means\nwe can both have fun, {TAG:0e006e0006000000}!",
    "{TAG:0e0028003500040000cd0000}Tớ tốt bụng ghê chưa khi phát tặng {TAG:0e000000030002000100}{TAG:0e00320000000400000403cd}kẹo\n{TAG:0e00000003000200ffff}miễn phí luôn đấy nhé? {TAG:0e000a00000002003200}{TAG:0e0028000700040000cd0000}Nhưng hoàn toàn xứng đáng nếu điều đó giúp\ncả hai chúng mình cùng được vui vẻ, {TAG:0e006e0006000000}!"
  ),
  # 58: BO_Conv_BO [202]
  (
    '{TAG:0e0028000300040003cd0000}I think {TAG:0e0028000300040002cd0000}"{TAG:0e006e0005000000}" is real cool.\nIt just makes so much{TAG:0e006e0000000000}{TAG:0e000a0002000000}sense.{TAG:0e00000004000000}{TAG:0e0028000600040002cd0000}{TAG:0e0028000600040003cd0000}A huh huh, I dunno why I never said\nit before! "{TAG:0e00320003000000}{TAG:0e006e0005000000}"! {TAG:0e0028000100040002cd0000}{TAG:0e0028000100040003cd0000}',
    '{TAG:0e0028000300040003cd0000}Tớ thấy câu {TAG:0e0028000300040002cd0000}"{TAG:0e006e0005000000}" nghe đỉnh chóp thật sự luôn á.\nNói ra nghe sao mà vừa vặn{TAG:0e006e0000000000}{TAG:0e000a0002000000}hợp lý ghê.{TAG:0e00000004000000}{TAG:0e0028000600040002cd0000}{TAG:0e0028000600040003cd0000}A ha ha, chẳng hiểu sao trước giờ tớ không nói câu đó nhỉ! "{TAG:0e00320003000000}{TAG:0e006e0005000000}"! {TAG:0e0028000100040002cd0000}{TAG:0e0028000100040003cd0000}'
  ),
  # 59: BO_Quest_VisitN_Trade [108]
  (
    '{TAG:0e0028003700040000cd0000}Awww, OK.{TAG:0e000a00000002002800} If it means thaaat much\nto ya{TAG:0e006e0000000000}',
    '{TAG:0e0028003700040000cd0000}Ôi chao, được rồi mà.{TAG:0e000a00000002002800} Nếu món đó thực sự quan trọng đến nhường ấý\nvới cậu{TAG:0e006e0000000000}'
  ),
  # 60: BO_Spot_WherearenOrder [101]
  (
    'Ya know,{TAG:0e000a0002000000} {TAG:0e0028002500040000cd0000}it means a lot to me that\nyou like {TAG:0e0087000700020000cd} as\nmuch as I do, {TAG:0e0073000100020001cd}.',
    'Cậu biết không,{TAG:0e000a0002000000} {TAG:0e0028002500040000cd0000}tớ vui và cảm kích lắm khi thấy\ncậu cũng mê {TAG:0e0087000700020000cd} nhiều như tớ vậy,\n{TAG:0e0073000100020001cd}.'
  ),
  # 61: BO_React_MoveOut [001]
  (
    "{TAG:0e0028001b00040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0004000000}!{TAG:0e000a00000002002800}\n{TAG:0e0028003400040000cd0000}Hey. I've been waiting for ya!{TAG:0e000a00000002002800}\nI wanted to say goodbye{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}And thanks for the advice when I{TAG:0e000a0001000000}\ncouldn't decide if I wanted to move{TAG:0e000a0001000000}\nor not. {TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000}It meant a lot to me!",
    "{TAG:0e0028001b00040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0004000000}!{TAG:0e000a00000002002800}\n{TAG:0e0028003400040000cd0000}A, tớ đợi cậu mãi đấy!{TAG:0e000a00000002002800}\nTớ muốn nói lời chào tạm biệt với cậu trước khi đi{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Và cảm ơn cậu vì lời khuyên bổ ích lúc tớ{TAG:0e000a0001000000}\nđang phân vân không biết có nên chuyển đi nơi khác{TAG:0e000a0001000000}\nhay không nhé. {TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000}Lời khuyên đó có ý nghĩa quý giá với tớ lắm!"
  ),
  # 62: BO_React_GEvent_Christmas [004_02]
  (
    "{TAG:0e0028002900040000cd0000}I heard if you wanna be real nice to\nSanta, you should eat some cookies\nfor him. So I ate cookies last night.{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}I don't get how that makes any sense\nat all,{TAG:0e000a0001000000} but wasn't gonna turn down\ncookies.{TAG:0e000a0002000000} I just hope he liked it.",
    "{TAG:0e0028002900040000cd0000}Tớ nghe người ta bảo nếu muốn bày tỏ lòng tốt với Ông già Noel, thì tụi mình nên ăn hộ bánh quy giùm ông ấy. Thế là tối qua tớ đã chén sạch đĩa bánh quy.{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Tớ chẳng hiểu việc đó thì hợp lý ở chỗ nào\nluôn á,{TAG:0e000a0001000000} nhưng có bánh quy thì ai mà nỡ từ chối chứ.{TAG:0e000a0002000000} Tớ chỉ mong là ông ấy cũng thấy vui lòng."
  ),
  # 63: BO_Spot_Camp_Invite [101_02]
  (
    "{TAG:0e0028001a00040000cd0000}Whaaa?!{TAG:0e000a00000002002800} I can live here?!{TAG:0e000a0004000000}\n{TAG:0e0028000000040000cd0000}That'd be super cool, but{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028001300040000cd0000}I have bugs back home that are\nwaiting to see me again.\n{TAG:0e0028001f00040000cd0000}I can't just leave them!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Man, thanks for the invite, but I'm\nreal sorry. I gotta head home.{TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000}\nIt means a lot that ya asked.",
    "{TAG:0e0028001a00040000cd0000}Gì cơ?!{TAG:0e000a00000002002800} Tớ có thể chuyển đến đây ở ư?!{TAG:0e000a0004000000}\n{TAG:0e0028000000040000cd0000}Thế thì thích mê ly luôn, nhưng mà{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028001300040000cd0000}ở nhà tớ còn mấy bạn côn trùng\nđang ngóng chờ tớ về nữa.\n{TAG:0e0028001f00040000cd0000}Tớ đâu thể bỏ rơi các bạn ấy được!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Trời ơi, cảm ơn cậu vì lời mời nha, nhưng tớ thực sự xin lỗi nhé. Tớ phải về nhà thôi.{TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000}\nCậu có lòng ngỏ lời rủ tớ là tớ vui và cảm kích lắm rồi."
  ),
  # 64: AN_FreeA_AlwaysB [002_01]
  (
    "{TAG:0e0028002500040000cd0000}One was this old drawing of my mom\nI did for art class, {TAG:0e006e0005000000}.{TAG:0e00000004000000}{TAG:0e0028000500040000cd0000}We'd been fighting, so I made her\nlook SUPER mean.{TAG:0e000a00000002002800} {TAG:0e0028002700040000cd0000}But after we\ncooled off, I tried to change it.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}I thought I could make her look nice\nif I pushed real hard with my crayon,{TAG:0e000a0002000000}\nbut it just made her look{TAG:0e006e0000000000}{TAG:0e000a00000002002800}{TAG:0e0028000e00040000cd0000}weird.",
    "{TAG:0e0028002500040000cd0000}Một bức là bức vẽ mẹ ngày xưa của chị\ntrong giờ mỹ thuật, {TAG:0e006e0005000000}.{TAG:0e00000004000000}{TAG:0e0028000500040000cd0000}Hôm đó hai mẹ con cãi nhau một trận tơi bời, nên chị đã vẽ mẹ trông SIÊU hung dữ đằng đằng sát khí luôn.{TAG:0e000a00000002002800} {TAG:0e0028002700040000cd0000}Nhưng sau khi nguôi giận rồi, chị lại cuống cuồng tìm cách sửa lại.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Chị tưởng tô bút sáp màu thật mạnh tay đè lên thì mẹ sẽ trông hiền dịu trở lại,{TAG:0e000a0002000000}\nai dè chỉ tổ làm gương mặt mẹ trông càng{TAG:0e006e0000000000}{TAG:0e000a00000002002800}{TAG:0e0028000e00040000cd0000}dị hợm hơn thôi."
  ),
  # 65: AN_FreeD_RumorOP_Action [126_02]
  (
    "{TAG:0e0028001200040000cd0000}I saw 'em get unlucky with a wasp.{TAG:0e000a0002000000}\nThe sting looked MEAN too, like the\nwasp had a grudge or something.",
    "{TAG:0e0028001200040000cd0000}Chị thấy người đó dính quả xui xẻo bị ong bắp cày đốt cho một phát.{TAG:0e000a0002000000}\nVết đốt sưng vù trông DỮ DẰN ghê gớm, cứ như thể con ong đó có thù oán truyền kiếp gì với người ta vậy."
  ),
  # 66: AN_FreeA_Week [103_03]
  (
    "{TAG:0e0028003100040000cd0000}When I was a little ankle biter,{TAG:0e000a0002000000}\nWednesdays meant helping Mom clip\ncoupons so we could buy groceries.",
    "{TAG:0e0028003100040000cd0000}Hồi chị còn là đứa con nít ranh lắt choắt,{TAG:0e000a0002000000}\nngày thứ Tư luôn đồng nghĩa với việc ngồi giúp mẹ cắt các mẩu phiếu giảm giá để hai mẹ con đi siêu thị mua thức ăn."
  ),
  # 67: AN_FreeC_FurnitureP_Genre [041]
  (
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028001b00040000cd0000}{TAG:0e000a0002000000}Oh, that's cool!{TAG:0e000a0001000000} I haven't had {TAG:0e00320002000000}\n{TAG:0e007d00000002000000} in years.{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028000d00040000cd0000}{TAG:0e000a0002000000}Wait, didn't I get real sick the last\ntime though?{TAG:0e000a00000002003c00} {TAG:0e0028001200040000cd0000}Well, I guess that just\nmeans more for you, {TAG:0e006e0005000000}!",
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028001b00040000cd0000}{TAG:0e000a0002000000}Ồ, tuyệt quá ta!{TAG:0e000a0001000000} Mấy năm rồi chị chưa được thưởng thức món {TAG:0e00320002000000}\n{TAG:0e007d00000002000000} luôn á.{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028000d00040000cd0000}{TAG:0e000a0002000000}Khoan đã, chẳng phải lần trước ăn xong chị bị đau bụng nằm liệt giường sao?{TAG:0e000a00000002003c00} {TAG:0e0028001200040000cd0000}Thôi thì, chị đoán thế thì phần của nhóc lại càng nhiều hơn chứ sao, {TAG:0e006e0005000000}!"
  ),
  # 68: AN_FreeF_Easter [101]
  (
    "{TAG:0e0028003100040000cd0000}The other day I had this crazy dream\nwhere I was fighting a coconut tree\nwearing pastel tights, {TAG:0e006e0005000000}.{TAG:0e0028000100040000cd0000}{TAG:0e00000004000000}It came at me with a high grab so I\nwent in low, {TAG:0e000a0002000000}hit it with an uppercut{TAG:0e006e0000000000}\n{TAG:0e000a0002000000}{TAG:0e0028002000040000cd0000}and a load of candy eggs spilled out!{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}OK, hitting eggs out of a coconut\ntree doesn't make sense,{TAG:0e000a00000002002800} but it did\nin the dream,{TAG:0e000a0002000000}{TAG:0e0028000700040000cd0000} and it{TAG:0e000a0002000000} was{TAG:0e000a0002000000} AWESOME!",
    "{TAG:0e0028003100040000cd0000}Hôm nọ chị mơ một giấc mơ điên rồ hết sức, chị đi solo tay đôi với một cây dừa mặc quần bó màu pastel nè, {TAG:0e006e0005000000}.{TAG:0e0028000100040000cd0000}{TAG:0e00000004000000}Nó định nhảy vào tóm trên nên chị liền cúi thấp người né đòn, {TAG:0e000a0002000000}rồi tung ngay một cú đấm móc hàm từ dưới lên{TAG:0e006e0000000000}\n{TAG:0e000a0002000000}{TAG:0e0028002000040000cd0000}thế là cả đống kẹo trứng Phục sinh tuôn trào rơi lả tả ra ngoài luôn!{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Biết là đấm cây dừa mà rớt ra trứng thì nghe vô lý hết sức,{TAG:0e000a00000002002800} nhưng trong mơ thì lại cực kỳ thuyết phục,{TAG:0e000a0002000000}{TAG:0e0028000700040000cd0000} và cảm giác{TAG:0e000a0002000000} lúc đó{TAG:0e000a0002000000} ĐÃ CỰC KỲ LUÔN!"
  ),
  # 69: AN_GEvent_BirthdayP_H [032]
  (
    "{TAG:0e0028003600040000cd0000}Pretty cool, huh? {TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000}Everyone pitched\nin to make today extra awesome!{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Anyway, that does it for the main\nevent, {TAG:0e006e0005000000}.{TAG:0e000a00000002002800} {TAG:0e0028000700040000cd0000}Now, all that's\nleft to do is PARTY!",
    "{TAG:0e0028003600040000cd0000}Đỉnh chưa nè? {TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000}Mọi người đều xúm lại chung tay góp sức để ngày hôm nay trở nên tuyệt vời nhất đấy!{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Dù sao thì phần nghi thức chính của bữa tiệc cũng đã xong xuôi rồi, {TAG:0e006e0005000000}.{TAG:0e000a00000002002800} {TAG:0e0028000700040000cd0000}Giờ thì việc duy nhất còn lại là QUẨY TIỆC HẾT MÌNH THÔI NÀO!"
  ),
  # 70: AN_GEvent_ChristmasEve [053_02]
  (
    "{TAG:0e0028001a00040000cd0000}For me?! {TAG:0e000a0003000000}{TAG:0e0028001500040000cd0000}If I didn't know better, I'd\nsay this was a genuine present from\nSanta Claus!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Wild that he's got you runnin' his\nerrands. {TAG:0e000a0003000000}{TAG:0e0028003200040000cd0000}I guess he knew how much\nit'd mean to me, {TAG:0e006e0006000000}!",
    "{TAG:0e0028001a00040000cd0000}Tặng cho chị á?! {TAG:0e000a0003000000}{TAG:0e0028001500040000cd0000}Nếu không tận mắt chứng kiến, chị cứ ngỡ đây là món quà đích thực do chính Ông già Noel gửi gắm cơ đấy!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Thật bất ngờ khi ông ấy lại nhờ nhóc chạy việc đưa quà giùm. {TAG:0e000a0003000000}{TAG:0e0028003200040000cd0000}Chắc hẳn ông ấy biết món quà này sẽ khiến chị xúc động và trân quý biết dường nào, {TAG:0e006e0006000000}!"
  ),
  # 71: AN_GEvent_ChristmasEve [155_01]
  (
    "{TAG:0e0028001d00040000cd0000}Huh?! {TAG:0e000a0002000000}{TAG:0e0028003200040000cd0000}You seriously splashed out on\n{TAG:0e00320002000000}{TAG:0e007d00000002000000}?!{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}I dunno if I'm fancy enough to\nappreciate this the way I'm\nsupposed to{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}But I know you meant a lot by it,\nand that's good enough for me!",
    "{TAG:0e0028001d00040000cd0000}Hả?! {TAG:0e000a0002000000}{TAG:0e0028003200040000cd0000}Nhóc chịu chơi vung tay sắm hẳn món\n{TAG:0e00320002000000}{TAG:0e007d00000002000000} sang xịn này tặng chị đấy ư?!{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Chị chẳng biết người mộc mạc như mình có đủ sành điệu để thưởng thức cho đúng tầm của nó không nữa{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Nhưng chị biết nhóc đã gửi gắm biết bao tâm ý trong món quà này, và thế là quá đủ để chị quý lắm rồi!"
  ),
  # 72: AN_GEvent_ChristmasEve [200_02]
  (
    "Thanks, buddy! {TAG:0e000a00000002001e00}{TAG:0e0028003400040000cd0000}I know it's the thing\nto do on Toy Day, {TAG:0e000a0002000000}but it still means\na lot to me, y'know?{TAG:0e00000004000000}{TAG:0e0028002000040000cd0000}Oh, right! {TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000}I got a little somethin' to\ngive you too. {TAG:0e000a0003000000}{TAG:0e0028002200040000cd0000}Boom! {TAG:0e000a0001000000}Toy Day present!",
    "Cảm ơn nhóc nhé, bạn chí cốt! {TAG:0e000a00000002001e00}{TAG:0e0028003400040000cd0000}Chị biết tặng quà là thông lệ\ntrong Ngày Hội Đồ Chơi, {TAG:0e000a0002000000}nhưng nhận được từ nhóc vẫn khiến chị thấy ấm lòng và trân quý lắm đấy, biết không?{TAG:0e00000004000000}{TAG:0e0028002000040000cd0000}À phải rồi! {TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000}Chị cũng có món quà nho nhỏ này\ngửi tặng lại nhóc nè. {TAG:0e000a0003000000}{TAG:0e0028002200040000cd0000}Bùm! {TAG:0e000a0001000000}Quà Ngày Hội Đồ Chơi đây nhé!"
  ),
  # 73: AN_GEvent_ChristmasEve [201_02]
  (
    "{TAG:0e0028002500040000cd0000}If Toy Day's for spending with your\ncrew, {TAG:0e000a0002000000}it makes you think about who\nthat means for you.{TAG:0e00000004000000}{TAG:0e0028002400040000cd0000}And you? {TAG:0e000a0001000000}You're one of mine for\nsure, {TAG:0e006e0006000000}!",
    "{TAG:0e0028002500040000cd0000}Nếu Ngày Hội Đồ Chơi là dịp để sum vầy bên những chiến hữu thân thiết nhất,{TAG:0e000a0002000000} thì điều đó khiến người ta phải suy ngẫm xem ai thực sự là tri kỷ của mình.{TAG:0e00000004000000}{TAG:0e0028002400040000cd0000}Còn nhóc á? {TAG:0e000a0001000000}Nhóc chắc chắn là người trong hội thân tín của chị rồi, {TAG:0e006e0006000000}!"
  ),
  # 74: AN_ApproachC_Want [202]
  (
    "{TAG:0e0028001a00040000cd0000}Whoa,{TAG:0e000a0002000000} that thing must mean a lot\nto you, {TAG:0e006e0005000000}. {TAG:0e000a00000002002800}{TAG:0e0028003700040000cd0000}Hey,{TAG:0e000a0002000000} forget\nI asked, OK?",
    "{TAG:0e0028001a00040000cd0000}Ôi chao,{TAG:0e000a0002000000} món đồ đó hẳn là mang nhiều kỷ niệm quý giá với nhóc lắm nhỉ, {TAG:0e006e0005000000}. {TAG:0e000a00000002002800}{TAG:0e0028003700040000cd0000}Thôi nè,{TAG:0e000a0002000000} cứ coi như chị chưa từng hỏi nhé, được không?"
  ),
  # 75: AN_ApproachD_Moving [004]
  (
    "{TAG:0e0028001a00040000cd0000}You don't want me to go, huh?{TAG:0e000a00000002002800}\n{TAG:0e0028000600040000cd0000}Thanks! {TAG:0e000a0002000000}That means a lot.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}I've always been kinda impulsive.\nBut maybe you're right.{TAG:0e000a0002000000} Maybe I\nshould chill a little.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Alright, you're stuck with me,\n{TAG:0e006e0005000000}. {TAG:0e000a0002000000}At least for a\nlittle bit longer!",
    "{TAG:0e0028001a00040000cd0000}Nhóc không muốn chị chuyển đi đấy phỏng?{TAG:0e000a00000002002800}\n{TAG:0e0028000600040000cd0000}Cảm ơn nhóc nhé! {TAG:0e000a0002000000}Nghe nhóc nói thế chị cảm kích lắm.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Chị trước giờ tính khí cứ hay bốc đồng bạ đâu làm đấy. Nhưng có khi nhóc nói đúng rồi.{TAG:0e000a0002000000} Có lẽ chị\nnên bình tâm lại một chút.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Được rồi, thế thì nhóc vẫn còn phải chạm mặt chị dài dài rồi,\n{TAG:0e006e0005000000}. {TAG:0e000a0002000000}Ít nhất là thêm một quãng thời gian nữa nhé!"
  )
]

def validate():
    with open("tools/milestone6_targets_verified.json", "r", encoding="utf-8") as f:
        targets = json.load(f)
    
    assert len(tests) == 25
    res = {}
    for i, (src, dst) in enumerate(tests):
        target_idx = i + 50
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
    print("\nALL 25 items in Part 3 PASSED tag validation!")
    return res

if __name__ == "__main__":
    validate()
