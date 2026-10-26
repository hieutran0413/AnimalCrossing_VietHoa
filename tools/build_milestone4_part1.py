import json, re

TAG_REGEX = re.compile(r"\{TAG:[0-9a-fA-F]+\}")

def check_tags(src, dst, lbl, fn):
    s_tags = TAG_REGEX.findall(src)
    d_tags = TAG_REGEX.findall(dst)
    if s_tags != d_tags:
        raise AssertionError(f"Tag mismatch in {fn} [{lbl}]:\nSRC tags: {s_tags}\nDST tags: {d_tags}")

# Load target metadata
with open("tools/milestone4_targets.json") as f:
    targets = json.load(f)

# Dictionary keyed by (file, label)
rems = {}

# 1. TalkSNpc_USen/mnc/SP_mnc_04_WherearenEvent.msbt.json : 051
# Nico: chú vượn con học việc hiền lành, xưng em - gọi anh/chị/mình
# SRC: "{TAG:0e0028002200040000cd0000}Hey, hey there! {TAG:0e000a0002000000}You need a ride\nto {TAG:0e0073000900020000cd}'s, right?{TAG:0e000000030002000300}{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Lottie{TAG:0e00000003000200ffff} caught me up. {TAG:0e000a0002000000}{TAG:0e0028002600040000cd0000}Shall we go\nright now?"
rems[("TalkSNpc_USen/mnc/SP_mnc_04_WherearenEvent.msbt.json", "051")] = (
    "{TAG:0e0028002200040000cd0000}Chào bạn nha! {TAG:0e000a0002000000}Bạn cần đi nhờ thuyền\n"
    "sang bên {TAG:0e0073000900020000cd} đúng không?{TAG:0e000000030002000300}{TAG:0e00000004000000}"
    "{TAG:0e0028000600040000cd0000}Chị Lottie{TAG:0e00000003000200ffff} có dặn trước với em rồi. {TAG:0e000a0002000000}"
    "{TAG:0e0028002600040000cd0000}Tụi mình lên đường\nngay bây giờ luôn nhé?"
)

# 2. TalkSNpc_USen/bey/SP_bey_daily.msbt.json : 252
# C.J. (streamer câu cá, tớ/mình - cậu/bạn)
# SRC: "{TAG:0e0028002400040000cd0000}Yo! {TAG:0e000a0001000000}'Sup? {TAG:0e000a0002000000}You fishin' out here? {TAG:0e000a0001000000}Nyuk!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Pro tip! {TAG:0e000a0002000000}Make friends with a local and\nask 'em about the best fishin' spots.{TAG:0e000a0002000000}\nYou never know what's out there!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}I'm gonna be castin' my show here\nfor a while longer. {TAG:0e000a0002000000}We'll catch up\nnext time I'm on {TAG:0e006e0009000000}!"
rems[("TalkSNpc_USen/bey/SP_bey_daily.msbt.json", "252")] = (
    "{TAG:0e0028002400040000cd0000}Yo! {TAG:0e000a0001000000}Sao rồi bạn hiền? {TAG:0e000a0002000000}Cậu cũng đang câu cá ở đây đấy à? {TAG:0e000a0001000000}Nyuk!{TAG:0e00000004000000}"
    "{TAG:0e0028000200040000cd0000}Mẹo của dân chuyên nghiệp này! {TAG:0e000a0002000000}Cứ kết bạn với dân địa phương rồi hỏi họ về mấy điểm câu cá đỉnh nhất xem.{TAG:0e000a0002000000}\n"
    "Biết đâu lại săn được hàng độc đấy!{TAG:0e00000004000000}"
    "{TAG:0e0028002900040000cd0000}Tớ sẽ tiếp tục phát trực tiếp chương trình ở đây thêm một lúc nữa. {TAG:0e000a0002000000}"
    "Hôm nào tớ ghé lại đảo {TAG:0e006e0009000000} thì tụi mình lại hàn huyên tiếp nha!"
)

