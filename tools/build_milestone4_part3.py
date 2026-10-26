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

# 41. TalkNNpc_USen/B4_Zk/Free/ZK_FreeA_ClothesP.msbt.json : 309
# ZK: Smug
rems[("TalkNNpc_USen/B4_Zk/Free/ZK_FreeA_ClothesP.msbt.json", "309")] = (
    "{TAG:0e0028001a00040000cd0000}Chà. {TAG:0e000a00000002002800}Không phải ai cũng có thể diện nổi bộ trang phục nổi bật đến thế đâu.{TAG:0e000a00000002002800} "
    "{TAG:0e0028000700040000cd0000}Cơ mà trông cậu lúc này đúng là CHẤT CHƠI vô cùng, {TAG:0e006e0005000000}!{TAG:0e00000004000000}"
    "{TAG:0e0028003200040000cd0000}Cậu thấy từ đó thế nào?{TAG:0e000a0001000000} Chất chơi ấy?{TAG:0e000a0002000000} Tôi đang cố biến nó thành tiếng lóng thịnh hành đấy."
)

# 42. TalkNNpc_USen/B4_Zk/Conv/ZK_Conv_GE.msbt.json : 002
# ZK: Smug
rems[("TalkNNpc_USen/B4_Zk/Conv/ZK_Conv_GE.msbt.json", "002")] = (
    '{TAG:0e0028001a00040000cd0000}"Ngon"? {TAG:0e000a0001000000}Mỗi chữ "ngon" thôi á? {TAG:0e000a0002000000}Thời buổi nào rồi mà còn dùng từ đơn điệu thế hả?! {TAG:0e000a0002000000}'
    '{TAG:0e0028001200040000cd0000}Phải dùng từ thời thượng lên chứ!{TAG:0e00000004000000}'
    '{TAG:0e0028002600040000cd0000}Phải là mỹ vị nhân gian?{TAG:0e000a0002000000} Hay tuyệt đỉnh ẩm thực?{TAG:0e000a0002000000}\n'
    '{TAG:0e0028003500040000cd0000}Hoặc thậm chí, cậu biết đấy, hương vị thượng hạng say đắm lòng người?'
)

# 43. TalkNNpc_USen/B4_Zk/OneRoom/ZK_Facility_Tailor.msbt.json : 001_01
# ZK: Smug
rems[("TalkNNpc_USen/B4_Zk/OneRoom/ZK_Facility_Tailor.msbt.json", "001_01")] = (
    "{TAG:0e0028002400040000cd0000}Có bộ đồ nào lọt vào mắt xanh của cậu không?{TAG:0e000a0002000000} "
    "{TAG:0e0028002900040000cd0000}Bộ sưu tập thời trang của tụi tôi là đẳng cấp vượt thời gian đấy, sang năm mặc lại trông vẫn sẽ sành điệu như bây giờ thôi!"
)

# 44. TalkNNpc_USen/B4_Zk/Spot/ZK_Spot_Cafe_Amiibo.msbt.json : 401_03
# ZK: Smug
rems[("TalkNNpc_USen/B4_Zk/Spot/ZK_Spot_Cafe_Amiibo.msbt.json", "401_03")] = (
    "{TAG:0e0028002400040000cd0000}Không gian quán cà phê này thi vị thật đấy.{TAG:0e000a0004000000}\n"
    "{TAG:0e0028003100040000cd0000}Tụi mình có thể thoải mái thư giãn và hàn huyên những câu chuyện mà từ trước đến nay chưa từng có dịp chia sẻ. {TAG:0e000a00000002002800}"
    "{TAG:0e0028001400040000cd0000}Ha HA!"
)

