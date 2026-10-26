import json, re

TAG_REGEX = re.compile(r"\{TAG:[0-9a-fA-F]+\}")

def check_tags(src, dst, lbl, fn):
    s_tags = TAG_REGEX.findall(src)
    d_tags = TAG_REGEX.findall(dst)
    if s_tags != d_tags:
        raise AssertionError(f"Tag mismatch in {fn} [{lbl}]:\nSRC tags: {s_tags}\nDST tags: {d_tags}")

with open("tools/milestone4_targets.json") as f:
    targets = json.load(f)

rems = {}

# 21. TalkNNpc_USen/G1_Fu/HotelGuest/FU_HotelGuest.msbt.json : 004_02
rems[("TalkNNpc_USen/G1_Fu/HotelGuest/FU_HotelGuest.msbt.json", "004_02")] = (
    "{TAG:0e0028001b00040000cd0000}{TAG:0e000a0002000000}Chào bạn nha!{TAG:0e000a0002000000} Mình lại quay về thăm đảo rồi đây!{TAG:0e000a00000002002800}"
    "{TAG:0e0028003700040000cd0000} Mình mê hòn đảo này quá chừng.{TAG:0e000a0002000000} Dù đã chuyển đi xa nhưng mình cứ muốn về thăm mãi thôi.{TAG:0e00000004000000}"
    "{TAG:0e0028003100040000cd0000}{TAG:0e000a0002000000}Về đây có bao nhiêu điều tuyệt vời!{TAG:0e000a0002000000} Vừa được nghỉ ngơi thư thái{TAG:0e006e0000000000} Lại có khách sạn êm ấm{TAG:0e006e0000000000}{TAG:0e000a0001000000}"
    "{TAG:0e0028000700040000cd0000} Và quan trọng nhất là được gặp lại bạn nữa chứ!{TAG:0e00000004000000}"
    "{TAG:0e0028001500040000cd0000}Mong là tụi mình sẽ có dịp hàn huyên thật nhiều trong thời gian mình ở đây nhé, {TAG:0e006e0006000000}!"
)

# 22. TalkNNpc_USen/G1_Fu/React/FU_React_First_Acquaintance.msbt.json : 014
rems[("TalkNNpc_USen/G1_Fu/React/FU_React_First_Acquaintance.msbt.json", "014")] = (
    "{TAG:0e0028002c00040000cd0000}HẮT XÌ!{TAG:0e000a00000002002800} {TAG:0e0028003400040000cd0000}Chào bạn nha, {TAG:0e006e0003000000}{TAG:0e000a0001000000}{TAG:0e006e0000000000}{TAG:0e00000004000000}"
    "Xin lỗi bạn vì tiếng hắt hơi vừa rồi nhé.{TAG:0e000a0003000000} {TAG:0e0028000600040000cd0000}Bất ngờ khi gặp lại mình đúng không?{TAG:0e000a0003000000} Mình quyết định chuyển về đây sống{TAG:0e000a0002000000} sau khi được {TAG:0e0073000000020000cd} rủ đó.\n"
    "{TAG:0e0028000000040000cd0000}Nếu không bị trận cảm dở chứng này{TAG:0e000a0001000000}{TAG:0e006e0000000000}\n"
    "{TAG:0e0028002c00040000cd0000}HẮT... XÌ!{TAG:0e000a00000002002800} {TAG:0e0028000000040000cd0000}thì mình đã rủ bạn ngồi lại hàn huyên tâm sự rồi.{TAG:0e000a0003000000} {TAG:0e0028002c00040000cd0000}HẮT XÌ!\n"
    "{TAG:0e0028003400040000cd0000}Hôm nào mình khỏe tụi mình gặp nhau sau nhé,{TAG:0e000a0002000000} chịu không?"
)