# 3. TalkSNpc_USen/fsl/SP_fsl_HotelGuest.msbt.json : 001_01
# Phineas (hải cẩu già hiền từ trao huy hiệu, ta - cháu)
# SRC: "{TAG:0e0028000200040000cd0000}What a splendid room!{TAG:0e000a00000002002800}{TAG:0e0028001500040000cd0000} A delightful\ngift, to be sure.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}I'll be able to unwind and relax like\nnever before.{TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000} Thank you for this.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}If you have time later, {TAG:0e0028000200040000cd0000}do drop in for\nsome catching up!"
rems[("TalkSNpc_USen/fsl/SP_fsl_HotelGuest.msbt.json", "001_01")] = (
    "{TAG:0e0028000200040000cd0000}Căn phòng tuyệt vời quá chừng!{TAG:0e000a00000002002800}{TAG:0e0028001500040000cd0000} Quả là một món quà\n"
    "khiến ta vô cùng hài lòng.{TAG:0e00000004000000}"
    "{TAG:0e0028002900040000cd0000}Ta sẽ có thể nghỉ ngơi và thư giãn sảng khoái chưa từng thấy.{TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000} Cảm ơn cháu nhiều nhé.{TAG:0e00000004000000}"
    "{TAG:0e0028000000040000cd0000}Nếu lát nữa có rảnh rỗi, {TAG:0e0028000200040000cd0000}cứ ghé qua phòng ta tâm sự đôi câu nha!"
)

# 4. TalkSNpc_USen/tkk/SP_tkk.msbt.json : 001
# K.K. Slider: nhạc sĩ lãng tử, tôi - bạn / người anh em
# SRC: "Sorry, cool cat, but I'm all jammed\nout.{TAG:0e000a00000002003c00} {TAG:0e002d000500040000cd0000}Swing by again sometime if you\nwant to catch the gig, dig?"
rems[("TalkSNpc_USen/tkk/SP_tkk.msbt.json", "001")] = (
    "Thứ lỗi nhé, người anh em sành điệu, nhưng tôi vừa chơi hết các bản nhạc rồi.{TAG:0e000a00000002003c00} "
    "{TAG:0e002d000500040000cd0000}Lúc nào rảnh cứ ghé lại đây nếu muốn thưởng thức buổi diễn nhé, hiểu chứ?"
)

# 5. TalkSNpc_USen/rct/SP_rct_Spot_WherearenGarden.msbt.json : 111_04
# Tommy: nhân viên học việc Nook Inc, em - mình, Tom Nook là "bác Nook"
# SRC: "Do you have someone you consider a\nrole model, {TAG:0e0028002600040000cd0000}{TAG:0e006e0001000000}?{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Mine is our company president,\n{TAG:0e000000030002000300}{TAG:0e0028000700040000cd0000}Tom Nook{TAG:0e00000003000200ffff}!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}That said, he's almost larger than\nlife.{TAG:0e000a0002000000}{TAG:0e0028003700040000cd0000} I feel like I'll never catch up to\nhis greatness."
rems[("TalkSNpc_USen/rct/SP_rct_Spot_WherearenGarden.msbt.json", "111_04")] = (
    "Mình có ai đó mà mình coi là tấm gương mẫu mực không, {TAG:0e0028002600040000cd0000}{TAG:0e006e0001000000}?{TAG:0e00000004000000}"
    "{TAG:0e0028000000040000cd0000}Tấm gương của em chính là chủ tịch công ty tụi em,\n{TAG:0e000000030002000300}{TAG:0e0028000700040000cd0000}bác Tom Nook{TAG:0e00000003000200ffff}!{TAG:0e00000004000000}"
    "{TAG:0e0028000000040000cd0000}Nói vậy chứ, tầm vóc của bác ấy vĩ đại vô cùng.{TAG:0e000a0002000000}"
    "{TAG:0e0028003700040000cd0000} Em thấy như mình sẽ chẳng bao giờ theo kịp sự vĩ đại của bác ấy."
)

# 6. TalkSNpc_USen/otg/SP_otg_HotelGuest.msbt.json : 201_05
# Pelly/Phyllis: tôi - bạn
# SRC: "I have a lot of {TAG:0e0028002500040000cd0000}acquaintances\non {TAG:0e006e0008000000}.{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}I'll have to make the rounds and say\nhi to everyone while I'm out seeing\nthe sights.{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}I wonder how {TAG:0e000000030002000300}Isabelle{TAG:0e00000003000200ffff}'s doing{TAG:0e006e0000000000} I'd\nlove to catch up with her. {TAG:0e000a00000002002800}{TAG:0e0028000700040000cd0000}That girl\ncan chat!"
rems[("TalkSNpc_USen/otg/SP_otg_HotelGuest.msbt.json", "201_05")] = (
    "Tôi có rất nhiều {TAG:0e0028002500040000cd0000}người quen cũ\ntrên đảo {TAG:0e006e0008000000}.{TAG:0e00000004000000}"
    "{TAG:0e0028000600040000cd0000}Trong lúc đi dạo ngắm cảnh, chắc tôi phải ghé qua chào hỏi từng người một mới được.{TAG:0e00000004000000}"
    "{TAG:0e0028003100040000cd0000}Không biết {TAG:0e000000030002000300}Isabelle{TAG:0e00000003000200ffff} dạo này thế nào rồi nhỉ{TAG:0e006e0000000000} Tôi rất muốn ghé thăm để hàn huyên tâm sự với cô bé. {TAG:0e000a00000002002800}"
    "{TAG:0e0028000700040000cd0000}Cô bé ấy mà buôn chuyện thì mê ly luôn!"
)

