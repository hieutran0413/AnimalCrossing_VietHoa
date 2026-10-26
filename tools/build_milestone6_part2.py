import json
import re

tag_re = re.compile(r"\{TAG:[^}]+\}")

tests = [
  # 26: SP_owl_Comment_Fish [Fish_02268]
  (
    "{TAG:0e0028002900040000cd0000}The {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}dab{TAG:0e00000003000200ffff}{TAG:0e000a00000002001e00} is a flatfish that bears some\nresemblance to the olive flounder,{TAG:0e000a0002000000}\nthough their mouths are different.\n{TAG:0e0028001b00040000cd0000}Personally, I am morbidly fascinated\nby each fish's eye placement.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}The {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}dab{TAG:0e00000003000200ffff}{TAG:0e000a00000002001e00}'s eyes are both on its right\nside, {TAG:0e000a0002000000}while the olive flounder's are\non the left.\n{TAG:0e0028000d00040000cd0000}These fish spend lots of time lying on\ntheir sides in the sand, {TAG:0e000a0002000000}so the odd\neye placement makes some sense{TAG:0e006e0000000000}\n{TAG:0e0028000000040000cd0000}But it's—{TAG:0e000a0002000000}{TAG:0e0028002600040000cd0000}how can I put this? {TAG:0e000a0002000000}{TAG:0e0028001c00040000cd0000}Creepy?{TAG:0e000a0002000000}\n{TAG:0e0028002a00040000cd0000}Viscerally disturbing? {TAG:0e000a0002000000}{TAG:0e0028002b00040000cd0000}Profoundly\nupsetting to fans of symmetry?",
    "{TAG:0e0028002900040000cd0000}Loài cá {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}dab{TAG:0e00000003000200ffff}{TAG:0e000a00000002001e00} là một loài cá bơn có vài nét tương đồng\nvới cá bơn vỉ olive,{TAG:0e000a0002000000}\ndẫu khuôn miệng của chúng khá khác biệt.\n{TAG:0e0028001b00040000cd0000}Bản thân tôi luôn thấy bị cuốn hút một cách kỳ quặc\nbởi vị trí đôi mắt của từng loài.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Hai mắt của cá {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}dab{TAG:0e00000003000200ffff}{TAG:0e000a00000002001e00}\nđều nằm dồn sang bên phải,{TAG:0e000a0002000000} trong khi mắt của cá bơn vỉ olive\nlại nằm bên trái.\n{TAG:0e0028000d00040000cd0000}Loài cá này dành phần lớn thời gian nằm nghiêng mình vùi trong cát,{TAG:0e000a0002000000} nên việc mắt mọc kỳ dị\nnhư thế cũng khá là hợp lý{TAG:0e006e0000000000}\n{TAG:0e0028000000040000cd0000}Nhưng trông nó—{TAG:0e000a0002000000}{TAG:0e0028002600040000cd0000}phải diễn tả thế nào nhỉ? {TAG:0e000a0002000000}{TAG:0e0028001c00040000cd0000}Rờn rợn chăng?{TAG:0e000a0002000000}\n{TAG:0e0028002a00040000cd0000}Gây rùng mình bất an? {TAG:0e000a0002000000}{TAG:0e0028002b00040000cd0000}Hay là cực kỳ\nkhó chịu đối với những ai tôn thờ sự đối xứng?"
  ),
  # 27: SP_hgh_00_Peddler [209]
  (
    "{TAG:0e0028002900040000cd0000}Just set it up in whatever spot makes\nsense to you,{TAG:0e000a00000002001e00}{TAG:0e0028000200040000cd0000} and that's where we'll\nhave our shop built!",
    "{TAG:0e0028002900040000cd0000}Bạn cứ cắm lều ở bất cứ vị trí nào thấy\nhợp lý và ưng ý nhất nhé,{TAG:0e000a00000002001e00}{TAG:0e0028000200040000cd0000} rồi tụi mình sẽ\nxây dựng cửa tiệm ngay tại đó luôn!"
  ),
  # 28: SP_tap_CloudIsland [2001]
  (
    "{TAG:0e0028000200040000cd0000}A name!{TAG:0e000a00000002002800} Naturally—a thing cannot\nhave meaning if it lacks a name.{TAG:0e000a0002000000}\n{TAG:0e0028000000040000cd0000}What shall it be called?",
    "{TAG:0e0028000200040000cd0000}Một cái tên!{TAG:0e000a00000002002800} Lẽ dĩ nhiên rồi—vạn vật chẳng thể\ntrọn vẹn ý nghĩa nếu thiếu đi một danh xưng.{TAG:0e000a0002000000}\n{TAG:0e0028000000040000cd0000}Nơi này sẽ được gọi là gì đây?"
  ),
  # 29: SP_rco_Spot_WherearenGarden [109]
  (
    "{TAG:0e0028001d00040000cd0000}Pardon?{TAG:0e000a0002000000} You want me to share my\nvacation home?{TAG:0e000a00000002002800} {TAG:0e0028000d00040000cd0000}Hmm{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}You see, being a company president\nis very stressful.{TAG:0e000a0002000000} I really don't get\nmany opportunities to relax.{TAG:0e00000004000000}{TAG:0e0028000c00040000cd0000}I'm sorry, but I just don't think that's\nwhat a vacation is to me.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Yes, yes. My answer is, um{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028002700040000cd0000}no, no.",
    "{TAG:0e0028001d00040000cd0000}Sao cơ?{TAG:0e000a0002000000} Cậu muốn tôi ở chung nhà nghỉ dưỡng\nvới người khác ư?{TAG:0e000a00000002002800} {TAG:0e0028000d00040000cd0000}Hừm{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Cậu thấy đấy, làm chủ tịch một công ty\náp lực vô cùng.{TAG:0e000a0002000000} Tôi thật sự hiếm khi\ncó được cơ hội thảnh thơi nghỉ ngơi.{TAG:0e00000004000000}{TAG:0e0028000c00040000cd0000}Tôi rất tiếc, nhưng tôi không nghĩ đó là\nđịnh nghĩa một kỳ nghỉ dưỡng đúng nghĩa với tôi.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Đúng vậy, đúng vậy. Câu trả lời của tôi là, ừm{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028002700040000cd0000}không được đâu, không được."
  ),
  # 30: SP_rco_14_CoordinateNpcHouse [1004]
  (
    "{TAG:0e0028000000040000cd0000}What this means for you is that\n{TAG:0e0028002500040000cd0000}whenever you have an idea for\nremodeling a resident's home{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}give those ideas to me here,{TAG:0e000a0002000000} and\nNook Inc. will work with the resident\nto make it all a reality!{TAG:0e00000004000000}{TAG:0e0028003200040000cd0000}Of course, there will be a fee to get\nthe ball rolling,{TAG:0e000a0002000000} but I'll give you some\nmiles for each design we finish.",
    "{TAG:0e0028000000040000cd0000}Điều này đối với cậu có nghĩa là\n{TAG:0e0028002500040000cd0000}bất cứ khi nào cậu nảy ra ý tưởng\ntu sửa nhà ở của một cư dân{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}hãy chia sẻ ý tưởng đó với tôi tại đây,{TAG:0e000a0002000000} và\nNook Inc. sẽ trao đổi cùng cư dân đó\nđể biến dự án thành hiện thực!{TAG:0e00000004000000}{TAG:0e0028003200040000cd0000}Dĩ nhiên, sẽ có một khoản phí ban đầu để khởi động công việc,{TAG:0e000a0002000000} nhưng tôi sẽ thưởng cho cậu một khoản\ndặm Nook cho mỗi bản thiết kế hoàn thiện."
  ),
  # 31: SP_PublicAnnouncement_01_Sza [007_01]
  (
    "{TAG:0e0028001a00040000cd0000}Can you believe it?{TAG:0e000a0002000000}\nToday is the last day of {TAG:0e005a001b000000}!{TAG:0e000a0002000000}\n{TAG:0e0028001000040000cd0000}This year has meant so much to me{TAG:0e006e0000000000}\n{TAG:0e0028002000040000cd0000}Oh my!{TAG:0e000a0003000000}{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}I better change the subject before\nthis microphone gets all soggy.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}In celebration of New Year's Eve,{TAG:0e000a0001000000}\nwe're holding a grand {TAG:0e000000030002000100}Countdown{TAG:0e00000003000200ffff}\nevent in the plaza.\n{TAG:0e0028000200040000cd0000}We'll be selling and giving away\nitems all day long,{TAG:0e000a0001000000} {TAG:0e0028002500040000cd0000}so please stop\nby to participate in the festivities!\n{TAG:0e0028000300040000cd0000}I can't wait to ring in the new year\nwith everyone on this island!",
    "{TAG:0e0028001a00040000cd0000}Mọi người có tin nổi không?{TAG:0e000a0002000000}\nHôm nay đã là ngày cuối cùng của năm {TAG:0e005a001b000000} rồi đấy!{TAG:0e000a0002000000}\n{TAG:0e0028001000040000cd0000}Một năm vừa qua thực sự mang lại quá nhiều kỷ niệm quý giá cho tôi{TAG:0e006e0000000000}\n{TAG:0e0028002000040000cd0000}Ôi chao!{TAG:0e000a0003000000}{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Tôi phải đổi đề tài ngay thôi kẻo nước mắt\nrơi ướt sũng cả micro bây giờ.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Để chào đón đêm Giao Thừa,{TAG:0e000a0001000000}\nchúng tôi sẽ tổ chức một sự kiện {TAG:0e000000030002000100}Đếm Ngược{TAG:0e00000003000200ffff}\nhoành tráng ngay tại quảng trường.\n{TAG:0e0028000200040000cd0000}Chúng tôi sẽ mở bán và phát quà lưu niệm\nsuốt cả ngày,{TAG:0e000a0001000000} {TAG:0e0028002500040000cd0000}vì thế mọi người nhớ ghé qua\nchung vui cùng lễ hội nhé!\n{TAG:0e0028000300040000cd0000}Tôi thực sự rất nóng lòng được cùng tất cả mọi người trên đảo đón chào năm mới!"
  ),
  # 32: SP_szo_Spot_WherearenGarden [011]
  (
    "I have to say{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000} It means a lot that\nyou took the time to get things\njust right.{TAG:0e00000004000000}You have a real knack for customer\nservice! {TAG:0e000a0002000000}{TAG:0e0028000600040000cd0000}It was a joy to watch you\nwork.",
    "Phải nói thật là{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000} Tôi rất trân trọng việc\nbạn đã dành bao tâm huyết chăm chút từng li từng tí\nđến mức hoàn hảo như vậy.{TAG:0e00000004000000}Bạn đúng là có khiếu làm dịch vụ chăm sóc khách hàng bẩm sinh đấy! {TAG:0e000a0002000000}{TAG:0e0028000600040000cd0000}Thật là một niềm vui khi được ngắm nhìn bạn\nsay mê làm việc."
  ),
  # 33: SP_dod_Spot_WherearenGarden [111_02]
  (
    "{TAG:0e0028002e00040000cd0000}This place is so relaxing{TAG:0e006e0000000000}{TAG:0e000a00000002002800} {TAG:0e0028003700040000cd0000}So\nrelaxing that sometimes I can\nnod off without meaning to!",
    "{TAG:0e0028002e00040000cd0000}Nơi này thư giãn thật đấy{TAG:0e006e0000000000}{TAG:0e000a00000002002800} {TAG:0e0028003700040000cd0000}Thư thái\nđến mức đôi khi em có thể\nngủ gật lúc nào chẳng hay luôn!"
  ),
  # 34: SP_doc_Amiibo [302]
  (
    "Squawking in,{TAG:0e000a0001000000} this is {TAG:0e000000030002000300}Wilbur{TAG:0e00000003000200ffff}. {TAG:0e000a0002000000}{TAG:0e0028002600040000cd0000}What\nis your situation? {TAG:0e000a0002000000}Over.{TAG:0e00000004000000}{TAG:0e0028001a00040000cd0000}Say again—you're inviting me to\nstay at a hotel's Victor India Papa\nroom? {TAG:0e000a00000002002800}{TAG:0e0028000400040000cd0000}That sounds incredible!{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}But I have a duty to my passengers\nand to the sky itself.{TAG:0e000a00000002002800}{TAG:0e0028002700040000cd0000} I can't leave my\nVery Important Plane.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}But it means a lot that you thought\nabout me—thank you. {TAG:0e000a0002000000}{TAG:0e002d000300040000cd0000}Captain\n{TAG:0e00320004000000}{TAG:0e0087000400020000cd} out!",
    "Bắt sóng liên lạc,{TAG:0e000a0001000000} đây là {TAG:0e000000030002000300}Wilbur{TAG:0e00000003000200ffff}. {TAG:0e000a0002000000}{TAG:0e0028002600040000cd0000}Tình hình\nbên đó ra sao? {TAG:0e000a0002000000}Hết.{TAG:0e00000004000000}{TAG:0e0028001a00040000cd0000}Nhắc lại xem nào—đồng chí mời tôi đến nghỉ ngơi\ntại căn phòng Victor India Papa của khách sạn ư? {TAG:0e000a00000002002800}{TAG:0e0028000400040000cd0000}Nghe đỉnh thật đấy!{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}Nhưng tôi còn trọng trách với hành khách\nvà với chính bầu trời cao rộng này.{TAG:0e000a00000002002800}{TAG:0e0028002700040000cd0000} Tôi không thể bỏ mặc\nChiếc Phi Cơ Tối Quan Trọng của mình.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Dù vậy tôi rất cảm kích vì đồng chí đã nhớ tới tôi—xin cảm ơn. {TAG:0e000a0002000000}{TAG:0e002d000300040000cd0000}Cơ trưởng\n{TAG:0e00320004000000}{TAG:0e0087000400020000cd} ngắt kết nối!"
  ),
  # 35: SP_CafeAmiibo_hgc_2 [101_03]
  (
    "{TAG:0e0028000b00040000cd0000}I was worried what {TAG:0e000000030002000300}Gracie{TAG:0e00000003000200ffff} would say\nwhen I decided to go by {TAG:0e000000030002000300}Label{TAG:0e00000003000200ffff} and\nnot my designer name, {TAG:0e000000030002000100}Labelle{TAG:0e00000003000200ffff}.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}But she didn't mind at all.{TAG:0e000a0002000000} She was\njust happy for me.{TAG:0e000a0002000000} Her support has\nalways meant a lot.",
    "{TAG:0e0028000b00040000cd0000}Tôi từng lo lắng chẳng biết {TAG:0e000000030002000300}Gracie{TAG:0e00000003000200ffff} sẽ nói gì\nkhi tôi quyết định dùng lại tên {TAG:0e000000030002000300}Label{TAG:0e00000003000200ffff} thay vì\nnghệ danh thiết kế của mình là {TAG:0e000000030002000100}Labelle{TAG:0e00000003000200ffff}.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Thế nhưng chị ấy chẳng hề bận tâm chút nào.{TAG:0e000a0002000000} Chị ấy chỉ\nmừng cho tôi mà thôi.{TAG:0e000a0002000000} Sự ủng hộ của chị ấy\nluôn là nguồn động viên vô giá đối với tôi."
  ),
  # 36: SP_CafeAmiibo_hgc [101_01]
  (
    "{TAG:0e0028003900040000cd0000}I love traveling and seeing all the\nfashions of the world,{TAG:0e000a0002000000} but it's meant\nI can't live with my sisters anymore.",
    "{TAG:0e0028003900040000cd0000}Tôi yêu việc chu du đây đó và chiêm ngưỡng muôn vàn phong cách thời trang trên thế giới,{TAG:0e000a0002000000} nhưng điều đó đồng nghĩa với việc\ntôi không thể sống cạnh hai chị em gái của mình được nữa."
  ),
  # 37: SP_CafeAmiibo_alw [101_04]
  (
    "{TAG:0e0028003100040000cd0000}As much as we enjoy spending time\nat home,{TAG:0e000a0002000000} these little trips mean the\nworld to us!",
    "{TAG:0e0028003100040000cd0000}Dù hai vợ chồng mình rất thích quây quần ở nhà,{TAG:0e000a0002000000} nhưng những chuyến du ngoạn nho nhỏ này lại mang ý nghĩa vô cùng to lớn đối với tụi mình!"
  ),
  # 38: SP_mol_FieldTidying [107]
  (
    "Your call, boss!{TAG:0e000a0002000000} {TAG:0e0028002500040000cd0000}No sense in keepin'\na {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}transceiver{TAG:0e00000003000200ffff} you ain't using.",
    "Tuỳ sếp quyết định đấy, sếp!{TAG:0e000a0002000000} {TAG:0e0028002500040000cd0000}Chẳng việc gì phải giữ khư khư\nmột chiếc {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}bộ đàm{TAG:0e00000003000200ffff} mà sếp chẳng thèm đụng tới làm chi cho chật chỗ."
  ),
  # 39: MAIL_Tkk_BirthdayDemo [Msg_FU_02]
  (
    "Happy birthday to you with all my\nheart! I hope you know how much\nyou mean to everyone here. You've\nbeen like a gift to our community,\nand you bring so much joy into our\nlives every day, just by being you! ",
    "Gửi đến bạn lời chúc mừng sinh nhật từ tận đáy lòng mình! Mình mong bạn biết rằng bạn quan trọng nhường nào đối với tất cả mọi người ở đây. Sự hiện diện của bạn tựa như món quà quý giá cho cộng đồng chúng ta, và bạn mang lại bao niềm vui cho cuộc sống nơi này mỗi ngày, chỉ bằng việc là chính bạn!"
  ),
  # 40: MAIL_Tkk_BirthdayDemo [Msg_OT_02]
  (
    "Happiest of birthdays! Please know\nthat I am going to work hard to\nmake this another wonderful year\nfor you. I do hope you'll continue\nto grace me with your friendship.\nIt means the world to me!",
    "Chúc bạn một ngày sinh nhật ngập tràn hạnh phúc nhất! Hãy nhớ rằng tôi sẽ nỗ lực hết mình để biến năm nay thành một năm tuyệt vời nữa cho bạn. Tôi rất mong bạn sẽ tiếp tục đồng hành và sẻ chia tình bạn quý báu này cùng tôi. Điều đó có ý nghĩa vô giá đối với tôi!"
  ),
  # 41: MAIL_Tkk_BirthdayDemo [Msg_AN_03]
  (
    "I hope this day finds you well on \nyour joyous birthday... No, I can't\ndo all this fancy-talk stuff. So yeah,\nHAPPY B-DAY! Thanks for bein' my\npal. It means a lot. I can't wait to\nsee the mischief we get into next!",
    "Chúc bạn một ngày sinh nhật ngập tràn an vui... Thôi, tôi chẳng thể nào uốn éo mấy câu văn hoa sến súa này được. Tóm lại là, CHÚC MỪNG SINH NHẬT NHÉ! Cảm ơn vì đã là chiến hữu tốt của tôi. Tôi quý bạn lắm. Đang hóng xem tụi mình sắp quậy tưng bừng trò gì tiếp theo đây!"
  ),
  # 42: MAIL_RND_MsgC_FU [202]
  (
    "Do you get nervous writing a note?\nI know it's the thought that counts,\nbut I want the words to count too!",
    "Bạn có thấy hồi hộp mỗi khi đặt bút viết thư không? Mình biết quan trọng nhất là tấm lòng, nhưng mình cũng muốn từng câu từng chữ đều mang trọn vẹn ý nghĩa nữa!"
  ),
  # 43: MAIL_RND_MsgC_AN [201]
  (
    "I'm writing back ASAP to tell you\nhow much it meant to me. Definitely\ndidn't wanna wait to say that.",
    "Tôi viết thư hồi đáp ngay lập tức để nói cho bạn biết rằng tôi cảm kích đến nhường nào. Chắc chắn là tôi chẳng muốn chần chừ thêm giây phút nào để bày tỏ điều đó rồi."
  ),
  # 44: MAIL_RND_MsgB_FU [201]
  (
    "It means a lot that you took time\nand care to pick out such a nice\npresent just for me!",
    "Mình cảm kích vô cùng khi bạn đã dành thời gian và sự chu đáo để chọn một món quà tuyệt vời như vậy dành riêng cho mình!"
  ),
  # 45: MAIL_AN_BirthDayN [102]
  (
    "I'll come out and say it—your gift\nwas so good that I got a little misty\nover it. I must've done something\nright in life to have a friend like\nyou. It means so much to me that\nI got you this in return.",
    "Tôi xin nói thẳng thắn thế này—món quà của bạn tuyệt vời đến mức khiến khóe mắt tôi cay cay. Chắc hẳn kiếp này tôi đã làm được điều gì đó đúng đắn lắm nên mới có được người bạn chí cốt như bạn. Tôi cảm kích vô cùng, nên có chút quà mọn này gửi tặng lại bạn đây."
  ),
  # 46: MAIL_FU_Quest_VisitP [112]
  (
    "I had so much fun visiting you the\nother day! It means a lot that you'd\nopen up your home to me. I picked\nout this little something to thank\nyou for allowing me into your life\nthe way you have. You're the best!",
    "Hôm nọ sang nhà bạn chơi mình vui lắm luôn! Mình cảm kích vô cùng khi bạn đã mở rộng cửa đón tiếp mình nhiệt tình như thế. Mình có chọn một món quà nhỏ này để cảm ơn bạn vì đã đón nhận mình vào cuộc sống của bạn một cách chân thành. Bạn là tuyệt vời nhất!"
  ),
  # 47: MAIL_ZK_ReWinter [105]
  (
    "Hey, I just wanted to write back in\nappreciation for the note you sent\nme. I know it's busy at this time of\nyear, so that's why it means that\nmuch more to send something\npersonal like that. Thank you!",
    "Này bạn, tôi chỉ muốn viết thư hồi đáp để bày tỏ sự trân trọng đối với bức thư bạn gửi cho tôi. Tôi biết khoảng thời gian này trong năm ai nấy đều bận rộn, chính vì thế bức thư tay chan chứa tình cảm cá nhân này lại càng mang ý nghĩa sâu sắc hơn gấp bội. Cảm ơn bạn rất nhiều!"
  ),
  # 48: MAIL_ZK_SendPresent [103]
  (
    "I had a weird dream about you last\nnight, and I wanted to give you\nthis. But now that I'm writing this\nletter, I realize it doesn't make\nsense. Well, here's an umbrella.\n(It made sense in the dream.)",
    "Đêm qua tôi mơ thấy bạn một giấc mơ khá kỳ lạ, nên tôi muốn tặng bạn món đồ này. Nhưng giờ khi ngồi viết bức thư này, tôi mới nhận ra nó chẳng ăn nhập gì với nhau cả. Thôi thì, gửi bạn chiếc ô này nhé.\n(Trong mơ thì trông hợp lý lắm đó nha.)"
  ),
  # 49: MAIL_ZK_ReMoveIn [103]
  (
    "Hey, thanks for sending the gift\nand card. It really means a lot to\na rookie like me. I already feel like\nI belong now, you know? Would you\naccept a small gift in return? Too\nlate—you already did!",
    "Chào bạn, cảm ơn bạn đã gửi thiệp và quà chúc mừng nhé. Một lính mới tò te như tôi thực sự cảm kích vô cùng. Tôi đã có cảm giác mình hòa nhập và thuộc về hòn đảo này rồi đó, bạn biết không? Bạn có sẵn lòng nhận lại một món quà nhỏ đáp lễ chứ? Muộn rồi—vì bạn đã mở gói quà ra rồi mà!"
  ),
  # 50: MAIL_KO_ReBlank [103]
  (
    "That card you sent me recently\nwas blank! You tryin' to gaslight\nme here? Or does it mean anythin'\nthat there ain't a message? Bah!\nYou're makin' my head spin, kiddo.\nLet's try to stick to reality, OK?",
    "Tấm thiệp nhóc gửi cho lão dạo nọ trắng trơn chẳng có lấy một chữ! Nhóc định trêu ngươi lão già này đấy phỏng? Hay việc không viết chữ nào lại ẩn chứa hàm ý sâu xa gì chăng? Xì!\nNhóc làm đầu óc lão quay cuồng cả lên rồi đấy, nhóc con. Bớt đùa dai lại một chút giùm lão đi, được không?"
  )
]

def validate():
    with open("tools/milestone6_targets_verified.json", "r", encoding="utf-8") as f:
        targets = json.load(f)
    
    assert len(tests) == 25
    res = {}
    for i, (src, dst) in enumerate(tests):
        target_idx = i + 25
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
    print("\nALL 25 items in Part 2 PASSED tag validation!")
    return res

if __name__ == "__main__":
    validate()