# 23. TalkNNpc_USen/G1_Fu/React/FU_React_First_Acquaintance.msbt.json : 214
rems[("TalkNNpc_USen/G1_Fu/React/FU_React_First_Acquaintance.msbt.json", "214")] = (
    "{TAG:0e0028002c00040000cd0000}HẮT XÌ!{TAG:0e000a00000002002800} {TAG:0e0028003400040000cd0000}Chào bạn nha, {TAG:0e006e0003000000}{TAG:0e000a0001000000}{TAG:0e006e0000000000}\n"
    "Bất ngờ khi gặp lại mình đúng không?{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Mình được {TAG:0e0073000000020000cd} rủ dọn về đây{TAG:0e000a0002000000} hồi mình còn đang ghé chơi khu {TAG:0e000000030002000100}cắm trại{TAG:0e00000003000200ffff} đấy.\n"
    "{TAG:0e0028000b00040000cd0000}Nếu không bị trận cảm cúm này hành{TAG:0e000a0001000000}{TAG:0e006e0000000000}\n"
    "{TAG:0e0028002c00040000cd0000}HẮT... XÌ!{TAG:0e000a00000002002800} {TAG:0e0028000000040000cd0000}thì mình đã rủ bạn ngồi lại tâm sự cho thỏa thích rồi.{TAG:0e000a0003000000} {TAG:0e0028002c00040000cd0000}HẮT XÌ!\n"
    "{TAG:0e0028000600040000cd0000}Đợi khi nào mình bình phục hẳn{TAG:0e000a0002000000} tụi mình nhất định phải gặp nhau nhé,{TAG:0e000a0002000000} {TAG:0e006e0005000000}."
)

# 24. TalkNNpc_USen/G1_Fu/React/FU_React_First_Acquaintance.msbt.json : 221
# SRC: "{TAG:0e0028003400040000cd0000}Had you heard that I moved here?{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Someone from your island{TAG:0e000a0002000000} talked me\ninto it while I was camping here,{TAG:0e000a0002000000} but\nthey moved away in the meantime.\n{TAG:0e0028000b00040000cd0000}After that,{TAG:0e000a0002000000} I started wondering if\nI'd made the right decision.{TAG:0e000a0003000000} {TAG:0e0028000600040000cd0000}I feel\nbetter{TAG:0e000a0002000000} now that you've stopped by.\n{TAG:0e0028000300040000cd0000}I can't wait to catch up with you,{TAG:0e000a0002000000} now\nthat we're neighbors,{TAG:0e000a0002000000} {TAG:0e006e0005000000}!"
rems[("TalkNNpc_USen/G1_Fu/React/FU_React_First_Acquaintance.msbt.json", "221")] = (
    "{TAG:0e0028003400040000cd0000}Bạn đã nghe tin mình chuyển đến đây sống chưa?{TAG:0e00000004000000}"
    "{TAG:0e0028002900040000cd0000}Có một bạn trên đảo này{TAG:0e000a0002000000} đã thuyết phục mình dọn qua hồi mình còn cắm trại ở đây,{TAG:0e000a0002000000} nhưng sau đó bạn ấy lại dọn đi mất tiêu.\n"
    "{TAG:0e0028000b00040000cd0000}Sau chuyện đó,{TAG:0e000a0002000000} mình cứ băn khoăn mãi không biết quyết định dọn tới đây có đúng đắn không nữa.{TAG:0e000a0003000000} "
    "{TAG:0e0028000600040000cd0000}Nhưng giờ được bạn ghé thăm thế này, mình thấy nhẹ nhõm hơn nhiều rồi{TAG:0e000a0002000000}.\n"
    "{TAG:0e0028000300040000cd0000}Giờ tụi mình là hàng xóm của nhau rồi,{TAG:0e000a0002000000} mình nóng lòng được ngồi hàn huyên cùng bạn lắm đó,{TAG:0e000a0002000000} {TAG:0e006e0005000000}!"
)

