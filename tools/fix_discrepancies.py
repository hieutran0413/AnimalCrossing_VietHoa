import json

# Fix Part 1: AN_FreeD_RumorP_Favorite.msbt.json:103_06 and GE_React_Quest_VisitN.msbt.json:001
with open("tools/part1_data.json", "r", encoding="utf-8") as f:
    p1 = json.load(f)

p1["TalkNNpc_USen/G4_An/Free/AN_FreeD_RumorP_Favorite.msbt.json:103_06"] = (
    "{TAG:0e0028000600040000cd0000}Ừ, xem bóng rổ công nhận sướng mắt thật.{TAG:0e000a00000002002800}\n{TAG:0e0028000200040000cd0000}Nhất là đi xem trực tiếp! {TAG:0e000a0002000000}Xem ở nhà\nchẳng thể nào bằng được đâu.{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Được tận mắt chứng kiến, {TAG:0e000a0001000000}ngay trước mặt,{TAG:0e000a0001000000} một cú ném\nba điểm thót tim, hay cả đội phối hợp\núp rổ alley-oop{TAG:0e006e0000000000}{TAG:0e000a0002000000} Ngầu bá cháy!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Rồi tiếng úp rổ uy lực vang dội khắp nhà thi đấu\nkhi khán giả hò reo cuồng nhiệt nữa?{TAG:0e000a00000002002800}\n{TAG:0e0028000700040000cd0000}Phải thế chứ!"
)

p1["TalkNNpc_USen/G2_Ge/React/GE_React_Quest_VisitN.msbt.json:001"] = (
    "{TAG:0e0028003400040000cd0000}Ừm thì{TAG:0e006e0000000000} tớ đã đợi cậu ở nhà tớ\nkiểu như{TAG:0e006e0000000000}{TAG:0e0028003b00040000cd0000} DÀI CẢ CỔ LUÔN Á!{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Thôi nào, {TAG:0e006e0003000000}. Cậu chắc chắn\nđã quên béng vụ tụi mình hẹn đi chơi\nvới nhau rồi,{TAG:0e000a0002000000} phải không? {TAG:0e000a0004000000}{TAG:0e000a0002000000}{TAG:0e0028003900040000cd0000}Chán ghê chưa!{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Cơ mà tớ tha thứ cho cậu đó.{TAG:0e000a0002000000} Ý tớ là,{TAG:0e000a0001000000}{TAG:0e0028001400040000cd0000} chính tớ cũng suốt ngày\nquên xem mình đang phải có mặt ở đâu\nmà lại, {TAG:0e006e0006000000}!\n{TAG:0e0028000d00040000cd0000}Thậm chí lúc này tớ còn chẳng biết mình có đang\nphải có mặt ở chỗ nào khác không nữa cơ{TAG:0e006e0000000000}"
)

with open("tools/part1_data.json", "w", encoding="utf-8") as f:
    json.dump(p1, f, ensure_ascii=False, indent=2)

# Fix Part 2: GE_FreeB_Spot:122, GE_FreeE_Snpc:011, GE_FreeC_FurnitureP_Theme:017, GE_FreeA_AlwaysB:108, GE_GEvent_Harvest:004_03
with open("tools/part2_data.json", "r", encoding="utf-8") as f:
    p2 = json.load(f)

p2["TalkNNpc_USen/G2_Ge/Free/GE_FreeB_Spot.msbt.json:122"] = (
    "{TAG:0e0028002900040000cd0000}Này nhé, {TAG:0e000a0001000000}tớ có một thói quen là\nhay tự tưởng tượng mình là nghệ sĩ nổi tiếng.{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Kiểu như, {TAG:0e000a0001000000}tớ hình dung mình đang vẽ\nnhững bức tranh tuyệt đẹp {TAG:0e000a0001000000}và nặn đất sét\nthành mấy chiếc bình gốm xinh xắn ấy.\nĐôi khi {TAG:0e000a0001000000}{TAG:0e0028003600040000cd0000}tớ ghé thăm {TAG:0e000000030002000100}bảo tàng {TAG:0e00000003000200ffff}chỉ\nđể đi dạo quanh giả vờ mình là một\nnghệ sĩ nổi tiếng lừng danh!\n{TAG:0e0028002900040000cd0000}Cậu thấy đó, bí quyết là{TAG:0e006e0000000000}tự hình dung bản thân\nlà một nghệ sĩ nổi tiếng chính là cách TỐT NHẤT\nđể trở thành một nghệ sĩ nổi tiếng thực thụ.\n{TAG:0e0028002200040000cd0000}Người ta gọi đó là{TAG:0e000a0002000000} \"thuật trực quan hóa\", {TAG:0e000a0002000000}{TAG:0e0028003500040000cd0000}và tớ nghe bảo\nTẤT CẢ các nghệ sĩ hàng đầu đều làm thế cả.{TAG:0e00000004000000}Như là,{TAG:0e000a0001000000}{TAG:0e0028002600040000cd0000} cậu đã ngắm tác phẩm\n{TAG:0e0087000d0002000300} chưa?{TAG:0e00000004000000}Sau ngần ấy lần trực quan hóa, {TAG:0e0028003500040000cd0000}tớ hoàn toàn\ncó thể tự mình tạo ra tác phẩm đó luôn,\n{TAG:0e006e0006000000}."
)

