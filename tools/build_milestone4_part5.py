#!/usr/bin/env python3
import json, re

TAG_REGEX = re.compile(r"\{TAG:[0-9a-fA-F]+\}")

rems = {}

# 86. TalkSNpc_USen/plk/SP_plk_HotelGuest.msbt.json : 201_04
# Phyllis: xưng tôi - gọi quý khách/bạn
rems[("TalkSNpc_USen/plk/SP_plk_HotelGuest.msbt.json", "201_04")] = (
    "{TAG:0e0028002900040000cd0000}Mỗi lần trả phòng khách sạn, tôi luôn cố gắng\n"
    "dọn dẹp lại căn phòng cho ngăn nắp y như\n"
    "lúc mới tới{TAG:0e006e0000000000}{TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000} Đó là một thói quen tốt.{TAG:0e00000004000000}"
    "{TAG:0e0028003700040000cd0000}Hình như ở gian bếp nhà mình tôi cũng hay sắp đặt gọn gàng như thế.{TAG:0e000a00000002002800}"
    "{TAG:0e0028000600040000cd0000} Tính tôi vốn vậy rồi, biết sao được."
)

# 87. TalkSNpc_USen/kpm/SP_kpm.msbt.json : 602_05_02
# Kapp'n: chú - cháu/nhóc
rems[("TalkSNpc_USen/kpm/SP_kpm.msbt.json", "602_05_02")] = (
    "Khi khách trả phòng rồi,{TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000} chú sẽ vào\n"
    "và {TAG:0e000000030002000100}thu dọn sạch sẽ mọi thứ trong phòng{TAG:0e00000003000200ffff}."
)

# 88. TalkSNpc_USen/kpm/SP_kpm.msbt.json : 7305_01_01
# Kapp'n: chú - cháu/nhóc
rems[("TalkSNpc_USen/kpm/SP_kpm.msbt.json", "7305_01_01")] = (
    "Khi khách trả phòng rồi,{TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000} chú sẽ vào\n"
    "và {TAG:0e000000030002000100}thu dọn sạch sẽ mọi thứ trong phòng{TAG:0e00000003000200ffff}."
)

# 89. TalkNNpc_USen/B4_Zk/Free/ZK_FreeD_RumorP_Favorite.msbt.json : 107_03
# ZK: Smug (tôi - cậu)
rems[("TalkNNpc_USen/B4_Zk/Free/ZK_FreeD_RumorP_Favorite.msbt.json", "107_03")] = (
    "{TAG:0e0028002500040000cd0000}Cũng hợp lý đấy chứ, {TAG:0e006e0005000000}.{TAG:0e00000004000000}"
    "{TAG:0e0028000d00040000cd0000}Tôi đoán cậu là tuýp người thích sống cho trọn vẹn hiện tại và đích thân trải nghiệm mọi thứ.\n"
    "{TAG:0e0028000500040000cd0000}Còn tôi á?{TAG:0e000a00000002002800} Tôi thì luôn nhìn xa trông rộng về tương lai.\n"
    "{TAG:0e0028000700040000cd0000}Không thế thì làm sao tôi đón đầu được trào lưu bùng nổ tiếp theo chứ?"
)

# 90. TalkNNpc_USen/B3_Ko/React/KO_React_LookingUp.msbt.json : 006_02
# KO: Cranky (bác - cháu)
rems[("TalkNNpc_USen/B3_Ko/React/KO_React_LookingUp.msbt.json", "006_02")] = (
    "{TAG:0e0028000d00040000cd0000}Xưa nay người ta chỉ toàn thấy mỗi mặt trước của mặt trăng thôi.{TAG:0e000a0003000000} "
    "Đã ai trong chúng ta {TAG:0e0028003900040000cd0000}từng\ntận mắt nhìn thấy mặt sau của nó đâu chứ.\n"
    "{TAG:0e0028000500040000cd0000}Mà bác cũng chẳng trách nó vì muốn giấu nhẹm mặt sau đi làm gì.{TAG:0e000a0003000000} "
    "{TAG:0e0028003b00040000cd0000}Giữ kẽ vậy cũng là khôn ngoan đấy chứ."
)