# 25. TalkNNpc_USen/G1_Fu/React/FU_React_First_Acquaintance.msbt.json : 304
# SRC: "{TAG:0e0028001a00040000cd0000}Oh my gosh,{TAG:0e000a0002000000} {TAG:0e006e0003000000}!{TAG:0e000a00000002002800}\n{TAG:0e0028000000040000cd0000}I haven't— {TAG:0e0028002c00040000cd0000}ACHOO!{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Sorry,{TAG:0e000a0002000000} it's this cold.{TAG:0e000a0003000000} {TAG:0e0028003400040000cd0000}I haven't seen\nyou{TAG:0e000a0002000000} since you encouraged me to\nmove to the island,{TAG:0e000a0002000000} {TAG:0e006e0005000000}.\nWell,{TAG:0e000a0002000000} I took your suggestion—\n{TAG:0e0028002c00040000cd0000}ACHOO!{TAG:0e000a00000002002800} {TAG:0e0028003800040000cd0000}Sorry.{TAG:0e000a0003000000} We should try to\ncatch up once I get over this."
rems[("TalkNNpc_USen/G1_Fu/React/FU_React_First_Acquaintance.msbt.json", "304")] = (
    "{TAG:0e0028001a00040000cd0000}Ôi trời ơi,{TAG:0e000a0002000000} {TAG:0e006e0003000000}!{TAG:0e000a00000002002800}\n"
    "{TAG:0e0028000000040000cd0000}Lâu lắm rồi tụi mình chưa— {TAG:0e0028002c00040000cd0000}HẮT XÌ!{TAG:0e00000004000000}"
    "{TAG:0e0028000b00040000cd0000}Xin lỗi bạn nhé,{TAG:0e000a0002000000} tại trận cảm lạnh này đấy.{TAG:0e000a0003000000} "
    "{TAG:0e0028003400040000cd0000}Từ hồi bạn động viên mình\ndọn qua đảo sống,{TAG:0e000a0002000000} đến giờ mình mới được gặp lại bạn đó,{TAG:0e000a0002000000} {TAG:0e006e0005000000}.\n"
    "Thì đấy,{TAG:0e000a0002000000} mình nghe theo lời gợi ý của bạn rồi nè—\n"
    "{TAG:0e0028002c00040000cd0000}HẮT XÌ!{TAG:0e000a00000002002800} {TAG:0e0028003800040000cd0000}Khổ quá, xin lỗi bạn nha.{TAG:0e000a0003000000} "
    "Đợi khi nào mình khỏi hẳn trận ốm này tụi mình cùng ngồi lại hàn huyên tâm sự nhé."
)

# 26. TalkNNpc_USen/G1_Fu/React/FU_React_First_Acquaintance.msbt.json : 314
# SRC: "{TAG:0e0028001a00040000cd0000}Well, hey there,{TAG:0e000a0002000000} {TAG:0e006e0003000000}!{TAG:0e00000004000000}Don't think I've seen you{TAG:0e000a0002000000} since I was\ncamping on the island,{TAG:0e000a0002000000} but— {TAG:0e0028002c00040000cd0000}ACHOO!{TAG:0e00000004000000}{TAG:0e0028003800040000cd0000}Sorry{TAG:0e000a0001000000}{TAG:0e006e0000000000} {TAG:0e0028000000040000cd0000}I moved here after that trip.{TAG:0e000a0003000000}\n{TAG:0e0028002500040000cd0000}That was {TAG:0e0073000000020000cd}'s idea!{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}It's too bad{TAG:0e000a0002000000} we finally ran into each\nother again while I'm sick{TAG:0e000a0001000000}{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}We should catch up{TAG:0e000a0002000000} once I can\nfight off this cold.{TAG:0e000a0003000000} {TAG:0e0028002c00040000cd0000}ACHOO!"
rems[("TalkNNpc_USen/G1_Fu/React/FU_React_First_Acquaintance.msbt.json", "314")] = (
    "{TAG:0e0028001a00040000cd0000}Ôi, chào bạn nha,{TAG:0e000a0002000000} {TAG:0e006e0003000000}!{TAG:0e00000004000000}"
    "Hình như từ hồi mình cắm trại trên đảo đến giờ{TAG:0e000a0002000000} tụi mình mới lại gặp nhau nhỉ,{TAG:0e000a0002000000} cơ mà— {TAG:0e0028002c00040000cd0000}HẮT XÌ!{TAG:0e00000004000000}"
    "{TAG:0e0028003800040000cd0000}Xin lỗi bạn nhé{TAG:0e000a0001000000}{TAG:0e006e0000000000} {TAG:0e0028000000040000cd0000}Sau chuyến cắm trại đó là mình chuyển về đây luôn đấy.{TAG:0e000a0003000000}\n"
    "{TAG:0e0028002500040000cd0000}Chính bạn {TAG:0e0073000000020000cd} đã rủ mình đó!{TAG:0e00000004000000}"
    "{TAG:0e0028000b00040000cd0000}Tiếc ghê{TAG:0e000a0002000000} khi vừa gặp lại bạn thì mình lại lăn ra ốm thế này{TAG:0e000a0001000000}{TAG:0e006e0000000000}{TAG:0e00000004000000}"
    "{TAG:0e0028000600040000cd0000}Đợi khi nào tống khứ được cơn cảm lạnh này đi{TAG:0e000a0002000000} tụi mình nhất định phải ngồi hàn huyên nhé.{TAG:0e000a0003000000} "
    "{TAG:0e0028002c00040000cd0000}HẮT XÌ!"
)