# 45. TalkNNpc_USen/B2_Ha/GEvent/HA_GEvent_Countdown.msbt.json : 006
# HA: Jock
rems[("TalkNNpc_USen/B2_Ha/GEvent/HA_GEvent_Countdown.msbt.json", "006")] = (
    "{TAG:0e0028000200040000cd0000}Năm mới sắp gõ cửa rồi này!{TAG:0e000a00000002002800} "
    "{TAG:0e0028003700040000cd0000}Xem ra dù cậu có chạy nhanh đến cỡ nào đi nữa thì bước chân của thời gian cũng sẽ đuổi kịp cậu thôi."
)

# 46. TalkNNpc_USen/B2_Ha/Quest/HA_Quest_CatchFishInsect_End.msbt.json : 204
# HA: Jock
rems[("TalkNNpc_USen/B2_Ha/Quest/HA_Quest_CatchFishInsect_End.msbt.json", "204")] = (
    "{TAG:0e0028002500040000cd0000}Cậu nghĩ mình đủ nhanh nhẹn để chộp được một chú {TAG:0e00320002000000}{TAG:0e007d000200020000cd} sao?{TAG:0e000a0002000000}\n"
    "{TAG:0e0028000000040000cd0000}Hãy chứng minh tài nghệ đi, đối thủ xứng tầm của tớ!{TAG:0e00000004000000}"
    "{TAG:0e0028003700040000cd0000}Cậu sẽ thấy chúng lượn vòng quanh siêu nhanh—như tớ lúc bay tàu lượn ấy.{TAG:0e000a0002000000}\n"
    "Chỉ là ít la hét hơn thôi."
)

# 47. TalkNNpc_USen/B2_Ha/React/HA_React_Missing30.msbt.json : 005_01
# HA: Jock
# SRC: "{TAG:0e0028000700040000cd0000}Yo, {TAG:0e006e0003000000}!{TAG:0e000a0002000000}{TAG:0e0028000600040000cd0000} Haven't\ncaught up with you in a while.{TAG:0e00000004000000}{TAG:0e0028003400040000cd0000}I suppose I could've come by your\nplace to chat{TAG:0e006e0000000000}{TAG:0e000a0002000000} Believe it or not, I'm\nactually kinda shy, {TAG:0e006e0005000000}."
rems[("TalkNNpc_USen/B2_Ha/React/HA_React_Missing30.msbt.json", "005_01")] = (
    "{TAG:0e0028000700040000cd0000}Yo, {TAG:0e006e0003000000}!{TAG:0e000a0002000000}"
    "{TAG:0e0028000600040000cd0000} Lâu lắm rồi tớ với cậu chưa ngồi chuyện trò cùng nhau đấy.{TAG:0e00000004000000}"
    "{TAG:0e0028003400040000cd0000}Đáng lẽ tớ có thể chạy qua nhà cậu để buôn chuyện{TAG:0e006e0000000000}{TAG:0e000a0002000000} "
    "Cơ mà tin hay không tùy cậu chứ thực ra tớ cũng hơi ngại ngùng đấy, {TAG:0e006e0005000000}."
)

# 48. TalkNNpc_USen/B2_Ha/React/HA_React_Missing7.msbt.json : 002_01
# HA: Jock
rems[("TalkNNpc_USen/B2_Ha/React/HA_React_Missing7.msbt.json", "002_01")] = (
    "{TAG:0e0028002000040000cd0000}Ủa? Là {TAG:0e006e0003000000} này!{TAG:0e00000004000000}"
    "{TAG:0e0028000200040000cd0000}Dạo này sao rồi cậu?{TAG:0e000a0002000000} Dạo gần đây tụi mình chưa ngồi chuyện trò cùng nhau nhỉ, {TAG:0e006e0005000000}.{TAG:0e00000004000000}"
    "{TAG:0e0028003600040000cd0000}Hôm nọ tớ thấy cậu đi dạo quanh đảo. {TAG:0e000a0002000000}Trông bước đi của cậu nhún nhảy thoăn thoắt ghê á{TAG:0e006e0000000000}{TAG:0e000a00000002002800}\n"
    "{TAG:0e0028000800040000cd0000}Có phải cậu trốn tập bài rèn chân đúng không đấy?"
)