# 91. TalkNNpc_USen/B3_Ko/React/KO_React_LookingUp.msbt.json : 004_02
# KO: Cranky (bác - cháu)
rems[("TalkNNpc_USen/B3_Ko/React/KO_React_LookingUp.msbt.json", "004_02")] = (
    "{TAG:0e0028000600040000cd0000}Cảnh tượng tráng lệ thật đấy, phải không nhóc?\n"
    "Đẹp đến mức làm bác nghẹt cả thở.{TAG:0e000a0002000000}\n"
    "{TAG:0e0028000b00040000cd0000}Cơ mà già rồi, bác vẫn cần giữ hơi để thở chứ lị{TAG:0e006e0000000000}"
)

# 92. TalkNNpc_USen/B4_Zk/Conv/ZK_Conv_BO.msbt.json : 003
# ZK: Smug (tôi - cậu)
rems[("TalkNNpc_USen/B4_Zk/Conv/ZK_Conv_BO.msbt.json", "003")] = (
    "{TAG:0e0028002500040000cd0000}Được rồi, quay lại vấn đề chính nào!{TAG:0e000a00000002002800}"
    "{TAG:0e0028000d00040000cd0000} {TAG:0e0014000300020005cd}Trước hết, điều đầu tiên chúng ta cần nâng cấp chính là diện mạo tổng thể của cậu.\n"
    "{TAG:0e0028002600040000cd0000}Cậu định truyền tải thông điệp gì qua bộ đồ này đây?{TAG:0e000a0002000000}"
    "{TAG:0e0028002700040000cd0000} Nó chẳng hề toát lên vẻ \"Tôi là một chàng trai tự tin và phong độ ngời ngời\" tí nào cả.\n"
    "{TAG:0e0028000d00040000cd0000}Theo tôi, cậu nên bắt đầu bằng chiếc áo len ôm sát và đắt đỏ nhất mà cậu có thể chui đầu vào.\n"
    "Và sau đó{TAG:0e006e0000000000}{TAG:0e0028001b00040000cd0000}khoét tầm năm hay sáu cái lỗ rách lên áo. {TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000}Thế mới chứng tỏ được là cậu rất mộc mạc, giản dị chứ."
)

# 93. TalkSNpc_USen/owl/SP_owl_01_MuseumTent.msbt.json : 012
# Blathers: tôi - bạn / quý khách
rems[("TalkSNpc_USen/owl/SP_owl_01_MuseumTent.msbt.json", "012")] = (
    "{TAG:0e0028002900040000cd0000}Giờ đây, vì công trình xây dựng {TAG:0e000000030002000100}bảo tàng{TAG:0e00000003000200ffff}\n"
    "sẽ khởi công vào ngày mai,{TAG:0e000a00000002000d00} nên tôi phải thu dọn\n"
    "lều tạm này trong chốc lát.{TAG:0e000a0002000000}{TAG:0e0028002700040000cd0000} Nhưng bạn đừng bận tâm!\n"
    "Ngay khi {TAG:0e000000030002000100}bảo tàng {TAG:0e00000003000200ffff}mở cửa, {TAG:0e0028000200040000cd0000}tôi sẽ\n"
    "tiếp tục hân hạnh đón nhận những hiện vật quyên góp từ\n"
    "những cư dân {TAG:0e006e0021000000} đầy lòng hảo tâm."
)

# 94. TalkNNpc_USen/B1_Bo/GEvent/BO_GEvent_BirthdayN_G.msbt.json : 001
# BO: Lazy (tớ - cậu)
rems[("TalkNNpc_USen/B1_Bo/GEvent/BO_GEvent_BirthdayN_G.msbt.json", "001")] = (
    "{TAG:0e0028000200040000cd0000}Ngôi sao của ngày hôm nay\n"
    "chính là {TAG:0e0073000100020000cd}!{TAG:0e00000004000000}{TAG:0e0028000400040000cd0000}Tớ mê tiệc sinh nhật lắm. {TAG:0e000a0002000000}Tớ thích nhất là ăn bánh kem!\n"
    "{TAG:0e000a0004000000}{TAG:0e0028003100040000cd0000}Rồi chén tiếp miếng thứ hai.{TAG:0e000a0004000000}\n"
    "Sau đó là miếng thứ ba. {TAG:0e000a0002000000}Rồi miếng thứ tư nữa!{TAG:0e00000004000000}{TAG:0e0028003300040000cd0000}Xong rồi, cậu biết đấy, còn có phần thừa của mọi người để lại nữa chứ{TAG:0e006e0000000000}{TAG:0e000a00000002002800}{TAG:0e0028000000040000cd0000}"
)