# 27. TalkNNpc_USen/G1_Fu/React/FU_React_GEvent_BirthdayP.msbt.json : 002
# SRC: "You do know this is a special day for\n{TAG:0e0073000000020000cd},{TAG:0e000a0002000000} {TAG:0e006e0005000000}?{TAG:0e00000004000000}{TAG:0e0028003700040000cd0000}Well,{TAG:0e000a0002000000} I know somebody around here\nis really hoping to catch up with\nthem today{TAG:0e000a0002000000} when they're alone{TAG:0e000a0001000000}{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}So can you pass on that message to\n{TAG:0e0073000000020000cd}?{TAG:0e000a0002000000} To check back\nhere later on."
rems[("TalkNNpc_USen/G1_Fu/React/FU_React_GEvent_BirthdayP.msbt.json", "002")] = (
    "Bạn có biết hôm nay là ngày đặc biệt của bạn\n"
    "{TAG:0e0073000000020000cd} không,{TAG:0e000a0002000000} {TAG:0e006e0005000000}?{TAG:0e00000004000000}"
    "{TAG:0e0028003700040000cd0000}Thì đấy,{TAG:0e000a0002000000} mình biết có một người quanh đây đang rất mong được gặp riêng cậu ấy một chút hôm nay{TAG:0e000a0002000000} lúc không có ai khác xung quanh{TAG:0e000a0001000000}{TAG:0e006e0000000000}{TAG:0e00000004000000}"
    "{TAG:0e0028002600040000cd0000}Nên bạn chuyển lời nhắn đó hộ mình tới bạn {TAG:0e0073000000020000cd} được không?{TAG:0e000a0002000000} Nhắn cậu ấy lát nữa quay lại đây nhé."
)

# 28. TalkNNpc_USen/G1_Fu/React/FU_React_Missing30.msbt.json : 003_01
# SRC: "{TAG:0e0028001d00040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0003000000}!\n{TAG:0e0028000f00040000cd0000}Where've you been?{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}I was running out of ways to fill\nmy days, waiting to see you again.{TAG:0e00000004000000}{TAG:0e0028000300040000cd0000}I can't wait to catch up on things!"
rems[("TalkNNpc_USen/G1_Fu/React/FU_React_Missing30.msbt.json", "003_01")] = (
    "{TAG:0e0028001d00040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0003000000}!\n"
    "{TAG:0e0028000f00040000cd0000}Bạn đã đi đâu suốt mấy ngày qua thế?{TAG:0e00000004000000}"
    "{TAG:0e0028000b00040000cd0000}Mình chẳng biết làm gì cho qua hết ngày đoạn tháng trong lúc ngóng đợi được gặp lại bạn nữa.{TAG:0e00000004000000}"
    "{TAG:0e0028000300040000cd0000}Mình đang nóng lòng muốn cùng bạn ngồi tâm sự đủ thứ chuyện quá đi mất!"
)

# 29. TalkNNpc_USen/G1_Fu/React/FU_React_FirstV_Acquaintance.msbt.json : 001
# SRC: "{TAG:0e0028001a00040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0003000000}? Is that you?\nAre you on the island for a visit?{TAG:0e00000004000000}{TAG:0e0028003700040000cd0000}I just moved to {TAG:0e006e0008000000}.\n{TAG:0e0028000600040000cd0000}First day of my brand-new start!{TAG:0e00000004000000}{TAG:0e0028003400040000cd0000}Sorry I don't have any furniture\nunpacked for you to sit on yet,\nor {TAG:0e0028000600040000cd0000}I'd have you over to catch up.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Once I'm settled in, {TAG:0e0028000200040000cd0000}we should\nget together, {TAG:0e006e0005000000}."
rems[("TalkNNpc_USen/G1_Fu/React/FU_React_FirstV_Acquaintance.msbt.json", "001")] = (
    "{TAG:0e0028001a00040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0003000000}? Đúng là bạn rồi!\n"
    "Bạn đang ghé đảo chơi đấy à?{TAG:0e00000004000000}"
    "{TAG:0e0028003700040000cd0000}Mình vừa mới chuyển đến đảo {TAG:0e006e0008000000} sống nè.\n"
    "{TAG:0e0028000600040000cd0000}Hôm nay là ngày đầu tiên cho một khởi đầu hoàn toàn mới của mình đó!{TAG:0e00000004000000}"
    "{TAG:0e0028003400040000cd0000}Tiếc là mình vẫn chưa dọn dẹp bàn ghế ra cho bạn ngồi được,\nchứ không {TAG:0e0028000600040000cd0000}mình đã mời bạn vào nhà ngồi hàn huyên tâm sự rồi.{TAG:0e00000004000000}"
    "{TAG:0e0028000000040000cd0000}Đợi khi nào mình ổn định xong xuôi, {TAG:0e0028000200040000cd0000}tụi mình nhất định phải gặp nhau nhé, {TAG:0e006e0005000000}."
)