# 7. TalkSNpc_USen/Event/SP_Ceremony.msbt.json : 232
# Isabelle: lễ tân thị trấn, mình/em - bạn/mọi người
# SRC: "{TAG:0e0028000600040000cd0000}I'm so glad for this opportunity to\nsay thanks to {TAG:0e006e0008000000}!{TAG:0e000a00000002001e00}\n{TAG:0e0028000000040000cd0000}Like {TAG:0e000000030002000300}Mr. Nook{TAG:0e00000003000200ffff} said, {TAG:0e000a0002000000}{TAG:0e0028002400040000cd0000}I'm {TAG:0e000000030002000300}Isabelle{TAG:0e00000003000200ffff}!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}I haven't been on the island long, so{TAG:0e000a0002000000}\n{TAG:0e0028002700040000cd0000}I have a ways to go until I'm fully up\nto speed, but{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}You can bet your bottom Bell that I'll\nhelp in any way I can!{TAG:0e000a00000002001e00}{TAG:0e0028000700040000cd0000} If you need\nanything, come see me!"
rems[("TalkSNpc_USen/Event/SP_Ceremony.msbt.json", "232")] = (
    "{TAG:0e0028000600040000cd0000}Mình rất vui khi có cơ hội được gửi lời cảm ơn chân thành đến mọi người trên đảo {TAG:0e006e0008000000}!{TAG:0e000a00000002001e00}\n"
    "{TAG:0e0028000000040000cd0000}Đúng như {TAG:0e000000030002000300}ông Nook{TAG:0e00000003000200ffff} vừa giới thiệu, {TAG:0e000a0002000000}{TAG:0e0028002400040000cd0000}mình là {TAG:0e000000030002000300}Isabelle{TAG:0e00000003000200ffff}!{TAG:0e00000004000000}"
    "{TAG:0e0028000000040000cd0000}Mình mới chuyển đến đảo chưa lâu, nên{TAG:0e000a0002000000}\n"
    "{TAG:0e0028002700040000cd0000}vẫn còn phải học hỏi rất nhiều để nắm bắt công việc thật trôi chảy, nhưng{TAG:0e006e0000000000}{TAG:0e00000004000000}"
    "{TAG:0e0028002500040000cd0000}mọi người cứ yên tâm tuyệt đối là mình sẽ dốc hết sức mình để hỗ trợ bà con nha!{TAG:0e000a00000002001e00}"
    "{TAG:0e0028000700040000cd0000} Nếu cần bất cứ điều gì, xin cứ ghé tìm mình nhé!"
)

# 8. TalkNNpc_USen/B1_Bo/Quest/BO_Quest_CatchFishInsect_Begin.msbt.json : 032
# BO: Lazy (tớ - cậu)
# SRC: "The sea breeze makes me EXTRA\nchill. {TAG:0e0028003100040000cd0000}{TAG:0e000a0002000000}Puts me in a total daze{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Once I'm all zoned out, I can't catch\nany fish at all.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}So could you catch {TAG:0e0028002400040000cd0000}one for me?{TAG:0e000a00000002002800}\n{TAG:0e0028000700040000cd0000}Any fish from the ocean is cool.{TAG:0e000a0001000000}{TAG:0e0028000600040000cd0000}"
rems[("TalkNNpc_USen/B1_Bo/Quest/BO_Quest_CatchFishInsect_Begin.msbt.json", "032")] = (
    "Gió biển làm tớ cảm thấy CỰC KỲ\nthư thái luôn. {TAG:0e0028003100040000cd0000}{TAG:0e000a0002000000}Cứ như ru tớ vào cõi mơ màng ấy{TAG:0e006e0000000000}{TAG:0e00000004000000}"
    "{TAG:0e0028002700040000cd0000}Mà một khi đầu óc lơ đễnh thế này thì tớ chẳng câu nổi con cá nào đâu.{TAG:0e00000004000000}"
    "{TAG:0e0028000000040000cd0000}Nên cậu có thể câu hộ tớ {TAG:0e0028002400040000cd0000}một con được không?{TAG:0e000a00000002002800}\n"
    "{TAG:0e0028000700040000cd0000}Cá biển nào cũng được hết á.{TAG:0e000a0001000000}{TAG:0e0028000600040000cd0000}"
)