# 49. TalkNNpc_USen/B3_Ko/Free/KO_FreeB_ItemP.msbt.json : 103
# KO: Cranky
rems[("TalkNNpc_USen/B3_Ko/Free/KO_FreeB_ItemP.msbt.json", "103")] = (
    "{TAG:0e0028001b00040000cd0000}Nhìn nhóc kìa,{TAG:0e000a0002000000} săn được đủ mọi loại bọ luôn ta,{TAG:0e000a0002000000} {TAG:0e006e0003000000}!{TAG:0e00000004000000}"
    "{TAG:0e0028000d00040000cd0000}Dạo gần đây lúc nào bác cũng thấy cháu cầm vợt chạy lăng xăng khắp đảo{TAG:0e000a0002000000} suốt ngày suốt buổi.\n"
    "{TAG:0e0028000700040000cd0000}Kiểu này chắc bác cũng phải nâng cao tay nghề để không chịu thua kém nhóc mới được,{TAG:0e000a0002000000} {TAG:0e006e0005000000}!{TAG:0e0028000600040000cd0000}"
)

# 50. TalkNNpc_USen/B3_Ko/Free/KO_FreeA_Questions.msbt.json : 002
# KO: Cranky
# SRC: "{TAG:0e0028001a00040000cd0000}Oh yeah? {TAG:0e000a0001000000}That's not the answer\nI was expectin'.{TAG:0e000a0002000000} {TAG:0e0028001400040000cd0000}Gahaha!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}See, I'm not a huge fan of\nveggies myself.{TAG:0e00000004000000}{TAG:0e0028003700040000cd0000}I try to eat the amount they say\nyou should, but I always end up\nwith extras on the plate.\n{TAG:0e0028001200040000cd0000}I'll be stuck eatin' veggies for the\nrest of my life if I ever wanna\ncatch up{TAG:0e006e0000000000}"
rems[("TalkNNpc_USen/B3_Ko/Free/KO_FreeA_Questions.msbt.json", "002")] = (
    "{TAG:0e0028001a00040000cd0000}Thế cơ à? {TAG:0e000a0001000000}Câu trả lời đó hơi nằm ngoài dự tính của bác đấy.{TAG:0e000a0002000000} "
    "{TAG:0e0028001400040000cd0000}Khà khà khà!{TAG:0e00000004000000}"
    "{TAG:0e0028002900040000cd0000}Thấy chưa, bản thân bác vốn chẳng ưa rau củ chút nào.{TAG:0e00000004000000}"
    "{TAG:0e0028003700040000cd0000}Bác cũng ráng ăn cho đủ lượng người ta khuyến nghị đấy chứ, nhưng lần nào ăn xong trên đĩa cũng còn thừa lại một đống.\n"
    "{TAG:0e0028001200040000cd0000}Kiểu này mà muốn ăn bù lại cho đủ số rau còn nợ thì chắc cả phần đời còn lại bác chỉ có nước cắm mặt gặm rau mất{TAG:0e006e0000000000}"
)

# 51. TalkNNpc_USen/B3_Ko/Conv/KO_Conv_GE.msbt.json : 107
# KO to GE: Cranky
# SRC: "{TAG:0e0028001300040000cd0000}I lost you around the part about\ngettin' with the times,{TAG:0e000a0002000000} {TAG:0e006e0005000000},{TAG:0e000a0002000000}\nbut {TAG:0e0028001200040000cd0000}I sure am sorry I asked{TAG:0e000a0001000000}{TAG:0e006e0000000000}"
rems[("TalkNNpc_USen/B3_Ko/Conv/KO_Conv_GE.msbt.json", "107")] = (
    "{TAG:0e0028001300040000cd0000}Tai già này bắt đầu lùng bùng từ cái đoạn cháu bảo phải theo kịp thời đại rồi đấy,{TAG:0e000a0002000000} {TAG:0e006e0005000000},{TAG:0e000a0002000000}\n"
    "nhưng {TAG:0e0028001200040000cd0000}bác thật sự ân hận vì đã lỡ mở mồm hỏi cháu rồi đấy{TAG:0e000a0001000000}{TAG:0e006e0000000000}"
)