# 95. TalkNNpc_USen/B3_Ko/React/KO_React_First_Stranger.msbt.json : 502_03
# KO: Cranky (bác - cháu)
rems[("TalkNNpc_USen/B3_Ko/React/KO_React_First_Stranger.msbt.json", "502_03")] = (
    "{TAG:0e0028002000040000cd0000}Hử?{TAG:0e000a0002000000} Chà chà!{TAG:0e000a00000002002800} Hình như hai ta chưa từng gặp nhau bao giờ nhỉ.{TAG:0e000a00000002001e00} "
    "{TAG:0e0028002200040000cd0000}Bác là {TAG:0e006e000a000000}.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Và bác tự hào là cư dân của đảo {TAG:0e006e0008000000} được...{TAG:0e000a0002000000} để xem nào{TAG:0e000a0001000000}{TAG:0e006e0000000000}\n"
    "{TAG:0e0028002500040000cd0000}cũng phải đôi ba hôm rồi đấy.{TAG:0e000a0002000000}{TAG:0e00000004000000}"
    "{TAG:0e0028000600040000cd0000}Thôi,{TAG:0e000a0002000000} bác phải đi tập xua mấy đứa lăng xăng ra khỏi bãi cỏ nhà bác đây.{TAG:0e000a00000002001e00} Khi nào rảnh rỗi muốn buôn chuyện với một lão già khó tính này,{TAG:0e000a0002000000} thì cứ tạt qua chơi nhé!"
)

# 96. TalkNNpc_USen/B3_Ko/React/KO_React_First_Stranger.msbt.json : 302_03
# KO: Cranky (bác - cháu)
rems[("TalkNNpc_USen/B3_Ko/React/KO_React_First_Stranger.msbt.json", "302_03")] = (
    "{TAG:0e0028002400040000cd0000}Chà, rất vui được gặp cháu nhé.{TAG:0e000a0002000000}\n"
    "Bác tên là {TAG:0e006e000a000000}.{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Cháu biết {TAG:0e0073000000020000cd} đúng không?{TAG:0e000a0002000000}\n"
    "Một người bạn tốt bụng đấy. {TAG:0e000a0002000000}Hồi trước hai bác cháu có ngồi trò chuyện rôm rả ở {TAG:0e000000030002000100}khu cắm trại{TAG:0e00000003000200ffff}.{TAG:0e00000004000000}"
    "{TAG:0e0028000200040000cd0000}Chắc bác tạo được ấn tượng tốt đẹp lắm.{TAG:0e000a0002000000}\n"
    "Nên được rủ dọn về đây sống cái rụp luôn, {TAG:0e006e0005000000}!{TAG:0e00000004000000}"
    "{TAG:0e0028003600040000cd0000}Mà nói thật lòng nhé. {TAG:0e000a0002000000}Nơi này đẹp tuyệt vời đến mức không rủ khéo bác cũng tự tìm đến đây sống thôi!{TAG:0e00000004000000}"
    "{TAG:0e0028002900040000cd0000}Ý bác là, bạn bè hay hàng xóm của {TAG:0e0073000000020000cd} thì cũng đều là bạn của bác cả.{TAG:0e0028000100040000cd0000}{TAG:0e00000004000000}"
    "Và bác tin là rồi hai bác cháu mình sẽ thân thiết với nhau sớm thôi.{TAG:0e000a00000002002800} "
    "{TAG:0e0028000700040000cd0000}Thực lòng bác rất mong đợi điều đó đấy!"
)

# 97. TalkSys_USen/SYS_Museum_Art.msbt.json : art_12535_1
# Art description
rems[("TalkSys_USen/SYS_Museum_Art.msbt.json", "art_12535_1")] = (
    "Một phiến đá được tìm thấy tại Rosetta, Ai Cập\n"
    "vào năm 1799. Phiến đá đã đóng góp to lớn vào nỗ lực giải mã\n"
    "chữ tượng hình Ai Cập cổ đại.{TAG:0e00000004000000}Các văn bản gần như đồng nhất được khắc bằng\n"
    "chữ tượng hình ở phần trên cùng, tiếp theo là chữ Demotic (chữ Ai Cập bình dân), và cuối cùng là chữ Hy Lạp."
)

# 98. TalkSNpc_USen/poo/SP_poo_Spot_WherearenGarden.msbt.json : 110_01
# Leif: mình - bạn
rems[("TalkSNpc_USen/poo/SP_poo_Spot_WherearenGarden.msbt.json", "110_01")] = (
    "{TAG:0e0028002400040000cd0000}Vậy nhé. Khi nào cần gì thì bạn cứ gọi mình một tiếng nha."
)