# 9. TalkNNpc_USen/B1_Bo/HotelGuest/BO_HotelGuest_NoRoom.msbt.json : 042_01
# BO: Lazy (tớ - cậu)
# SRC: "{TAG:0e0028000d00040000cd0000}Oh, hold on{TAG:0e006e0000000000}aren't you waiting on\nsomeone else to hang out with?{TAG:0e00000004000000}{TAG:0e0028002400040000cd0000}That's no problemo!{TAG:0e000a0002000000} Don't wanna\nderail your plans.{TAG:0e000a0002000000} {TAG:0e0028002500040000cd0000}We can catch up\nlater if ya find some time."
rems[("TalkNNpc_USen/B1_Bo/HotelGuest/BO_HotelGuest_NoRoom.msbt.json", "042_01")] = (
    "{TAG:0e0028000d00040000cd0000}Ơ khoan đã{TAG:0e006e0000000000} không phải cậu đang đợi bạn khác tới đi chơi cùng đấy chứ?{TAG:0e00000004000000}"
    "{TAG:0e0028002400040000cd0000}Chuyện nhỏ nha!{TAG:0e000a0002000000} Tớ không muốn làm lỡ kế hoạch của cậu đâu.{TAG:0e000a0002000000} "
    "{TAG:0e0028002500040000cd0000}Lúc nào rảnh rỗi thì tụi mình hàn huyên sau cũng được mà."
)

# 10. TalkNNpc_USen/G4_An/Free/AN_FreeC_FurnitureP_Theme.msbt.json : 999_03
# AN: Sisterly (chị - em/cậu)
# SRC: "{TAG:0e0028000200040000cd0000}Check this place out!{TAG:0e000a0002000000} What can I say.{TAG:0e000a0001000000}\nI'm impressed!{TAG:0e000a0002000000} {TAG:0e0028002500040000cd0000}You really know how\nto decorate, {TAG:0e006e0005000000}!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Alright, clearly I've got a lot of\ncatching up to do{TAG:0e000a0002000000}. {TAG:0e0028003200040000cd0000}Like{TAG:0e006e0000000000}{TAG:0e000a0002000000}A{TAG:0e000a0002000000} L{TAG:0e000a0001000000}O{TAG:0e000a0001000000}T."
rems[("TalkNNpc_USen/G4_An/Free/AN_FreeC_FurnitureP_Theme.msbt.json", "999_03")] = (
    "{TAG:0e0028000200040000cd0000}Ngắm chỗ này mà xem!{TAG:0e000a0002000000} Chị chỉ biết thốt lên là{TAG:0e000a0001000000}\n"
    "quá choáng ngợp!{TAG:0e000a0002000000} {TAG:0e0028002500040000cd0000}Cậu quả thật có mắt thẩm mỹ trang trí đấy, {TAG:0e006e0005000000}!{TAG:0e00000004000000}"
    "{TAG:0e0028000000040000cd0000}Được rồi, rõ ràng là chị còn phải học hỏi cậu dài dài đấy{TAG:0e000a0002000000}. "
    "{TAG:0e0028003200040000cd0000}Ý là{TAG:0e006e0000000000}{TAG:0e000a0002000000} R{TAG:0e000a0002000000}Ấ{TAG:0e000a0001000000}T{TAG:0e000a0001000000} NHIỀU luôn á."
)