p2["TalkNNpc_USen/G2_Ge/Free/GE_FreeE_Snpc.msbt.json:011"] = (
    "{TAG:0e0028000600040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0003000000}!{TAG:0e000a0003000000} {TAG:0e0028000000040000cd0000}Cậu đã\nđi xem buổi biểu diễn sinh nhật của{TAG:0e000a0002000000} {TAG:0e000000030002000300}K.K.{TAG:0e00000003000200ffff}'s\nchưa nè?\n{TAG:0e0028002500040000cd0000}Đó là sự kiện lộng lẫy dành. Riêng. Cho. Cậu đó.\n{TAG:0e0028002200040000cd0000}Trời ơi, cậu NHẤT ĐỊNH phải đi nếu\nchưa ghé đấy nha, {TAG:0e006e0006000000}!"
)

p2["TalkNNpc_USen/G2_Ge/Free/GE_FreeC_FurnitureP_Theme.msbt.json:017"] = (
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028001600040000cd0000}Tớ cực-{TAG:0e000a0001000000}cực kỳ-{TAG:0e000a0001000000}HOÀN TOÀN{TAG:0e000a0002000000} mê mẩn\n{TAG:0e007d00000002000000} của cậu luôn! {TAG:0e000a0002000000}Trông siêu\nsiêu đáng yêu hình quả trứng luôn á!{TAG:0e000a00000002002800}{TAG:0e0028000600040000cd0000}\n{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028000300040000cd0000}Cứ như ngày nào cũng là Ngày Thỏ\nkhi ở trong căn phòng này vậy đó,\n{TAG:0e006e0006000000}!"
)

p2["TalkNNpc_USen/G2_Ge/Free/GE_FreeA_AlwaysB.msbt.json:108"] = (
    "{TAG:0e0028000300040000cd0000}Mới hôm qua thôi,{TAG:0e000a0001000000} tớ trúng được một chiếc móc khóa\ndưới đáy hộp ngũ cốc nè.{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Hình như là quà tặng kèm của bộ phim,{TAG:0e000a0001000000}\nTam Giác Tình Yêu {TAG:0e00320004000000}{TAG:0e0087000800020000cd}\nDưới Đáy Biển.\nTớ{TAG:0e0028000600040000cd0000} có lẽ sẽ chẳng bao giờ xem phim đó đâu,{TAG:0e000a0001000000}\n{TAG:0e0028000400040000cd0000}nhưng chiếc móc chìa khóa này trông cưng xỉu luôn á."
)

p2["TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_Harvest.msbt.json:004_03"] = (
    "{TAG:0e0028003400040000cd0000}Được rồi, nhớ giữ bí mật này nhé, nhưng\ntớ vừa lén nếm một mẩu bé tí teo của\nmón {TAG:0e0087000300020000cd}.\n{TAG:0e0028001200040000cd0000}Tớ biếế{TAG:0e000a0001000000}ế{TAG:0e000a0001000000}ế{TAG:0e000a0001000000}ế{TAG:0e000a0001000000}t hôm nay là Ngày Lễ Tạ Ơn và tớ\nnên để dành bụng, nhưng tớ chẳng thể\nkiềm lòng nổi!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Cơ mà đừng lo nha. {TAG:0e000a00000002002800}{TAG:0e0028003500040000cd0000}Bụng tớ\nđã hoàn toàn sẵn sàng chén sạch bách mấy món này\nbất cứ lúc nào rồi."
)

with open("tools/part2_data.json", "w", encoding="utf-8") as f:
    json.dump(p2, f, ensure_ascii=False, indent=2)

print("Applied fixes to part1 and part2!")