# 52. TalkNNpc_USen/B3_Ko/OneRoom/KO_Facility_Hospital.msbt.json : 201_03
# KO: Cranky
# SRC: "{TAG:0e001400020002000ecd}{TAG:0e0028002500040000cd0000}You gotta learn to pipe up when\nyou're not feelin' well.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}If folks knew what was going on,{TAG:0e000a0002000000} {TAG:0e0028002400040000cd0000}you\nmight could've saved yourself a trip\nhere, {TAG:0e006e0006000000}!"
rems[("TalkNNpc_USen/B3_Ko/OneRoom/KO_Facility_Hospital.msbt.json", "201_03")] = (
    "{TAG:0e001400020002000ecd}{TAG:0e0028002500040000cd0000}Cháu phải học cách lên tiếng mỗi khi trong người cảm thấy không khỏe chứ.{TAG:0e00000004000000}"
    "{TAG:0e0028000000040000cd0000}Nếu mọi người biết sớm tình hình,{TAG:0e000a0002000000} {TAG:0e0028002400040000cd0000}thì cháu đâu cần phải lặn lội tới tận trạm xá này làm gì, {TAG:0e006e0006000000}!"
)

# 53. TalkNNpc_USen/B3_Ko/OneRoom/KO_Facility_Hospital.msbt.json : 205_03
# KO: Cranky
# SRC: "{TAG:0e0014000200020006cd}{TAG:0e0028002500040000cd0000}You gotta learn to pipe up when\nyou're not feelin' well.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}If folks know what's going on,{TAG:0e000a0002000000} {TAG:0e0028002400040000cd0000}you\nmight save yourself a trip here!"
rems[("TalkNNpc_USen/B3_Ko/OneRoom/KO_Facility_Hospital.msbt.json", "205_03")] = (
    "{TAG:0e0014000200020006cd}{TAG:0e0028002500040000cd0000}Cháu phải học cách lên tiếng mỗi khi trong người cảm thấy không khỏe chứ.{TAG:0e00000004000000}"
    "{TAG:0e0028000000040000cd0000}Nếu mọi người biết sớm tình hình,{TAG:0e000a0002000000} {TAG:0e0028002400040000cd0000}thì cháu đâu cần phải lặn lội tới tận trạm xá này làm gì!"
)

# 54. TalkNNpc_USen/B3_Ko/OneRoom/KO_Spot_WherearenGarden.msbt.json : 116
# KO: Cranky
# SRC: "{TAG:0e0028000600040000cd0000}Sounds grand!{TAG:0e000a0002000000} Nothin' to it but to\nbreak the news, then.{TAG:0e000a00000002002800} {TAG:0e0028000d00040000cd0000}I wonder how\n{TAG:0e0073000100020000cd}'s gonna take it{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}You head on back, kiddo.{TAG:0e000a0002000000} I'll catch up\nto you in a bit."
rems[("TalkNNpc_USen/B3_Ko/OneRoom/KO_Spot_WherearenGarden.msbt.json", "116")] = (
    "{TAG:0e0028000600040000cd0000}Nghe tuyệt đấy!{TAG:0e000a0002000000} Giờ chỉ còn việc đi báo tin thôi.{TAG:0e000a00000002002800} "
    "{TAG:0e0028000d00040000cd0000}Không biết {TAG:0e0073000100020000cd} sẽ phản ứng thế nào đây{TAG:0e006e0000000000}{TAG:0e00000004000000}"
    "{TAG:0e0028002500040000cd0000}Cháu cứ quay lại trước đi nhé, nhóc.{TAG:0e000a0002000000} Lát nữa bác sẽ theo sau cháu ngay."
)