# 11. TalkNNpc_USen/G4_An/GEvent/AN_GEvent_CatchInsectFes.msbt.json : 013
# AN: Sisterly (chị - em/cậu)
# SRC: "{TAG:0e0028003100040000cd0000}Just when you think you can't catch\nanother bug{TAG:0e006e0000000000}{TAG:0e000a0002000000}you gotta dig deep and\nwill yourself to keep going! {TAG:0e000a0002000000}{TAG:0e0028003600040000cd0000}YEAH!"
rems[("TalkNNpc_USen/G4_An/GEvent/AN_GEvent_CatchInsectFes.msbt.json", "013")] = (
    "{TAG:0e0028003100040000cd0000}Ngay lúc cậu nghĩ mình chẳng thể bắt thêm nổi một con bọ nào nữa{TAG:0e006e0000000000}{TAG:0e000a0002000000}"
    "chính là lúc cậu phải bứt phá và thúc ép bản thân tiến lên! {TAG:0e000a0002000000}{TAG:0e0028003600040000cd0000}TUYỆT VỜI!"
)

# 12. TalkNNpc_USen/G4_An/Conv/AN_Conv_KO.msbt.json : 008
# AN to KO: Chị nói với ông già Cranky KO
# SRC: "{TAG:0e0014000300020007cd}{TAG:0e0028001400040000cd0000}{TAG:0e0028003b00040002cd0000}GAAAA HA HA HA!{TAG:0e000a0002000000} I knew it!{TAG:0e000a0002000000} That\ndoom glare of yours has finally\ncaught up to you!{TAG:0e0028000100040000cd0000}"
rems[("TalkNNpc_USen/G4_An/Conv/AN_Conv_KO.msbt.json", "008")] = (
    "{TAG:0e0014000300020007cd}{TAG:0e0028001400040000cd0000}{TAG:0e0028003b00040002cd0000}HÁ HÁ HÁ HÁ!{TAG:0e000a0002000000} Cháu biết ngay mà!{TAG:0e000a0002000000} "
    "Cái bản mặt cau có hằm hằm của bác cuối cùng cũng khiến bác gánh hậu quả rồi đấy!{TAG:0e0028000100040000cd0000}"
)

# 13. TalkNNpc_USen/G4_An/Conv/AN_Conv_KO.msbt.json : 028
# KO to AN: Cranky ông già nói với cô gái cá tính AN
# SRC: "{TAG:0e0028001400040000cd0000}{TAG:0e0028003b00040002cd0000}GAAAAA HA HA HA!{TAG:0e000a0002000000} I KNEW IT!{TAG:0e00000004000000}{TAG:0e0014000300020001cd}{TAG:0e0028000200040000cd0000}All that shrill screamin' in all them\ntalentless hack bands finally\ncaught up to you!{TAG:0e0028000100040000cd0000}"
rems[("TalkNNpc_USen/G4_An/Conv/AN_Conv_KO.msbt.json", "028")] = (
    "{TAG:0e0028001400040000cd0000}{TAG:0e0028003b00040002cd0000}HÁ HÁ HÁ HÁ!{TAG:0e000a0002000000} TA BIẾT NGAY MÀ!{TAG:0e00000004000000}"
    "{TAG:0e0014000300020001cd}{TAG:0e0028000200040000cd0000}Bao nhiêu cái trò gào thét đinh tai nhức óc trong mấy cái ban nhạc dở tệ kia rốt cuộc cũng làm hỏng giọng của cô nhóc rồi chứ gì!{TAG:0e0028000100040000cd0000}"
)

# 14. TalkNNpc_USen/G4_An/Conv/AN_Conv_KO.msbt.json : 102
# KO to AN: Cranky ông già tự ái vì bị chê không biết dùng đồ công nghệ
# SRC: "{TAG:0e0028000900040000cd0000}What?{TAG:0e000a0002000000} I'm fine!{TAG:0e000a0002000000} Why's everyone\nalways thinkin' I ain't hip to these\nwhiz-bang gizmos?{TAG:0e000a0002000000} Hmph!{TAG:0e0028000100040000cd0000}"
rems[("TalkNNpc_USen/G4_An/Conv/AN_Conv_KO.msbt.json", "102")] = (
    "{TAG:0e0028000900040000cd0000}Cái gì?{TAG:0e000a0002000000} Ta hoàn toàn ổn mà!{TAG:0e000a0002000000} "
    "Sao lúc nào ai cũng nghĩ là ta mù tịt về mấy cái món đồ công nghệ tân tiến này thế hả?{TAG:0e000a0002000000} Hừ!{TAG:0e0028000100040000cd0000}"
)