# 30. TalkNNpc_USen/G3_Ot/Free/OT_FreeA_AlwaysA.msbt.json : 103_01
# OT: Snooty (tôi - bạn/cậu)
# SRC: "{TAG:0e0028000700040000cd0000}But it was lovely!{TAG:0e000a0002000000} {TAG:0e0028002900040000cd0000}I caught up with\nfriends I hadn't seen in forever and\nheard all about their lives.\n{TAG:0e0028002200040000cd0000}One of my old friends was always\njoking around in school.{TAG:0e000a0001000000}{TAG:0e0028000000040000cd0000} And now{TAG:0e006e0000000000}\n{TAG:0e0028003b00040000cd0000}he's a professional clown!\n{TAG:0e0028002900040000cd0000}He said he just followed the school\ncounselor's advice: {TAG:0e0028000400040000cd0000}Do what you\nlove,{TAG:0e000a0001000000} and love what you do!"
rems[("TalkNNpc_USen/G3_Ot/Free/OT_FreeA_AlwaysA.msbt.json", "103_01")] = (
    "{TAG:0e0028000700040000cd0000}Nhưng buổi gặp mặt ấy tuyệt vời lắm!{TAG:0e000a0002000000} {TAG:0e0028002900040000cd0000}Tôi được gặp lại và hàn huyên với những người bạn lâu ngày không gặp, rồi nghe bao nhiêu chuyện về cuộc sống của họ.\n"
    "{TAG:0e0028002200040000cd0000}Một người bạn cũ của tôi hồi còn đi học lúc nào cũng nghịch ngợm pha trò.{TAG:0e000a0001000000}{TAG:0e0028000000040000cd0000} Ấy thế mà giờ đây{TAG:0e006e0000000000}\n"
    "{TAG:0e0028003b00040000cd0000}cậu ấy đã trở thành một diễn viên xiếc hề chuyên nghiệp rồi đó!\n"
    "{TAG:0e0028002900040000cd0000}Cậu ấy bảo là mình chỉ làm theo đúng lời khuyên của chuyên gia tư vấn học đường thôi: {TAG:0e0028000400040000cd0000}Hãy làm điều bạn yêu thích,{TAG:0e000a0001000000} và yêu thích việc bạn làm!"
)

# 31. TalkNNpc_USen/G3_Ot/GEvent/OT_GEvent_Carnival.msbt.json : 010
# OT: Snooty
# SRC: "{TAG:0e0028002000040000cd0000}Ah, did my dance catch your\nattention, {TAG:0e006e0003000000}?{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}It's quite understandable.{TAG:0e000a00000002002800}{TAG:0e0028003500040000cd0000} Once a\nhighly trained dancer, always a\nhighly trained dancer, {TAG:0e006e0005000000}!"
rems[("TalkNNpc_USen/G3_Ot/GEvent/OT_GEvent_Carnival.msbt.json", "010")] = (
    "{TAG:0e0028002000040000cd0000}A, điệu nhảy của tôi đã thu hút sự chú ý của bạn rồi sao, {TAG:0e006e0003000000}?{TAG:0e00000004000000}"
    "{TAG:0e0028001200040000cd0000}Cũng dễ hiểu thôi mà.{TAG:0e000a00000002002800}{TAG:0e0028003500040000cd0000} Một khi đã là vũ công được đào tạo bài bản thì phong độ ấy sẽ mãi mãi đỉnh cao, {TAG:0e006e0005000000}!"
)