# 55. TalkNNpc_USen/B3_Ko/HotelGuest/KO_HotelGuest.msbt.json : 1403_03
# KO: Cranky
# SRC: "{TAG:0e0028001200040000cd0000}All that walkin' around earlier musta\ncaught up with me.{TAG:0e000a0003000000} But{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028003a00040000cd0000}I've still\ngot plenty of gas in the tank{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Stick around, {TAG:0e006e0006000000}. Help me\nwake up."
rems[("TalkNNpc_USen/B3_Ko/HotelGuest/KO_HotelGuest.msbt.json", "1403_03")] = (
    "{TAG:0e0028001200040000cd0000}Cả buổi đi bộ loanh quanh hồi nãy chắc làm cái thân già này mỏi rã rời rồi.{TAG:0e000a0003000000} Nhưng{TAG:0e006e0000000000}{TAG:0e000a0002000000}"
    "{TAG:0e0028003a00040000cd0000}bác vẫn còn tràn đầy năng lượng lắm đấy nhé{TAG:0e006e0000000000}{TAG:0e00000004000000}"
    "{TAG:0e0028000600040000cd0000}Ở lại chơi với bác một lúc đi, {TAG:0e006e0006000000}. Nói chuyện cho bác tỉnh cả người nào."
)

# 56. TalkNNpc_USen/B3_Ko/React/KO_React_GEvent_Quest.msbt.json : 001
# KO: Cranky
# SRC: "{TAG:0e0028001a00040000cd0000}Whoa, looks like you're catchin'\nlotsa bugs! {TAG:0e000a0001000000}{TAG:0e0028002800040000cd0000}Don't slow down!"
rems[("TalkNNpc_USen/B3_Ko/React/KO_React_GEvent_Quest.msbt.json", "001")] = (
    "{TAG:0e0028001a00040000cd0000}Chà chà, có vẻ cháu săn được nhiều bọ ghê nhỉ! {TAG:0e000a0001000000}"
    "{TAG:0e0028002800040000cd0000}Cứ giữ vững phong độ thế nhé!"
)

# 57. TalkNNpc_USen/B3_Ko/React/KO_React_Talkative.msbt.json : 001
# KO: Cranky
rems[("TalkNNpc_USen/B3_Ko/React/KO_React_Talkative.msbt.json", "001")] = (
    "{TAG:0e0028001200040000cd0000}Thông cảm cho bác nhé nhóc.{TAG:0e000a0002000000} Giờ bác cạn vốn chuyện phiếm để tán gẫu rồi. {TAG:0e000a0002000000}Lúc khác tụi mình lại nói chuyện tiếp nhé, được không?"
)

# 58. TalkNNpc_USen/B3_Ko/React/KO_React_First_Acquaintance.msbt.json : 003
# KO: Cranky
# SRC: "{TAG:0e0028001b00040000cd0000}There you are!{TAG:0e000a00000002002800} {TAG:0e0028003600040000cd0000}I was just startin' to\nworry{TAG:0e000a0002000000} you might be avoidin' me.{TAG:0e00000004000000}{TAG:0e0028003400040000cd0000}Been hopin' to catch up,{TAG:0e000a0002000000} since it was\nyour invite that made me decide to\npick up and move here{TAG:0e000a0002000000} to begin with.\n{TAG:0e0028000600040000cd0000}Great seein' you again,{TAG:0e000a0002000000} {TAG:0e006e0005000000}."
rems[("TalkNNpc_USen/B3_Ko/React/KO_React_First_Acquaintance.msbt.json", "003")] = (
    "{TAG:0e0028001b00040000cd0000}Cháu đây rồi!{TAG:0e000a00000002002800} {TAG:0e0028003600040000cd0000}Bác đang bắt đầu lo{TAG:0e000a0002000000} là cháu tránh mặt bác đấy.{TAG:0e00000004000000}"
    "{TAG:0e0028003400040000cd0000}Bác cứ ngóng đợi mãi dịp gặp lại cháu để trò chuyện,{TAG:0e000a0002000000} bởi vì ban đầu chính lời mời của cháu đã khiến bác quyết định thu dọn chuyển qua đây sống mà{TAG:0e000a0002000000}.\n"
    "{TAG:0e0028000600040000cd0000}Rất vui được gặp lại cháu nhé,{TAG:0e000a0002000000} {TAG:0e006e0005000000}."
)