# 15. TalkNNpc_USen/G4_An/HotelGuest/AN_HotelGuest.msbt.json : 102_02
# AN: Sisterly (đi du lịch quay lại đảo cũ làm khách, gặp bạn thân)
# SRC: "{TAG:0e0028003900040000cd0000}Hmm{TAG:0e006e0000000000}{TAG:0e000a0001000000} I'm actually kinda glad\nI moved off of {TAG:0e006e0008000000}.{TAG:0e00000004000000}Tourist-destination local is so not\nmy style.{TAG:0e000a0002000000} {TAG:0e0028000000040000cd0000}Tourist-destination visitor\nthough?{TAG:0e000a0002000000} {TAG:0e0028002200040000cd0000}Now we're talkin'!{TAG:0e00000004000000}This place is still as awesome as ever\nto wander around.{TAG:0e000a0002000000} And catching up\nwith my buds?{TAG:0e000a0002000000} {TAG:0e0028000700040000cd0000}It's the best!"
rems[("TalkNNpc_USen/G4_An/HotelGuest/AN_HotelGuest.msbt.json", "102_02")] = (
    "{TAG:0e0028003900040000cd0000}Hừm{TAG:0e006e0000000000}{TAG:0e000a0001000000} Tính ra chị cũng thấy may\n"
    "khi đã chuyển khỏi đảo {TAG:0e006e0008000000}.{TAG:0e00000004000000}"
    "Làm dân bản địa ở khu du lịch vốn chẳng hợp gu của chị tẹo nào.{TAG:0e000a0002000000} "
    "{TAG:0e0028000000040000cd0000}Nhưng quay lại làm khách du lịch ấy à?{TAG:0e000a0002000000} "
    "{TAG:0e0028002200040000cd0000}Thế mới chuẩn bài chứ!{TAG:0e00000004000000}"
    "Nơi này đi dạo loanh quanh vẫn tuyệt đỉnh như ngày nào.{TAG:0e000a0002000000} "
    "Lại còn được hàn huyên tâm sự với đám bạn chí cốt nữa chứ?{TAG:0e000a0002000000} "
    "{TAG:0e0028000700040000cd0000}Đúng là số một!"
)

# 16. TalkNNpc_USen/G4_An/HotelGuest/AN_HotelGuest.msbt.json : 2201_02
# AN: Sisterly (ghé thăm bảo tàng)
# SRC: "I went into this trip thinking I wanted\nmax hype at all hours, but{TAG:0e006e0000000000}{TAG:0e0028000600040000cd0000}maybe\nthis {TAG:0e000000030002000100}museum{TAG:0e00000003000200ffff} is what I really needed.{TAG:0e00000004000000}{TAG:0e0028003200040000cd0000}Like, I was never the best student,\nso it's a good chance to do a little\ncatch-up learning, {TAG:0e006e0006000000}."
rems[("TalkNNpc_USen/G4_An/HotelGuest/AN_HotelGuest.msbt.json", "2201_02")] = (
    "Lúc đầu lên đường chị cứ nghĩ mình sẽ phải quẩy tưng bừng suốt ngày đêm cơ, nhưng{TAG:0e006e0000000000}{TAG:0e0028000600040000cd0000}có khi\n"
    "{TAG:0e000000030002000100}viện bảo tàng{TAG:0e00000003000200ffff} này mới chính là thứ chị đang cần.{TAG:0e00000004000000}"
    "{TAG:0e0028003200040000cd0000}Kiểu như hồi trước chị học hành cũng chẳng giỏi giang gì cho cam, nên đây đúng là dịp tốt để bổ sung chút kiến thức, {TAG:0e006e0006000000}."
)