# 99. TalkNNpc_USen/G4_An/Free/AN_FreeA_First01.msbt.json : 017
# AN: Sisterly (chị - cưng/em)
rems[("TalkNNpc_USen/G4_An/Free/AN_FreeA_First01.msbt.json", "017")] = (
    "{TAG:0e0028002000040000cd0000}Mưa đang trút nước xối xả luôn ấy{TAG:0e006e0000000000}{TAG:0e000a0002000000} "
    "{TAG:0e0028003700040000cd0000}Có khi cưng phải nói thật to thì chị mới nghe thấy được đấy, {TAG:0e006e0005000000}!"
)

# 100. TalkNNpc_USen/G4_An/Free/AN_FreeA_First02.msbt.json : 017
# AN: Sisterly (chị - cưng/em)
rems[("TalkNNpc_USen/G4_An/Free/AN_FreeA_First02.msbt.json", "017")] = (
    "{TAG:0e0028002000040000cd0000}Mưa đang trút nước xối xả luôn ấy{TAG:0e006e0000000000}{TAG:0e000a0002000000} "
    "{TAG:0e0028003700040000cd0000}Có khi cưng phải nói thật to thì chị mới nghe thấy được đấy, {TAG:0e006e0005000000}!"
)

# 101. TalkNNpc_USen/G4_An/OneRoom/AN_Facility_Cafe.msbt.json : 001_04
# AN: Sisterly (chị - cưng/em)
rems[("TalkNNpc_USen/G4_An/OneRoom/AN_Facility_Cafe.msbt.json", "001_04")] = (
    "{TAG:0e0014000200020006cd}{TAG:0e0028002400040000cd0000}Cần gì thì cứ ới to lên một tiếng nhé!{TAG:0e000a0002000000} "
    "Rồi cứ mặc kệ mấy ánh mắt liếc xéo khó chịu của mọi người xung quanh đi.{TAG:0e000a0002000000} {TAG:0e0028001400040000cd0000}Oa ha ha!"
)

# 102. TalkNNpc_USen/B3_Ko/Free/KO_FreeB_Spot.msbt.json : 120
# KO: Cranky (bác - cháu)
rems[("TalkNNpc_USen/B3_Ko/Free/KO_FreeB_Spot.msbt.json", "120")] = (
    "{TAG:0e0028000600040000cd0000}Hôm nọ bác ghé qua {TAG:0e000000030002000100}bảo tàng{TAG:0e00000003000200ffff}, và thấy một bé {TAG:0e0087000d0002000100}{TAG:0e006e0000000000}.\n"
    "{TAG:0e0028000d00040000cd0000}Thế là bác mới ngẫm nghĩ lại.{TAG:0e000a0002000000} Hồi còn trẻ trai, bác thừa sức dùng tay không bắt gọn một con như thế.\n"
    "{TAG:0e0028002700040000cd0000}Nhưng giờ già đầu rồi, khéo có con nào vô tình đậu lên người là bác hét toáng lên mất. {TAG:0e000a0002000000}{TAG:0e0028001200040000cd0000}Nghĩ cũng tức cười thật, {TAG:0e006e0005000000}."
)

# 103. TalkNNpc_USen/B3_Ko/Quest/KO_Quest_VisitN_Trade.msbt.json : 012
# KO: Cranky (bác - cháu)
rems[("TalkNNpc_USen/B3_Ko/Quest/KO_Quest_VisitN_Trade.msbt.json", "012")] = (
    "{TAG:0e0028001200040000cd0000}Không sao đâu nhóc. {TAG:0e000a0002000000}Khi nào đổi ý thì cứ gọi bác một tiếng nhé, {TAG:0e006e0005000000}!"
)

# 104. TalkNNpc_USen/G2_Ge/Free/GE_FreeA_First02.msbt.json : 007
# GE: Peppy (tớ - cậu)
rems[("TalkNNpc_USen/G2_Ge/Free/GE_FreeA_First02.msbt.json", "007")] = (
    "{TAG:0e0028000700040000cd0000}{TAG:0e000a0002000000}Tớ đang đi dạo đêm khuya để thử cảm giác rùng rợn đây.{TAG:0e000a00000002002800}\n"
    "Từ nãy tới giờ chưa thấy đáng sợ lắm,{TAG:0e000a0002000000}{TAG:0e0028001400040000cd0000} nhưng có biến một cái là cậu sẽ nghe tiếng tớ hét toáng lên cho mà xem!"
)

print(f"Items 86-104 processed: {len(rems)} items.")