# 59. TalkNNpc_USen/B3_Ko/React/KO_React_First_Acquaintance.msbt.json : 013
# KO: Cranky
rems[("TalkNNpc_USen/B3_Ko/React/KO_React_First_Acquaintance.msbt.json", "013")] = (
    "{TAG:0e0028001b00040000cd0000}Ồ! {TAG:0e000a0001000000}{TAG:0e00320003000000}{TAG:0e006e0003000000}! Rất vui\nđược gặp lại cháu nhé!{TAG:0e000a0002000000} "
    "{TAG:0e0028002200040000cd0000}Là bác đây mà,{TAG:0e000a0001000000} {TAG:0e006e000a000000}.\n{TAG:0e000a0001000000}Đến từ {TAG:0e0073000200020000cd} nè.\n"
    "{TAG:0e0028003500040000cd0000}{TAG:0e00320003000000}{TAG:0e0073000000020000cd} cứ khen nức nở nơi này suốt. {TAG:0e000a0001000000}Cứ như muốn nài nỉ bác dọn về đây sống vậy.\n"
    "{TAG:0e0028000500040000cd0000}Nên bác mới lặn lội sang đây để xem có gì mà ai nấy đều xôn xao đến thế!{TAG:0e00000004000000}"
    "{TAG:0e0028001200040000cd0000}Ước gì tụi mình có dịp ngồi hàn huyên sớm hơn.{TAG:0e000a00000002002800}\n"
    "Nhưng giờ tụi mình là hàng xóm rồi,{TAG:0e000a0001000000} {TAG:0e0028000200040000cd0000}thể nào bác cháu mình cũng sẽ còn chạm mặt nhau dài dài!"
)

# 60. TalkNNpc_USen/B3_Ko/React/KO_React_First_Acquaintance.msbt.json : 401
# KO: Cranky
rems[("TalkNNpc_USen/B3_Ko/React/KO_React_First_Acquaintance.msbt.json", "401")] = (
    "{TAG:0e0028002200040000cd0000}Chào cháu nhé,{TAG:0e000a0001000000} {TAG:0e006e0003000000}. {TAG:0e000a0001000000}\n"
    "Đoán xem nào!{TAG:0e000a0002000000} {TAG:0e0028000200040000cd0000}Bác vừa chuyển về lại hòn đảo {TAG:0e006e0008000000} thân thương ngày nào rồi đấy!\n"
    "{TAG:0e0028000000040000cd0000}Cũng lâu lắm rồi hai bác cháu mình chưa có dịp ngồi lại hàn huyên tâm sự cùng nhau.{TAG:0e000a0002000000}"
    "{TAG:0e0028001500040000cd0000} Bác đang rất nóng lòng muốn được gặp lại và chia sẻ bao nhiêu chuyện với cháu đây!\n"
    "{TAG:0e0028000000040000cd0000}Bác vẫn còn một đống đồ đạc phải thu dọn sắp xếp.{TAG:0e000a0002000000}\n"
    "Nhưng đến ngày mai là, {TAG:0e000a0001000000}{TAG:0e0028000200040000cd0000}bác sẽ sẵn sàng mở cửa đón khách đến chơi nhà rồi, {TAG:0e006e0006000000}."
)

print(f"Items 41-60 processed.")