# 17. TalkNNpc_USen/G4_An/React/AN_React_First_Acquaintance.msbt.json : 014
# AN: Sisterly (ốm, cảm lạnh)
# SRC: "{TAG:0e0028003900040000cd0000}We meet again, {TAG:0e006e0003000000}.{TAG:0e000a00000002002800}\n{TAG:0e0028002b00040000cd0000}COUGH, COUGH, COOOOUUUGH!{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Ugh.{TAG:0e000a0002000000} Yeah{TAG:0e006e0000000000}{TAG:0e000a0002000000}I'm sick.{TAG:0e000a0002000000} {TAG:0e0028000600040000cd0000}It does make\nmy voice sound kinda cool though.{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}I'm guessing I caught some kind of\n{TAG:0e006e0008000000} bug. {TAG:0e000a0002000000}Or it's a\nparting gift from {TAG:0e0073000200020000cd}.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Anyway, glad I got to say hi to you.{TAG:0e000a0002000000}\nLet's catch up when I'm feeling\nbetter, {TAG:0e006e0005000000}."
rems[("TalkNNpc_USen/G4_An/React/AN_React_First_Acquaintance.msbt.json", "014")] = (
    "{TAG:0e0028003900040000cd0000}Chị em mình lại gặp nhau rồi, {TAG:0e006e0003000000}.{TAG:0e000a00000002002800}\n"
    "{TAG:0e0028002b00040000cd0000}KHỤ, KHỤ, KHỤỤỤ!{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Hừ.{TAG:0e000a0002000000} Ừ{TAG:0e006e0000000000}{TAG:0e000a0002000000}chị bị ốm rồi.{TAG:0e000a0002000000} "
    "{TAG:0e0028000600040000cd0000}Cơ mà giọng khàn khàn thế này nghe cũng ngầu phết chứ bộ.{TAG:0e00000004000000}"
    "{TAG:0e0028003900040000cd0000}Chắc là chị bị nhiễm con virus bệnh dịch gì đó ở đảo {TAG:0e006e0008000000} rồi. {TAG:0e000a0002000000}"
    "Hoặc cũng có thể là món quà chia tay từ đảo {TAG:0e0073000200020000cd} không chừng.{TAG:0e00000004000000}"
    "{TAG:0e0028002500040000cd0000}Dù sao thì cũng rất vui vì được chào cậu một tiếng nhé.{TAG:0e000a0002000000}\n"
    "Hôm nào chị khỏe hơn thì tụi mình tha hồ hàn huyên nha, {TAG:0e006e0005000000}."
)

# 18. TalkNNpc_USen/G4_An/React/AN_React_First_Acquaintance.msbt.json : 214
# AN: Sisterly
# SRC: "{TAG:0e0028003900040000cd0000}We meet again, {TAG:0e006e0003000000}.{TAG:0e000a00000002002800}\n{TAG:0e0028002b00040000cd0000}COUGH, COUGH, COOUUGH!{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Ugh.{TAG:0e000a0002000000} Yeah{TAG:0e006e0000000000}{TAG:0e000a0002000000}I'm sick.{TAG:0e000a0002000000} {TAG:0e0028000600040000cd0000}It does make\nmy voice sound kinda cool, though.{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}I'm guessin' I caught some kind of\nbug at the {TAG:0e000000030002000100}campsite{TAG:0e00000003000200ffff}{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002000040000cd0000}Oh, {TAG:0e000a0002000000}the {TAG:0e000000030002000100}campsite{TAG:0e00000003000200ffff}.{TAG:0e000a00000002002800} {TAG:0e0028003900040000cd0000}{TAG:0e00320003000000}{TAG:0e0073000000020000cd}\nwas talkin' up {TAG:0e006e0009000000}\nover there, so I kinda{TAG:0e006e0000000000}moved.{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Yep. {TAG:0e000a0002000000}I'm your neighbor now. And\nother than catching this stupid cold,\n{TAG:0e006e0009000000}'s pretty sweet.\n{TAG:0e0028002500040000cd0000}Anyway, glad I got to say hey to you.{TAG:0e000a0002000000}\nLet's catch up when I'm feeling\nbetter, {TAG:0e006e0005000000}."
rems[("TalkNNpc_USen/G4_An/React/AN_React_First_Acquaintance.msbt.json", "214")] = (
    "{TAG:0e0028003900040000cd0000}Chị em mình lại gặp nhau rồi, {TAG:0e006e0003000000}.{TAG:0e000a00000002002800}\n"
    "{TAG:0e0028002b00040000cd0000}KHỤ, KHỤ, KHỤỤỤ!{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Hừ.{TAG:0e000a0002000000} Ừ{TAG:0e006e0000000000}{TAG:0e000a0002000000}chị bị ốm rồi.{TAG:0e000a0002000000} "
    "{TAG:0e0028000600040000cd0000}Cơ mà giọng khàn khàn thế này nghe cũng ngầu phết chứ bộ.{TAG:0e00000004000000}"
    "{TAG:0e0028003900040000cd0000}Chắc là chị bị lây cảm cúm từ lúc ở khu {TAG:0e000000030002000100}cắm trại{TAG:0e00000003000200ffff} rồi{TAG:0e006e0000000000}{TAG:0e00000004000000}"
    "{TAG:0e0028002000040000cd0000}À nhắc tới {TAG:0e000a0002000000}khu {TAG:0e000000030002000100}cắm trại{TAG:0e00000003000200ffff}.{TAG:0e000a00000002002800} "
    "{TAG:0e0028003900040000cd0000}{TAG:0e00320003000000}{TAG:0e0073000000020000cd} ở bển cứ khen nức nở đảo {TAG:0e006e0009000000}\n"
    "nên chị bùi tai{TAG:0e006e0000000000} dọn qua đây luôn.{TAG:0e00000004000000}"
    "{TAG:0e0028001200040000cd0000}Đúng rồi đó. {TAG:0e000a0002000000}Giờ chị là hàng xóm của cậu rồi. Trừ cái đợt cảm lạnh dở hơi này ra thì,\n"
    "đảo {TAG:0e006e0009000000} tuyệt lắm luôn.\n"
    "{TAG:0e0028002500040000cd0000}Dù sao thì cũng rất vui vì được gặp lại cậu nhé.{TAG:0e000a0002000000}\n"
    "Hôm nào chị khỏe hẳn thì tụi mình hàn huyên sau nha, {TAG:0e006e0005000000}."
)