# 32. TalkNNpc_USen/G3_Ot/GEvent/OT_GEvent_BirthdayP_G.msbt.json : 016
# OT: Snooty (sinh nhật ngày nhuận 29/2)
# SRC: '{TAG:0e0028003400040000cd0000}Your birthday comes only once every\nfour years{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028001500040000cd0000}but at long last,{TAG:0e000a0001000000} the day\nis here!\n{TAG:0e0028001b00040000cd0000}I say we celebrate four times as\nmuch! {TAG:0e000a00000002002800}{TAG:0e0028000600040000cd0000}After all, {TAG:0e000a0001000000}we have a lot of\ncatching up to do.'
rems[("TalkNNpc_USen/G3_Ot/GEvent/OT_GEvent_BirthdayP_G.msbt.json", "016")] = (
    "{TAG:0e0028003400040000cd0000}Sinh nhật của cậu bốn năm mới có một lần{TAG:0e006e0000000000}{TAG:0e000a0002000000}"
    "{TAG:0e0028001500040000cd0000} nhưng cuối cùng thì{TAG:0e000a0001000000} ngày trọng đại ấy cũng đã tới rồi!\n"
    "{TAG:0e0028001b00040000cd0000}Tôi đề nghị tụi mình phải ăn mừng lớn gấp bốn lần bình thường mới bõ! {TAG:0e000a00000002002800}"
    "{TAG:0e0028000600040000cd0000}Dù sao thì, {TAG:0e000a0001000000}tụi mình cũng còn bao nhiêu chuyện phải bù đắp lại cho nhau mà."
)

# 33. TalkNNpc_USen/G3_Ot/OneRoom/OT_Spot_WherearenMainField.msbt.json : 012
# OT: Snooty
# SRC: '{TAG:0e0028000600040000cd0000}Oh, well, in that case, mission\naccomplished. {TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000}Nice catching up\nwith you, {TAG:0e006e0003000000}.'
rems[("TalkNNpc_USen/G3_Ot/OneRoom/OT_Spot_WherearenMainField.msbt.json", "012")] = (
    "{TAG:0e0028000600040000cd0000}Ồ, vậy thì đúng là nhiệm vụ đã hoàn thành xuất sắc rồi. {TAG:0e000a0002000000}"
    "{TAG:0e0028002500040000cd0000}Rất vui được hàn huyên cùng bạn nhé, {TAG:0e006e0003000000}."
)

# 34. TalkNNpc_USen/G3_Ot/React/OT_React_First_Acquaintance.msbt.json : 001_01
# OT: Snooty (tôi - bạn/cậu)
# SRC: "{TAG:0e0028001b00040000cd0000}There you are, {TAG:0e000a0001000000}{TAG:0e006e0003000000}!{TAG:0e000a0002000000}\n{TAG:0e0028000000040000cd0000}As you can see, my dear,{TAG:0e000a0001000000} {TAG:0e0028001700040000cd0000}I took your\nadvice and moved to this island!\n{TAG:0e0028003700040000cd0000}As you can also see,{TAG:0e000a0001000000} I am totally\nunable to entertain anyone at the\nmoment. {TAG:0e000a0001000000}It's quite embarrassing.\n{TAG:0e0028000600040000cd0000}But I should have this cleaned up by\ntomorrow,{TAG:0e000a0002000000}{TAG:0e0028002400040000cd0000} so let's take some time\nto catch up soon, {TAG:0e006e0006000000}."
ot_001_01_text = (
    "{TAG:0e0028001b00040000cd0000}Cậu đây rồi, {TAG:0e000a0001000000}{TAG:0e006e0003000000}!{TAG:0e000a0002000000}\n"
    "{TAG:0e0028000000040000cd0000}Như cậu thấy đấy người bạn nhỏ,{TAG:0e000a0001000000} {TAG:0e0028001700040000cd0000}tôi đã nghe theo lời khuyên của cậu và chuyển đến định cư trên hòn đảo này rồi!\n"
    "{TAG:0e0028003700040000cd0000}Nhưng mà cậu cũng thấy rồi đấy,{TAG:0e000a0001000000} nhà cửa bừa bộn thế này thì hiện giờ tôi chưa thể tiếp đãi ai cho chu đáo được. {TAG:0e000a0001000000}Ngại ghê cơ.\n"
    "{TAG:0e0028000600040000cd0000}Nhưng chắc chắn đến ngày mai là tôi sẽ thu dọn tinh tươm hết thôi,{TAG:0e000a0002000000}{TAG:0e0028002400040000cd0000} khi đó tụi mình nhớ dành thời gian ngồi hàn huyên cùng nhau nhé, {TAG:0e006e0006000000}."
)
rems[("TalkNNpc_USen/G3_Ot/React/OT_React_First_Acquaintance.msbt.json", "001_01")] = ot_001_01_text

# 35. TalkNNpc_USen/G3_Ot/React/OT_React_First_Acquaintance.msbt.json : 101_01
rems[("TalkNNpc_USen/G3_Ot/React/OT_React_First_Acquaintance.msbt.json", "101_01")] = ot_001_01_text

# 36. TalkNNpc_USen/G3_Ot/React/OT_React_First_Acquaintance.msbt.json : 201_01
rems[("TalkNNpc_USen/G3_Ot/React/OT_React_First_Acquaintance.msbt.json", "201_01")] = ot_001_01_text