# 19. TalkNNpc_USen/G1_Fu/GEvent/FU_GEvent_CatchInsectFes.msbt.json : 004
# FU: Sweet/Normal (mình - bạn)
# SRC: "{TAG:0e0028002200040000cd0000}Are you netting lots of bugs?\n{TAG:0e0028000b00040000cd0000}I'm just hoping I can catch up\n{TAG:0e0028000f00040000cd0000}before the 6 o'clock deadline!"
rems[("TalkNNpc_USen/G1_Fu/GEvent/FU_GEvent_CatchInsectFes.msbt.json", "004")] = (
    "{TAG:0e0028002200040000cd0000}Bạn có bắt được nhiều bọ bằng vợt không?\n"
    "{TAG:0e0028000b00040000cd0000}Mình chỉ mong sao đuổi kịp điểm số của mọi người\n"
    "{TAG:0e0028000f00040000cd0000}trước giờ chót 6 giờ chiều thôi!"
)

# 20. TalkNNpc_USen/G1_Fu/HotelGuest/FU_HotelGuest.msbt.json : 002_02
# FU: Sweet/Normal (mình - bạn)
# SRC: "{TAG:0e0028001b00040000cd0000}Oh, {TAG:0e000a0001000000}{TAG:0e006e0001000000}!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}It's me,{TAG:0e000a0002000000} {TAG:0e006e000a000000}!{TAG:0e000a00000002002800}{TAG:0e0028000600040000cd0000} I used to\nlive on this island{TAG:0e006e0000000000}{TAG:0e00000004000000}I was hoping I'd run into you,{TAG:0e000a0002000000}{TAG:0e0028000700040000cd0000}\nso it's perfect that we've crossed\npaths like this.{TAG:0e00000004000000}{TAG:0e0028001500040000cd0000}I'm staying at the hotel today,{TAG:0e000a0002000000}\nso let's catch up, {TAG:0e006e0006000000}!"
rems[("TalkNNpc_USen/G1_Fu/HotelGuest/FU_HotelGuest.msbt.json", "002_02")] = (
    "{TAG:0e0028001b00040000cd0000}Ôi, {TAG:0e000a0001000000}{TAG:0e006e0001000000}!{TAG:0e00000004000000}"
    "{TAG:0e0028000000040000cd0000}Là mình đây mà,{TAG:0e000a0002000000} {TAG:0e006e000a000000} nè!{TAG:0e000a00000002002800}"
    "{TAG:0e0028000600040000cd0000} Hồi trước mình từng sống trên hòn đảo này đấy{TAG:0e006e0000000000}{TAG:0e00000004000000}"
    "Mình cứ mong mãi là sẽ tình cờ gặp lại bạn,{TAG:0e000a0002000000}{TAG:0e0028000700040000cd0000}\n"
    "nên được tương phùng thế này thật là tuyệt quá.{TAG:0e00000004000000}"
    "{TAG:0e0028001500040000cd0000}Hôm nay mình ở lại khách sạn này,{TAG:0e000a0002000000}\n"
    "lát nữa tụi mình tâm sự thật nhiều nhé, {TAG:0e006e0006000000}!"
)

print(f"Items 1-20 processed.")