# 37. TalkNNpc_USen/G3_Ot/React/OT_React_First_Acquaintance.msbt.json : 304
# OT: Snooty (bị cảm)
# SRC: "{TAG:0e0028002b00040000cd0000}Cough! Cough!{TAG:0e000a00000002003c00} {TAG:0e0028000b00040000cd0000}Oh{TAG:0e006e0000000000} It's you,\n{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e00320003000000}{TAG:0e006e0003000000}{TAG:0e000a00000002000d00}, is it{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028003800040000cd0000}Well, I did as you suggested back\nat the {TAG:0e000000030002000100}campsite{TAG:0e00000003000200ffff}. {TAG:0e000a0002000000}I moved here. {TAG:0e000a0002000000}{TAG:0e00000004000000}Though{TAG:0e000a00000002000d00}\n{TAG:0e0028002700040000cd0000}I don't think this island has\ntaken to me as much as I was\ntaken to it.\n{TAG:0e0028000b00040000cd0000}Because as soon as I got here, {TAG:0e000a0001000000}{TAG:0e0028000c00040000cd0000}I got\nthis awful cold. {TAG:0e000a00000002002800}{TAG:0e000a000a000000}{TAG:0e0028002c00040000cd0000}AAAACHOOOO!{TAG:0e000a0009000000}{TAG:0e000a00000002002800}\n{TAG:0e0028000b00040000cd0000}Why don't we catch up when I'm\nback to my old self, {TAG:0e006e0006000000}."
rems[("TalkNNpc_USen/G3_Ot/React/OT_React_First_Acquaintance.msbt.json", "304")] = (
    "{TAG:0e0028002b00040000cd0000}Khụ! Khụ!{TAG:0e000a00000002003c00} {TAG:0e0028000b00040000cd0000}Ôi{TAG:0e006e0000000000} Ra là cậu đấy à,\n"
    "{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e00320003000000}{TAG:0e006e0003000000}{TAG:0e000a00000002000d00}, đúng không nhỉ{TAG:0e006e0000000000}{TAG:0e00000004000000}"
    "{TAG:0e0028003800040000cd0000}Thì đấy, tôi nghe theo lời gợi ý của cậu hồi ở khu {TAG:0e000000030002000100}cắm trại{TAG:0e00000003000200ffff} rồi đó. {TAG:0e000a0002000000}Tôi dọn về đây rồi. {TAG:0e000a0002000000}{TAG:0e00000004000000}Cơ mà{TAG:0e000a00000002000d00}\n"
    "{TAG:0e0028002700040000cd0000}hình như hòn đảo này chẳng chào đón tôi nồng nhiệt như tình cảm tôi dành cho nó thì phải.\n"
    "{TAG:0e0028000b00040000cd0000}Bởi vì vừa mới đặt chân tới đây, {TAG:0e000a0001000000}{TAG:0e0028000c00040000cd0000}tôi đã dính ngay trận cảm lạnh khủng khiếp này rồi. {TAG:0e000a00000002002800}{TAG:0e000a000a000000}{TAG:0e0028002c00040000cd0000}HẮT... XÌ!{TAG:0e000a0009000000}{TAG:0e000a00000002002800}\n"
    "{TAG:0e0028000b00040000cd0000}Đợi khi nào tôi lấy lại phong độ thường ngày rồi tụi mình hàn huyên sau nhé, {TAG:0e006e0006000000}."
)

# 38. TalkNNpc_USen/G3_Ot/React/OT_React_First_Acquaintance.msbt.json : 314
# OT: Snooty
# SRC: "{TAG:0e0028002000040000cd0000}Is that you, {TAG:0e006e0003000000}?{TAG:0e000a00000002002800}\n{TAG:0e0028002c00040000cd0000}Achooo!{TAG:0e000a00000002004600} {TAG:0e0028000b00040000cd0000}We met at the {TAG:0e000000030002000100}campsite{TAG:0e00000003000200ffff}.\nYou might not remember.\n{TAG:0e0028002900040000cd0000}In fact, {TAG:0e0073000000020000cd} invited me\nto move here for good when I was\nthere visiting. {TAG:0e000a00000002002800}{TAG:0e0028000600040000cd0000}So we're neighbors{TAG:0e006e0000000000}\n{TAG:0e000a000a000000}{TAG:0e0028002c00040000cd0000}BLAAAAACHOOOIE!{TAG:0e000a0009000000}{TAG:0e000a00000002003200}{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}It's just my luck.{TAG:0e000a0002000000} I finally run into\nyou again,{TAG:0e000a0002000000}{TAG:0e0028000c00040000cd0000} but I've fallen ill.{TAG:0e00000004000000}{TAG:0e0028002b00040000cd0000}Hopefully I'll feel better soon and\nwe can catch up, {TAG:0e006e0006000000}."
rems[("TalkNNpc_USen/G3_Ot/React/OT_React_First_Acquaintance.msbt.json", "314")] = (
    "{TAG:0e0028002000040000cd0000}Cậu đấy à, {TAG:0e006e0003000000}?{TAG:0e000a00000002002800}\n"
    "{TAG:0e0028002c00040000cd0000}Hắt xì!{TAG:0e000a00000002004600} {TAG:0e0028000b00040000cd0000}Hồi trước tụi mình từng gặp nhau ở khu {TAG:0e000000030002000100}cắm trại{TAG:0e00000003000200ffff} đấy.\nCó thể cậu không còn nhớ đâu.\n"
    "{TAG:0e0028002900040000cd0000}Thực ra chính {TAG:0e0073000000020000cd} đã rủ tôi dọn về đây định cư luôn hồi tôi còn ghé chơi đó. {TAG:0e000a00000002002800}"
    "{TAG:0e0028000600040000cd0000}Nên giờ tụi mình là hàng xóm của nhau rồi nè{TAG:0e006e0000000000}\n"
    "{TAG:0e000a000a000000}{TAG:0e0028002c00040000cd0000}HẮT... XÌ... OÀI!{TAG:0e000a0009000000}{TAG:0e000a00000002003200}{TAG:0e00000004000000}"
    "{TAG:0e0028000b00040000cd0000}Đúng là số tôi xui xẻo thật.{TAG:0e000a0002000000} Vừa mới gặp lại cậu,{TAG:0e000a0002000000}{TAG:0e0028000c00040000cd0000} thì tôi lại lăn ra ốm thế này.{TAG:0e00000004000000}"
    "{TAG:0e0028002b00040000cd0000}Hy vọng tôi sẽ sớm khỏe lại để tụi mình ngồi hàn huyên với nhau nhé, {TAG:0e006e0006000000}."
)

# 39. TalkNNpc_USen/G3_Ot/React/OT_React_DIY.msbt.json : 020
# OT: Snooty
# SRC: "{TAG:0e0028002900040000cd0000}Mark my words, {TAG:0e006e0005000000},{TAG:0e000a00000002000d00} if this\nrecipe catches on{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028001500040000cd0000}everyone who's anyone\nis going to want {TAG:0e00320002000000}\n{TAG:0e007d00000002000000}!"
rems[("TalkNNpc_USen/G3_Ot/React/OT_React_DIY.msbt.json", "020")] = (
    "{TAG:0e0028002900040000cd0000}Cứ nhớ lấy lời tôi nói đi, {TAG:0e006e0005000000},{TAG:0e000a00000002000d00} một khi công thức này mà trở thành xu hướng{TAG:0e006e0000000000}{TAG:0e00000004000000}"
    "{TAG:0e0028001500040000cd0000}thì bất cứ ai sành điệu cũng sẽ đều khao khát có được một chiếc {TAG:0e00320002000000}\n"
    "{TAG:0e007d00000002000000} cho mà xem!"
)

# 40. TalkNNpc_USen/B4_Zk/Free/ZK_FreeA_Week.msbt.json : 102_02
# ZK: Smug (tôi - cậu)
# SRC: "{TAG:0e0028000200040000cd0000}On the positive side, I've got a little\ntime to catch up on some reading.{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Gonna curl up with some\n{TAG:0e0087000100020000cd} and a copy of\n{TAG:0e0087000000020000cd}."
rems[("TalkNNpc_USen/B4_Zk/Free/ZK_FreeA_Week.msbt.json", "102_02")] = (
    "{TAG:0e0028000200040000cd0000}Nghĩ theo hướng tích cực thì tôi lại có chút thời gian thảnh thơi để đọc thêm vài cuốn sách hay.{TAG:0e00000004000000}"
    "{TAG:0e0028003100040000cd0000}Tôi sẽ cuộn mình thưởng thức chút {TAG:0e0087000100020000cd} và nhâm nhi một cuốn\n"
    "{TAG:0e0087000000020000cd}."
)

print(f"Items 21-40 processed.")
