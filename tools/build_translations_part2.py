# Part 2: All 66 totes items
import json

MAP = {}

MAP["TalkNNpc_USen/G1_Fu/Conv/FU_Conv_GE.msbt.json:102"] = (
    "{TAG:0e0028003b00040000cd0000}Rõ ràng rồi,{TAG:0e000a0002000000} làm như bí ẩn gì to tát lắm không bằng{TAG:0e000a0001000000}{TAG:0e006e0000000000}{TAG:0e0028000000040000cd0000}\nTớ sắp sửa trở thành ngôi sao tầm cỡ luôn đó.{TAG:0e000a0003000000} Kiểu siêu sao\nnhạc pop{TAG:0e000a0002000000} {TAG:0e0028001800040000cd0000}mà {TAG:0e0028001600040002cd0000}nhìn đâu cũng thấy mặt ấy!"
)

MAP["TalkNNpc_USen/G2_Ge/Free/GE_FreeC_FurnitureP_Genre.msbt.json:028"] = (
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}Đó có phải là{TAG:0e006e0000000000}{TAG:0e0028001a00040000cd0000} ảnh CỦA TỚ không?!{TAG:0e000a0002000000} *HÁ HỐC MỒM!*{TAG:0e000a0001000000}\nTớ biết ngay mà!{TAG:0e000a0001000000} {TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}Tớ biết cậu là người hâm mộ\ncủa tớ mà, {TAG:0e006e0003000000}!{TAG:0e00000004000000}{TAG:0e0028003200040000cd0000}Oa.{TAG:0e000a0001000000} Tớ đang đứng trước mặt người hâm mộ\ncuồng nhiệt nhất của mình nè!{TAG:0e000a0002000000} {TAG:0e0028002000040000cd0000}Tốt nhất tớ không nên làm trò gì\nkỳ quặc mới được{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028001300040000cd0000}Đ-đây, tớ đây nè.{TAG:0e000a0002000000} Đang tỏ ra CỰC KỲ bình thường nha.{TAG:0e000a0002000000}\nSiêu siêu chuẩn mực luôn.{TAG:0e000a0002000000} Là tớ đó.{TAG:0e000a0002000000}\n{TAG:0e0028002b00040000cd0000}Ừm.{TAG:0e000a0002000000} Tớ, ừm{TAG:0e006e0000000000} tớ{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000c00040000cd0000}PHÙ!{TAG:0e000a0003000000} Căng thẳng quá đi mất.{TAG:0e000a0002000000} {TAG:0e0028000000040000cd0000}Có lẽ\nsức hút của tớ quá lớn để có thể kìm nén\nlại trong lòng rồi, {TAG:0e006e0005000000}!"
)

MAP["TalkNNpc_USen/G2_Ge/Free/GE_FreeC_FurnitureP_Genre.msbt.json:040"] = (
    "{TAG:0e001400020002000acd}{TAG:0e0028002000040000cd0000}{TAG:0e00320003000000}{TAG:0e00320001000000}{TAG:0e007d00000002000000}?!\nTrời ơi! Trông ngon muốn xỉu luôn!{TAG:0e00000004000000}{TAG:0e0014000200020009cd}Cậu tự nấu món này hả? {TAG:0e0028000400040000cd0000}Mùi thơm\nngon đỉnh của chóp luôn á, {TAG:0e006e0003000000}!"
)

MAP["TalkNNpc_USen/G2_Ge/Free/GE_FreeB_Furniture_Genre.msbt.json:028"] = (
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028001b00040000cd0000}Ôi.{TAG:0e000a0001000000} Trời.{TAG:0e000a0001000000} Đất ơi.{TAG:0e000a0002000000} Nhìn bức ảnh kìa!{TAG:0e000a0002000000}\nSIÊU SAO nào đây ta?{TAG:0e000a0002000000}{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028000700040000cd0000}Đùa tí thôi!{TAG:0e000a0001000000} Tớ biết là tớ rồi.{TAG:0e000a0002000000} Sự tự tin\nlà quan trọng nhất, nên tớ phải là người hâm mộ\nlớn nhất của chính mình chứ{TAG:0e006e0000000000}{TAG:0e000a0002000000} {TAG:0e0028000e00040000cd0000}Mệt mỏi ghê.{TAG:0e00000004000000}{TAG:0e001400020002000acd}Ai đã đặt bức ảnh này ở đây thế nhỉ?{TAG:0e000a0002000000}\n{TAG:0e0028000400040000cd0000}CHẮC CHẮN được tuyển làm quản lý hình ảnh cho tớ luôn!"
)

MAP["TalkNNpc_USen/G2_Ge/Free/GE_FreeD_RumorP_Favorite.msbt.json:031_103"] = (
    "{TAG:0e0028001500040000cd0000}Thật là SIÊU tuyệt vời khi cậu biết rõ\nmình muốn làm gì! Tụi mình có điểm đó\ngiống nhau ghê đó nha!{TAG:0e00000004000000}{TAG:0e0028000400040000cd0000}Đôi bạn thân tụi mình chỉ là ánh sao lấp lánh\ntrong mắt nhau và thành công rạng rỡ\nở phía trước thôi nè, {TAG:0e006e0006000000}!"
)

MAP["TalkNNpc_USen/G2_Ge/Free/GE_FreeD_RumorP_Favorite.msbt.json:031_05"] = (
    "{TAG:0e0028001b00040000cd0000}{TAG:0e00320003000000}{TAG:0e008c000c00020000cd}?! {TAG:0e0028001500040000cd0000}Trời đất ơi,\nđúng tủ của tớ luôn đó! {TAG:0e000a0002000000}Hôm nào tụi mình\nnhất định phải buôn chuyện một trận THẬT DÀI mới được!"
)

MAP["TalkNNpc_USen/G2_Ge/Free/GE_FreeD_RumorP_Favorite.msbt.json:107_04"] = (
    "{TAG:0e0028000700040000cd0000}Tớ hiểu quá đi chứ! Đôi khi tớ\ncũng chẳng có thời gian xem phim lẻ đâu—{TAG:0e0028001400040000cd0000}{TAG:0e000a0002000000}tớ còn\nmải cày cả loạt phim truyền hình dài tập cơ mà!{TAG:0e00000004000000}Dù sao thì tớ cũng rất vui vì được hiểu\nthêm về cậu đó, {TAG:0e006e0006000000}!"
)

MAP["TalkNNpc_USen/G2_Ge/Free/GE_FreeB_Spot.msbt.json:035"] = (
    "{TAG:0e0028002500040000cd0000}Ai đó quanh đây khéo chọn chỗ ghê,\nđúng là góc HOÀN HẢO để trồng\n{TAG:0e00320002000000}{TAG:0e007d00000002000000}.{TAG:0e00000004000000}{TAG:0e0028000c00040000cd0000}Cây cối tớ trồng toàn héo queo SIÊU nhanh.{TAG:0e000a0002000000}\n{TAG:0e0028000000040000cd0000}Ai mà biến đất cát thành đồ ăn tươi tốt được\nthì thực sự, THỰC SỰ là siêu anh hùng đối với tớ luôn.{TAG:0e00000004000000}Còn tớ chắc giống siêu phản diện làm vườn hơn{TAG:0e006e0000000000}{TAG:0e0028003600040000cd0000}hoặc phản anh hùng ấy chứ!{TAG:0e000a0001000000} Hì hì."
)

MAP["TalkNNpc_USen/G2_Ge/Free/GE_FreeB_Spot.msbt.json:122"] = (
    "{TAG:0e0028002900040000cd0000}Này nhé, {TAG:0e000a0001000000}tớ có một thói quen là\nhay tự tưởng tượng mình là nghệ sĩ nổi tiếng.{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Kiểu như, {TAG:0e000a0001000000}tớ hình dung mình đang vẽ\nnhững bức tranh tuyệt đẹp {TAG:0e000a0001000000}rồi nặn đất sét\nthành mấy chiếc bình gốm xinh xắn ấy.{TAG:0e00000004000000}Đôi khi {TAG:0e000a0001000000}{TAG:0e0028003600040000cd0000}tớ ghé thăm {TAG:0e000000030002000100}bảo tàng{TAG:0e00000003000200ffff} chỉ\nđể đi dạo quanh giả vờ mình là một\nnghệ sĩ nổi tiếng lừng danh!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Cậu thấy đó, bí quyết là{TAG:0e006e0000000000}tự hình dung bản thân\nlà một nghệ sĩ nổi tiếng chính là cách TỐT NHẤT\nđể trở thành một nghệ sĩ nổi tiếng thực thụ.{TAG:0e00000004000000}{TAG:0e0028002200040000cd0000}Người ta gọi đó là{TAG:0e000a0002000000} \"thuật trực quan hóa\", {TAG:0e000a0002000000}{TAG:0e0028003500040000cd0000}và tớ nghe bảo\nTẤT CẢ các nghệ sĩ hàng đầu đều làm thế cả.{TAG:0e00000004000000}Như là,{TAG:0e000a0001000000}{TAG:0e0028002600040000cd0000} cậu đã ngắm tác phẩm\n{TAG:0e0087000d0002000300} chưa?{TAG:0e00000004000000}Sau ngần ấy lần trực quan hóa, {TAG:0e0028003500040000cd0000}tớ hoàn toàn\ncó thể tự mình tạo ra tác phẩm đó luôn,\n{TAG:0e006e0006000000}."
)

MAP["TalkNNpc_USen/G2_Ge/Free/GE_FreeB_Weather.msbt.json:107"] = (
    "Tớ vừa nảy ra suy nghĩ này nè{TAG:0e006e0000000000} Chẳng phải cực quang\nvề cơ bản là cầu vồng ban đêm sao?{TAG:0e00000004000000}{TAG:0e0028000400040000cd0000}Tớ nghĩ đây là một bài hát mới tớ có thể sáng tác đó!{TAG:0e00000004000000}♪ Cầu vồng ban đêm {TAG:0e000a0002000000}lấp lánh trên nền trời! Cầu vồng ban đêm {TAG:0e000a0002000000}chẳng hề ngại ngùng chi! Cầu vồng ban đêm{TAG:0e000a0002000000} luôn dõi theo bạaaan! ♪{TAG:0e00000004000000}Ồ chuẩn rồi. {TAG:0e0028001800040000cd0000}{TAG:0e000a0002000000}Chuẩn giai điệu hit luôn."
)

MAP["TalkNNpc_USen/G2_Ge/Free/GE_FreeD_RumorP_Action.msbt.json:103"] = (
    "{TAG:0e0028000600040000cd0000}Hôm qua tớ thấy cậu cầm vợt chạy khắp nơi nha,\n{TAG:0e006e0003000000}.{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Tớ cực kỳ tự tin vào kỹ năng bắt sâu bọ\nđỉnh cao của mình nè{TAG:0e006e0000000000}{TAG:0e0028000700040000cd0000}{TAG:0e000a0002000000} nhưng hôm nào tụi mình\nvẫn nên trao đổi bí kíp nhé, {TAG:0e006e0005000000}!"
)

MAP["TalkNNpc_USen/G2_Ge/Free/GE_FreeA_Want.msbt.json:004"] = (
    "Không sao đâu nè.{TAG:0e000a00000002002800} Tớ hiểu mà.{TAG:0e000a0002000000}{TAG:0e0028002700040000cd0000}\nChính tớ cũng chẳng nỡ cho đi những món đồ\ncó ý nghĩa lớn lao với mình đâu."
)

MAP["TalkNNpc_USen/G2_Ge/Free/GE_FreeE_Event.msbt.json:103"] = (
    "{TAG:0e0028002400040000cd0000}Chẳng mấy chốc nữa là đến Halloween rồi!{TAG:0e000a0002000000}\nCuối tháng cận kề lắm rồi nè{TAG:0e006e0000000000}\n{TAG:0e0028000c00040000cd0000}mà tớ vẫn còn BAO NHIÊU việc phải làm.{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Nào là mua đồ trang trí, lên kế hoạch trêu ghẹo{TAG:0e006e0000000000}{TAG:0e000a0002000000}\nChuẩn luôn.{TAG:0e000a0002000000} Halloween CHẮC CHẮN là khoảng thời gian\nbận rộn nhất năm của tớ rồi{TAG:0e006e0000000000}{TAG:0e0028000700040000cd0000} và tớ MÊ MẨN điều đó!"
)

MAP["TalkNNpc_USen/G2_Ge/Free/GE_FreeC_RoomG.msbt.json:101_03"] = (
    "{TAG:0e0028000400040000cd0000}Mới đầu làm tớ giật cả mình, nhưng tớ\ncực kỳ mê phong cách \"thẩm mỹ kiểu không có\nthẩm mỹ\" này của cậu đó!"
)

MAP["TalkNNpc_USen/G2_Ge/Free/GE_FreeC_FurnitureN_Genre.msbt.json:003"] = (
    "Tớ thường bật mấy bản nhạc của mình {TAG:0e001400020002000acd}thật, THẬT LÀ TO\ntrên {TAG:0e007d00000002000000}\nvà hoàn toàn đắm chìm vào âm nhạc luôn!{TAG:0e00000004000000}{TAG:0e0014000200020006cd}{TAG:0e0028001500040000cd0000}Đúng là cảm giác tuyệt nhất trần đời!{TAG:0e00000004000000}{TAG:0e0028000e00040000cd0000}Cho tới khi hàng xóm sang phàn nàn."
)

MAP["TalkNNpc_USen/G2_Ge/Free/GE_FreeG_Visitor.msbt.json:204"] = (
    "{TAG:0e0028001400040000cd0000}Nói dối, đồ nói dối! {TAG:0e000a0002000000}Cậu nhớ\ntớ muốn chếếết! {TAG:0e000a0002000000}{TAG:0e0028000600040000cd0000}Tớ nhìn thấu tâm can cậu rồi nha!{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Thật tình mà nói, hồi mới chuyển đi tớ cũng buồn rầu\nủ rũ kinh khủng nên phải kiếm sở thích gì đó\nđể vực dậy tinh thần nè.{TAG:0e00000004000000}Tớ bắt đầu {TAG:0e0087000800020000cd} và nó\n{TAG:0e0028001800040000cd0000}ĐÚNG LÀ điều tuyệt nhất luôn! {TAG:0e000a0002000000}Hôm nào tớ sẽ\n{TAG:0e0028000200040000cd0000}khoe cho cậu xem nhé."
)

MAP["TalkNNpc_USen/G2_Ge/Free/GE_FreeA_Questions.msbt.json:006"] = (
    "{TAG:0e0028000700040000cd0000}Rõ ràng rồi! Đúng không?{TAG:0e000a0003000000} {TAG:0e0028003100040000cd0000}Mặc váy thì xinh đấy, nhưng tớ\nhoàn toàn có thể tỏa sáng với phong cách\nkhác mà!{TAG:0e00000004000000}{TAG:0e0028001500040000cd0000}Có khi tớ sẽ thử một phong cách\nsành điệu hơn xem sao!"
)

MAP["TalkNNpc_USen/G2_Ge/Free/GE_FreeE_Snpc.msbt.json:011"] = (
    "{TAG:0e0028000600040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0003000000}!{TAG:0e000a0003000000} {TAG:0e0028000000040000cd0000}Cậu\nđã đi xem buổi biểu diễn sinh nhật của\n{TAG:0e000000030002000300}K.K.{TAG:0e00000003000200ffff} chưa?{TAG:0e000a0002000000}\n{TAG:0e0028002500040000cd0000}Đó là sự kiện lộng lẫy dành. Riêng. Cho. Cậu đó.{TAG:0e00000004000000}{TAG:0e0028002200040000cd0000}Trời ơi, cậu NHẤT ĐỊNH phải đi nếu\nchưa ghé đấy nha, {TAG:0e006e0006000000}!"
)

MAP["TalkNNpc_USen/G2_Ge/Free/GE_FreeE_Snpc.msbt.json:019"] = (
    "{TAG:0e0028000b00040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0003000000},{TAG:0e000a0001000000} cậu có tin\nvào chuyện{TAG:0e006e0000000000}{TAG:0e000a0001000000} tâm linh huyền bí không?{TAG:0e000a0002000000}{TAG:0e0028001200040000cd0000} Tớ biết rồi, tớ biết chứ.\nCâu hỏi KỲ QUẶC thật sự luôn.\nNhưng mà, kiểu như,{TAG:0e000a0001000000} {TAG:0e0028003900040000cd0000}tớ cứ nghe thấy mấy tiếng\nnhảy nhảy thình thịch ấy.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Lại còn đúng nhịp điệu nữa cơ, cậu biết đấy{TAG:0e006e0000000000}\nnhư thể ai đó đang luyện tập mấy động tác\nhip hop siêu đỉnh vậy.\nVà mỗi lần nghe thấy,{TAG:0e0028001700040000cd0000} tớ lại cảm thấy\nnhư bị thôi thúc hoàn toàn bởi mong muốn\nđược nhảy múa!\n{TAG:0e0028000c00040000cd0000}Buồn ghê cơ, tớ chẳng tài nào biết được\nai đang nhảy nhót tưng bừng thế nữa. Tớ đang thèm\nmuốn mời người đó{TAG:0e0028001800040000cd0000}{TAG:0e000a0001000000} làm vũ công phụ họa cho tớ lắm rồi!"
)

MAP["TalkNNpc_USen/G2_Ge/Free/GE_FreeC_FurnitureP_Theme.msbt.json:005"] = (
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028002500040000cd0000}{TAG:0e000a0002000000}Đồ nội thất cổ điển, cậu biết đấy, có từ hồi\ntrước cả khi có internet{TAG:0e006e0000000000} hay nước máy{TAG:0e006e0000000000}\n{TAG:0e0028000700040000cd0000}nhưng trông cũng SIÊU hợp mốt luôn!"
)

MAP["TalkNNpc_USen/G2_Ge/Free/GE_FreeC_FurnitureP_Theme:017"] = (
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028001600040000cd0000}Tớ cực-{TAG:0e000a0001000000}cực kỳ-{TAG:0e000a0001000000}HOÀN TOÀN{TAG:0e000a0002000000} mê mẩn\n{TAG:0e007d00000002000000} của cậu luôn! {TAG:0e000a0002000000}Trông siêu\nsiêu đáng yêu hình quả trứng luôn á!{TAG:0e000a00000002002800}{TAG:0e0028000600040000cd0000}\n{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028000300040000cd0000}Cứ như ngày nào cũng là Ngày Thỏ\nkhi ở trong căn phòng này vậy đó,\n{TAG:0e006e0006000000}!"
)

MAP["TalkNNpc_USen/G2_Ge/Free/GE_FreeA_AlwaysB.msbt.json:007"] = (
    "{TAG:0e0028001500040000cd0000}Giọng hát tuyệt vời đó{TAG:0e006e0000000000} {TAG:0e0028000f00040000cd0000}Aaaaa!{TAG:0e000a00000002003c00}{TAG:0e0028000400040000cd0000}{TAG:0e000a0002000000}\nChỉ nghĩ đến thôi cũng đủ làm\ntim tớ ĐẬP LIÊN HỒI rồi!{TAG:0e00000004000000}{TAG:0e0028003200040000cd0000}Lần tới mà được đi xem trực tiếp, tớ CHẮC CHẮN\nsẽ tới xin chữ ký cho bằng được!"
)

MAP["TalkNNpc_USen/G2_Ge/Free/GE_FreeA_AlwaysB.msbt.json:108"] = (
    "{TAG:0e0028000300040000cd0000}Mới hôm qua thôi,{TAG:0e000a0001000000} tớ trúng được một chiếc móc khóa\ndưới đáy hộp ngũ cốc nè.{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Hình như là quà tặng kèm của bộ phim,{TAG:0e000a0001000000}\nTam Giác Tình Yêu {TAG:0e00320004000000}{TAG:0e0087000800020000cd}\nDưới Đáy Biển.\nCó lẽ tớ sẽ chẳng bao giờ xem phim đó đâu,{TAG:0e000a0001000000}\n{TAG:0e0028000400040000cd0000}nhưng chiếc móc chìa khóa này trông cưng xỉu luôn á."
)

MAP["TalkNNpc_USen/G2_Ge/Free/GE_FreeA_ClothesN.msbt.json:104_01"] = (
    "{TAG:0e0028003500040000cd0000}TA-DAA!{TAG:0e000a0003000000} Cậu thấy\n{TAG:0e007d000500020000cd} này thế nào?{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Siêu lộng lẫy luôn,{TAG:0e0028001800040000cd0000}{TAG:0e000a0002000000} đúng hông?{TAG:0e000a0004000000} {TAG:0e0028000400040000cd0000}Có khi tớ\nnên đi làm người mẫu thời trang luôn ấy chứ nhỉ?"
)

MAP["TalkNNpc_USen/G2_Ge/Free/GE_FreeA_ClothesP.msbt.json:003_01"] = (
    "Oa, {TAG:0e006e0003000000}!{TAG:0e000a0002000000}\n{TAG:0e0028002200040000cd0000}{TAG:0e007d000600020001cd} của cậu đó hả?{TAG:0e000a0002000000}\nSiêu cấp sành điệu luôn á!"
)

MAP["TalkNNpc_USen/G2_Ge/Free/GE_FreeA_ClothesP.msbt.json:004_01"] = (
    "{TAG:0e007d000600020002cd} của cậu á?\n{TAG:0e0028000400040000cd0000}CƯNG XỈU luôn!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Phụ kiện CHẮC CHẮN sẽ biến một bộ trang phục\nbình thường {TAG:0e0028001800040000cd0000}thành một tác phẩm thời trang đẳng cấp!"
)

MAP["TalkNNpc_USen/G2_Ge/Free/GE_FreeA_ClothesP.msbt.json:012"] = (
    "{TAG:0e0028000200040000cd0000}Tớ mê tít quần áo mùa thu luôn!{TAG:0e000a0003000000} Màu sắc nè,\nphối nhiều lớp nữa nè{TAG:0e006e0000000000}trông đẹp như một bức tranh\nvậy đó, cậu biết hông?{TAG:0e00000004000000}{TAG:0e0028000400040000cd0000}Bởi thế nên\n{TAG:0e007d000500020000cd} của cậu\nchuẩn chỉnh xứng đáng trưng bày bảo tàng luôn đó!"
)

MAP["TalkNNpc_USen/G2_Ge/Free/GE_FreeA_ClothesP.msbt.json:255"] = (
    "Cậu đoán xem ai trông SIÊU đỉnh\nhôm nay nào?{TAG:0e000a0002000000} {TAG:0e0028001b00040000cd0000}ENG ÉC!{TAG:0e000a0001000000} Hết giờ rồi.{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Câu trả lời là{TAG:0e006e0000000000}cậu đó!{TAG:0e000a0001000000} Và lý do thì quá rõ ràng\nrồi còn gì.{TAG:0e000a0002000000} Hôm nay cậu diện đồ y hệt tớ luôn mà!{TAG:0e000a0002000000}{TAG:0e00000004000000}Cậu nên thường xuyên mặc bộ này nhé.{TAG:0e000a0002000000} {TAG:0e0028001800040000cd0000}Thế thì tụi mình\ntha hồ mặc đồ đôi tông-xoẹt-tông suốt ngày luôn, {TAG:0e006e0005000000}!"
)

MAP["TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_Harvest.msbt.json:004_03"] = (
    "{TAG:0e0028003400040000cd0000}Được rồi, nhớ giữ bí mật này nhé, nhưng\ntớ vừa lén nếm một mẩu bé tí teo của\nmón {TAG:0e0087000300020000cd} đó.{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Tớ biếế{TAG:0e000a0001000000}ế{TAG:0e000a0001000000}ế{TAG:0e000a0001000000}ế{TAG:0e000a0001000000}t hôm nay là Ngày Lễ Tạ Ơn và tớ\nnên để dành bụng, nhưng tớ chẳng thể\nkiềm lòng nổi!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Cơ mà đừng lo nha. {TAG:0e000a00000002002800}{TAG:0e0028003500040000cd0000}Bụng tớ\nđã hoàn toàn sẵn sàng chén sạch bách mấy món này\nbất cứ lúc nào rồi!"
)

MAP["TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_ChristmasEve.msbt.json:001_05"] = (
    "{TAG:0e0028002700040000cd0000}Tớ sẽ không bước chân ra ngoài chừng nào trong này\nchưa vui tươi rộn ràng như ngoài kia đâu!{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}Nếu điều đó có nghĩa là tớ phải tìm cách\nlàm tuyết rơi ngay trong nhà, tớ CHẮC CHẮN\nsẽ làm tới cùng luôn.{TAG:0e000a0002000000}{TAG:0e0028000800040000cd0000} Đừng thách thức tớ nha, mẹ thiên nhiên!"
)

MAP["TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_ChristmasEve.msbt.json:153"] = (
    "{TAG:0e0028002000040000cd0000}Khoan đã{TAG:0e006e0000000000}sao cậu biết là\ntớ đang mặc {TAG:0e00320002000000}\n{TAG:0e007d00000002000000} rồi thế?{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Nếu cậu đọc được suy nghĩ của tớ, cậu NHẤT ĐỊNH\nphải nói cho tớ biết đấy nhé, vì như thế là KHÔNG\ncông bằng đâu, {TAG:0e006e0005000000}.{TAG:0e00000004000000}{TAG:0e0028000500040000cd0000}Chắc tớ sẽ cảm ơn cậu qua thông điệp sóng não vậy.{TAG:0e000a0002000000}\nSẵn sàng chưa?{TAG:0e000a0002000000}{TAG:0e0028000800040000cd0000} ỨỰC!{TAG:0e000a0004000000} {TAG:0e0028000200040000cd0000}Tớ vừa bảo là,\n\"Cảm ơn cậu cả triệu lần luôn nha, {TAG:0e006e0003000000}!\""
)

MAP["TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_Halloween.msbt.json:150"] = (
    "Ra ngoài quậy phá tưng bừng mùa Halloween\nthì vui thật đó{TAG:0e006e0000000000}{TAG:0e0028000700040000cd0000}nhưng ở nhà\nphát kẹo cũng vui không kém đâu!{TAG:0e00000004000000}{TAG:0e0028000300040000cd0000}Mấy chú quỷ hay yêu tinh nào\nsẽ xuất hiện tiếp theo đây ta?{TAG:0e000a0002000000} Trí tưởng tượng\ncủa tớ đang bay bổng hết nấc luôn nè!{TAG:0e000a0002000000} {TAG:0e0028003200040000cd0000}Lúc nào cũng thế hết á."
)

MAP["TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_Halloween.msbt.json:202"] = (
    "{TAG:0e0028001c00040000cd0000}Ôi không! Siêu ôi không! MEGA ôi không!{TAG:0e000a0002000000}\n{TAG:0e0028000f00040000cd0000}Tớ không thể cho cậu viên kẹo nào nếu túi đồ\ncủa cậu đã chật ních rồi!{TAG:0e00000004000000}{TAG:0e0028003800040000cd0000}Đó KHÔNG phải lỗi của tớ đâu nha!{TAG:0e000a0002000000} N-tất nhiên cũng\nkhông phải lỗi của CẬU rồi{TAG:0e006e0000000000} {TAG:0e0028002b00040000cd0000}Không trêu ghẹo gì nhau,\nđúng hông?{TAG:0e000a0001000000} Đ-đúng hông nè?{TAG:0e000a0001000000} Làm ơn tha cho tớ đi mà!"
)

MAP["TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_Carnival.msbt.json:005"] = (
    "{TAG:0e0028001b00040000cd0000}Á! {TAG:0e000a0001000000}OA! {TAG:0e000a0001000000}TRỜI ĐẤT ƠI! {TAG:0e000a0002000000}Cậu trông\nLỘNG LẪY TUYỆT TRẦN trong bộ cánh đó luôn. {TAG:0e000a0002000000}{TAG:0e0028001500040000cd0000}Thật rực rỡ!{TAG:0e000a0001000000}\nThật vui nhộn! {TAG:0e000a0001000000}Cứ như tớ đang soi gương vậy đó.{TAG:0e00000004000000}{TAG:0e0028001e00040000cd0000}Ồ, tớ nảy ra ý này hay lắm! {TAG:0e000a0002000000}Cả hai đứa\ntụi mình trông đều sành điệu thế này, tụi mình NHẤT ĐỊNH\nphải nhảy cùng nhau nhé.{TAG:0e000a0002000000} Chắc chắn sẽ bùng nổ lắm luôn đó!"
)

MAP["TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_Countdown.msbt.json:004"] = (
    "{TAG:0e0028002000040000cd0000}{TAG:0e000a0002000000}Chưa đầy một tiếng nữa là tới năm mới rồi!{TAG:0e000a00000002002800}\n{TAG:0e0028000f00040000cd0000}{TAG:0e000a0002000000}Trời đất ơi! {TAG:0e00320003000000}{TAG:0e006e0006000000}! Trái tim tớ\nhoàn toàn chưa kịp chuẩn bị tinh thần luôn á!"
)

MAP["TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_BirthdayN_H.msbt.json:019_02"] = (
    "{TAG:0e0028001a00040000cd0000}Không thể nào! {TAG:0e000a00000002002800}{TAG:0e0028001400040000cd0000}Trời ơi, cậu\ntặng thật này.{TAG:0e000a0002000000} Cậu tặng tớ {TAG:0e00320002000000}\n{TAG:0e007d00000002000000}!{TAG:0e00000004000000}{TAG:0e0028003500040000cd0000}Chà, kiểu dáng này SIÊU hợp với tớ,\nrõ ràng là vậy rồi. {TAG:0e000a0002000000}Vì tớ vốn đang đeo\n{TAG:0e00320002000000}{TAG:0e007d00000002000000} rồi mà!{TAG:0e00000004000000}{TAG:0e0028000300040000cd0000}Nhưng giờ tớ có thêm một cái sơ cua\ncho món phụ kiện yêu thích này rồi. {TAG:0e000a00000002002800}{TAG:0e0028000d00040000cd0000}Hay là{TAG:0e006e0000000000}tớ có thể diện\ncả hai cái cùng lúc nhỉ?{TAG:0e000a0002000000} Tớ cân đẹp được phong cách đó luôn á{TAG:0e006e0000000000}"
)

MAP["TalkNNpc_USen/G2_Ge/Approach/GE_ApproachF_First.msbt.json:002_01"] = (
    "{TAG:0e0028000600040000cd0000}Cuối cùng tớ cũng dọn dẹp xong xuôi rồi.{TAG:0e000a0002000000} Cực khổ\ndã man luôn {TAG:0e0028003500040000cd0000}nhưng tớ đã làm được!{TAG:0e000a0002000000}\nGiờ thì tớ đã có chỗ {TAG:0e0028001800040000cd0000}để NHẢY MÚA rồi!"
)

MAP["TalkNNpc_USen/G2_Ge/Conv/GE_Conv_GE.msbt.json:007"] = (
    "TỚ {TAG:0e0014000200020004cd}BIẾT TỎNG LÀ CẬU BIẾT\nRÕ RÀNG RỒI CƠ!{TAG:0e000a0003000000} {TAG:0e0028003b00040000cd0000}CẬU CŨNG BIẾT RỒI ĐÚNG HÔNG?!"
)

MAP["TalkNNpc_USen/G2_Ge/Conv/GE_Conv_KO.msbt.json:009"] = (
    "Thế rồi {TAG:0e0014000200020003cd}{TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000}cháu tình cờ gặp {TAG:0e006e000b00020000cd}\nvà nhận được lời khen nức nở luôn đó!{TAG:0e0028000400040000cd0000}\nLời bói tử vi hôm nay đúng là ĐỈNH CỦA CHÓP luôn!{TAG:0e0028000100040000cd0000}{TAG:0e0028000e00040003cd0000}{TAG:0e0028000100040003cd0000}"
)

MAP["TalkNNpc_USen/G2_Ge/Conv/GE_Conv_AN.msbt.json:203"] = (
    "{TAG:0e0014000200020003cd}{TAG:0e0028001500040000cd0000}Em vừa lập kỷ lục điểm số cao nhất đảo trong một trò chơi\nmà chẳng ai khác đủ trình để chơi cả!\nNên là, chuẩn rồi. Em đang HÀO HỨNG lắm luôn.\n{TAG:0e0028000300040000cd0000}Cơ mà bảy tách cà phê em vừa uống CÓ THỂ\nđang giúp câu cửa miệng của em trở nên\nĐÚNG CHUẨN XỊN XÒ hơn chăng?{TAG:0e000a0003000000}\n{TAG:0e0028001500040000cd0000}Chị cũng muốn dùng thử{TAG:0e0028002000040003cd0000}{TAG:0e0014000200020004cd} câu đó hông,\n{TAG:0e006e001f00020001cd}? Cứ thế\nHÁT VANG NÓ LÊN NÀO!"
)

MAP["TalkNNpc_USen/G2_Ge/GreetV/GE_GreetV_Rain2.msbt.json:007"] = (
    "{TAG:0e0028002500040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0008000000} trong làn mưa trông\ntuyệt ghê luôn, cậu có thấy thế hông?{TAG:0e000a000f0002000101}"
)

MAP["TalkNNpc_USen/G2_Ge/Quest/GE_Quest_LostProperty_Begin.msbt.json:201"] = (
    "{TAG:0e0028001300040000cd0000}Nghe này, {TAG:0e006e0003000000}!{TAG:0e000a0003000000} {TAG:0e0028000b00040000cd0000}Tớ không\ntìm thấy cuốn sổ tay xin chữ ký của tớ đâu cả, mà nó\nsiêu siêu quan trọng luôn á!{TAG:0e00000004000000}{TAG:0e0028000c00040000cd0000}Trong đó có chữ ký của {TAG:0e000a0002000000}{TAG:0e000000030002000300}K.K.\n{TAG:0e00000003000200ffff}nữa đó! {TAG:0e000a0003000000}{TAG:0e0028000f00040000cd0000}Tớ không thể sống thiếu cuốn sổ tay\nchữ ký đó được đâu, {TAG:0e006e0003000000}!"
)

MAP["TalkNNpc_USen/G2_Ge/Quest/GE_Quest_Sick_Cured.msbt.json:005"] = (
    "{TAG:0e0028001200040000cd0000}Tớ bị sốt cả ngày trời{TAG:0e000a0002000000} và người ngợm\ncảm thấy kinh khủng dã man{TAG:0e006e0000000000}{TAG:0e00000004000000}nhưng {TAG:0e0073000000020000cd} đã mang\ncho tớ ít {TAG:0e000000030002000100}thuốc{TAG:0e00000003000200ffff}, và giờ tớ\nbắt đầu {TAG:0e0028002400040000cd0000}thấy khỏe khoắn lại rồi!"
)

MAP["TalkNNpc_USen/G2_Ge/Quest/GE_Quest_VisitP_Layout.msbt.json:005"] = (
    "{TAG:0e0028001500040000cd0000}Oa! {TAG:0e000a0002000000}Căn phòng này{TAG:0e000a0002000000} tuyệt đỉnh luôn á!{TAG:0e000a0003000000} {TAG:0e0028000600040000cd0000}Tớ CỰC KỲ\nkhâm phục những ai có thể sống mà chỉ cần\nvài ba món đồ như thế này.\nTớ cũng từng thử sống theo phong cách tối giản\nmột lần rồi,{TAG:0e0028002700040000cd0000} nhưng mà âm thanh dội lại\nnghe chán kinh khủng."
)

MAP["TalkNNpc_USen/G2_Ge/Quest/GE_Quest_Delivery_End.msbt.json:103"] = (
    "{TAG:0e0028002200040000cd0000}Ảnh của tớ! {TAG:0e000a0003000000}Ảnh này {TAG:0e000a0001000000}khá {TAG:0e000a0001000000}là {TAG:0e000a0001000000}hiếm đó nha, nên {TAG:0e000a0001000000}{TAG:0e0028000600040000cd0000}cậu\nhoàn toàn có thể xem nó như một báu vật nhé.{TAG:0e000a0002000000}\n{TAG:0e0028001400040000cd0000}{TAG:0e000a0002000000}Tớ đùa thôi mà!"
)

MAP["TalkNNpc_USen/G2_Ge/Quest/GE_Quest_Delivery_Give.msbt.json:309"] = (
    "{TAG:0e0028000700040000cd0000}Tớ đọc trên tạp chí Décor de Cheep thấy bảo đồ trang trí\nnhà cửa phải đạt tiêu chuẩn \"đỉnh chóp\nkhiến ai cũng phải ồ á trầm trồ\".{TAG:0e00000004000000}{TAG:0e00320003000000}{TAG:0e00320002000000}{TAG:0e007d00000002000000}\nđúng chuẩn là định nghĩa của phong cách\ntrang trí khiến người ta trầm trồ luôn!"
)

MAP["TalkNNpc_USen/G2_Ge/Select/GE_Select_Present.msbt.json:102"] = (
    "{TAG:0e0028000600040000cd0000}Tớ sẽ bày món này lên sớm thôi!{TAG:0e000a0002000000}\n{TAG:0e0028000400040000cd0000}Nó CHẮC CHẮN sẽ thổi một luồng sinh khí mới toanh\ncho căn phòng tớ luôn! {TAG:0e000a0002000000}HÁO HỨC ghê."
)

MAP["TalkNNpc_USen/G2_Ge/Select/GE_Select_Present.msbt.json:114"] = (
    "{TAG:0e0028002000040000cd0000}Món này SIÊU ngầu luôn nha.{TAG:0e000a0003000000} {TAG:0e0028001500040000cd0000}Tớ vốn mê ngành\ncổ sinh vật học như một niềm đam mê tay trái\nấy mà{TAG:0e006e0000000000}{TAG:0e000a0002000000} {TAG:0e0028001e00040000cd0000}{TAG:0e000a0002000000}Tớ phải sáng tác một bài hát về hóa thạch mới được!"
)

MAP["TalkNNpc_USen/G2_Ge/Select/GE_Select_Present.msbt.json:508"] = (
    "{TAG:0e0028000d00040000cd0000}Mấy công thức này kiểu như,{TAG:0e000a0002000000} SIÊU\nsiêu hiếm luôn,{TAG:0e000a0002000000} đúng không nè?{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}Cậu rất nên giữ lại cái này đó nha,\n{TAG:0e006e0003000000}.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Cơ mà cảm ơn cậu NHIỀU THẬT NHIỀU vì đã nghĩ\ntới tớ.{TAG:0e000a0002000000} {TAG:0e0028001500040000cd0000}Tớ đang CỰC KỲ cảm nhận được\ntình cảm ấm áp của cậu nè, {TAG:0e006e0006000000}{TAG:0e006e0000000000}"
)

MAP["TalkNNpc_USen/G2_Ge/OneRoom/GE_Spot_WherearenGarden.msbt.json:104_01"] = (
    "{TAG:0e0028000400040000cd0000}Chỗ này thực sự, phải gọi là THỰC SỰ đỉnh chóp luôn á!\nAAAA, {TAG:0e006e0006000000}!"
)

MAP["TalkNNpc_USen/G2_Ge/OneRoom/GE_Spot_WherearenGarden.msbt.json:113_03"] = (
    "{TAG:0e0028002500040000cd0000}Tớ với {TAG:0e0073000100020000cd} có\nkhiếu hài hước y hệt như nhau\nluôn á!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Tụi tớ cũng có chung gu âm nhạc,\nchương trình truyền hình, tạp chí,\ntrang web, phim ảnh và trò chơi điện tử nữa!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Đã thế lại còn ở chung một căn nhà nghỉ dưỡng!{TAG:0e0028001500040000cd0000}\nGần như là tớ đang đi chơi với chính mình\nsuốt ngày vậy đó, {TAG:0e006e0006000000}!"
)

MAP["TalkNNpc_USen/G2_Ge/OneRoom/GE_Spot_WherearenGarden.msbt.json:129_01_01"] = (
    "{TAG:0e0028002200040000cd0000}Được rồi! {TAG:0e000a0001000000}Tất cả trông cậy vào tay cậu đó nha.{TAG:0e000a0003000000} Tớ không\nmuốn làm cậu lo lắng đâu{TAG:0e006e0000000000}{TAG:0e0028001800040000cd0000}nhưng tớ sẽ săm soi\ntừng li từng tí mọi thứ cậu làm đó nha!"
)

MAP["TalkNNpc_USen/G2_Ge/OneRoom/GE_Spot_WherearenGarden.msbt.json:139"] = (
    "Cuộc sống bạn cùng phòng với nguồn năng lượng\nmới toanh hoàn toàn!{TAG:0e000a0002000000} {TAG:0e0028000400040000cd0000}Chắc chắn sẽ\ntuyệt vời lắm luôn đó, {TAG:0e006e0006000000}!"
)

MAP["TalkNNpc_USen/G2_Ge/OneRoom/GE_Facility_Cafe.msbt.json:101_02"] = (
    "{TAG:0e0014000200020006cd}{TAG:0e0028000d00040000cd0000}Tớ là một {TAG:0e00320002000000}{TAG:0e006e000f00020000cd} cực kỳ sành\ncaffeine nha,{TAG:0e000a0002000000}{TAG:0e0028000600040000cd0000} và nơi này nhận ngay điểm\n\"chuẩn không cần chỉnh\" từ tớ luôn!"
)

MAP["TalkNNpc_USen/G2_Ge/OneRoom/GE_Facility_Hospital.msbt.json:101_03"] = (
    "{TAG:0e0014000200020006cd}Thuốc họ kê cho ở đây{TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000}\nphải gọi là vi diệu đỉnh chóp luôn!{TAG:0e000a0003000000}{TAG:0e0028000700040000cd0000} Cứ như thể tớ thậm chí\nchẳng còn biết ỐM là cảm giác thế nào nữa ấy!"
)

MAP["TalkNNpc_USen/G2_Ge/OneRoom/GE_Facility_Hospital.msbt.json:103_01"] = (
    "{TAG:0e0014000200020006cd}{TAG:0e0028002000040000cd0000}Chuẩn luôn! {TAG:0e000a0002000000}Tớ đã dự đoán chính xác xu hướng lớn\ntiếp theo trong nghệ thuật bìa album rồi nè!{TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000} Tớ sinh ra\nlà để làm nhạc sĩ mà, {TAG:0e006e0006000000}!"
)

MAP["TalkNNpc_USen/G2_Ge/OneRoom/GE_FacilityEvent_Hospital.msbt.json:049_04"] = (
    "{TAG:0e0028000600040000cd0000}Được rồi!{TAG:0e000a0003000000}{TAG:0e0028000000040000cd0000}{TAG:0e000000030002000100} {TAG:0e00000003000200ffff}Tớ đã nhét một cái{TAG:0e000000030002000100} {TAG:0e00320000000400000103cd}khăn giấy bịt mũi {TAG:0e00000003000200ffff}vào trong\ntúi đồ của cậu rồi đó! {TAG:0e0028000600040000cd0000}Món đó sẽ giải quyết mớ gỉ mũi\nnghẹt thở siêu nhanh gọn lẹ luôn!"
)

MAP["TalkNNpc_USen/G2_Ge/HotelGuest/GE_HotelGuest.msbt.json:3101_01"] = (
    "{TAG:0e0028000700040000cd0000}Chào cậu!{TAG:0e000a0002000000} Tớ SIÊU phấn khích khi được cậu mời\ntớ tới hòn đảo {TAG:0e006e0008000000} này đấy!{TAG:0e00000004000000}Lại còn được ở phòng VIP nữa chứ?{TAG:0e000a0002000000} {TAG:0e0028003800040000cd0000}Mong là tớ không\ndùng cạn sạch vận may nghỉ dưỡng của cả đời vào\nchuyến đi này.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Nhưng cậu biết gì hông?{TAG:0e000a0002000000} Kể cả có dùng hết\nsạch vận may đi nữa{TAG:0e006e0000000000}thì cũng HOÀN TOÀN ổn luôn!{TAG:0e00000004000000}{TAG:0e0028001500040000cd0000}Cậu đã chu đáo hết nấc vì\ntớ rồi,{TAG:0e000a0001000000} và tớ dự định sẽ tận hưởng kỳ nghỉ này\ntới bến luôn đó, {TAG:0e006e0006000000}!"
)

MAP["TalkNNpc_USen/G2_Ge/Dream/GE_Dream_Field.msbt.json:001_02"] = (
    "Chào bạn mới quen nha.{TAG:0e000a0001000000}{TAG:0e0028002600040000cd0000} Cậu mới tới\nquanh đây đúng không? {TAG:0e000a00000002002800}{TAG:0e0028000d00040000cd0000}Hay là,{TAG:0e000a0001000000} kiểu như,{TAG:0e000a0001000000} có khi\ntớ mới là người mới ở đây ta?\n{TAG:0e0028001400040000cd0000}Ý tớ là, ai mà biết được, đúng hông?!{TAG:0e00000004000000}Dù sao thì,{TAG:0e000a0001000000} {TAG:0e0028002500040000cd0000}tớ nghĩ cậu sẽ thích\n{TAG:0e006e0008000000} cho mà xem. {TAG:0e000a00000002002300}{TAG:0e0028000300040000cd0000}Nơi này THỰC SỰ\nđẹp như trong mơ vậy đó, {TAG:0e006e0006000000}."
)

MAP["TalkNNpc_USen/G2_Ge/React/GE_React_Happy.msbt.json:102"] = (
    "{TAG:0e0028000600040000cd0000}Tớ THẤY TỎNG {TAG:0e0073000100020000cd}\nđang đứng ngắm tớ tập nhảy rồi nha!{TAG:0e00000004000000}{TAG:0e0028003200040000cd0000}Cậu có nghĩ có khi {TAG:0e00320007000e000400680065000600730068006500} là người hâm mộ đầu tiên của tớ hông?{TAG:0e0028000100040000cd0000}"
)

MAP["TalkNNpc_USen/G2_Ge/React/GE_React_Happy.msbt.json:202"] = (
    "{TAG:0e0028003400040000cd0000}Mỗi lần được đi chơi với cậu,\n{TAG:0e006e0003000000}{TAG:0e006e0000000000}{TAG:0e00000004000000}tớ lại cảm thấy mình hoàn thiện hơn. Khi được là chính mình.\n{TAG:0e0028000600040000cd0000}Nên tụi mình NHẤT ĐỊNH phải mãi là\nbạn thân của nhau đấy nhé!{TAG:0e0028000100040000cd0000}"
)

MAP["TalkNNpc_USen/G2_Ge/React/GE_React_Sad.msbt.json:103"] = (
    "{TAG:0e0028003800040000cd0000}Hôm nọ tớ có hỏi {TAG:0e0073000100020000cd}\nxem có cách nào hay để\ntiết kiệm tiền không.{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Ai dè lời khuyên nhận được lại là đừng tiêu\ntiền vào mấy thứ tớ không cần!{TAG:0e00000004000000}Và điều đó{TAG:0e0028000e00040000cd0000} HOÀN TOÀN trái ngược hẳn{TAG:0e000a0001000000}\nvới những gì tớ THÍCH làm luôn{TAG:0e006e0000000000}"
)

MAP["TalkNNpc_USen/G2_Ge/React/GE_React_First_Stranger.msbt.json:011"] = (
    "{TAG:0e0028002200040000cd0000}Chào cậu! Tớ là {TAG:0e006e000a000000}. {TAG:0e000a0001000000}{TAG:0e0028000700040000cd0000}Tớ chuyển tới\nđây từ tận hòn đảo {TAG:0e0073000200020000cd}\nngập tràn nắng ấm và năng động đó!{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}Cậu có muốn nghe một chuyện {TAG:0e000a0002000000}trớ trêu {TAG:0e000a0002000000}hông?{TAG:0e000a00000002002800}\nTất nhiên là muốn rồi. {TAG:0e000a00000002002800}Tớ từng quen một người\nsống trên hòn đảo này nè.{TAG:0e00000004000000}Người đó cứ bảo, \"Cậu phải chuyển tới đây đi!\nTuyệt vời lắm!\" Thế là tớ chuyển tới, và rồi{TAG:0e006e0000000000}\n{TAG:0e0028001a00040000cd0000}{TAG:0e000a0002000000}họ dọn đi mất tiêu rồi!{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Chẳng để lại lời nhắn, chẳng có địa chỉ chuyển tiếp,\nchẳng có gì ráo!{TAG:0e0028000000040000cd0000} Đúng là {TAG:0e0028000800040000cd0000}{TAG:0e000a0002000000}CHÁN NGẮT kinh khủng!{TAG:0e00000004000000}{TAG:0e0028002400040000cd0000}Cơ mà thôi, {TAG:0e006e0003000000}. Cuối cùng thì\nmọi chuyện cũng đâu vào đấy cả rồi. {TAG:0e0028000700040000cd0000}{TAG:0e000a0002000000}Giờ tớ đã ở đây,\nvà tụi mình có thể đi chơi với nhau suốt ngày luôn nè!"
)

MAP["TalkNNpc_USen/G2_Ge/Spot/GE_Spot_MysteryTour.msbt.json:009_02"] = (
    "{TAG:0e0028002100040000cd0000}{TAG:0e000a0002000000}Thiên nhiên kỳ thú thật đấy!{TAG:0e000a0002000000} Và hòn đảo này\nĐÍCH THỰC LÀ. THIÊN NHIÊN HOANG DÃ!{TAG:0e000a0002000000} Rừng rậm hoang vu!{TAG:0e00000004000000}{TAG:0e0028003800040000cd0000}Tụi mình HOÀN TOÀN chẳng có kỹ năng sinh tồn\ngiữa chốn tự nhiên đâu!{TAG:0e000a0002000000}{TAG:0e0028000f00040000cd0000} Tụi mình quen với cuộc sống văn minh rồi!\nỞ ngoài này, tụi mình có thể bị ăn thịt đó! {TAG:0e0028001000040000cd0000}{TAG:0e000a0002000000}ĂN TƯƠI NUỐT SỐNG LUÔN ẤY!{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Tớ chỉ nói giỡn thôi, {TAG:0e006e0003000000}!{TAG:0e000a0002000000}\nTụi mình sống tới chừng này năm mà chưa {TAG:0e0028001400040000cd0000}bị ăn thịt\nbao giờ{TAG:0e006e0000000000}thì chắc thịt tụi mình ăn chẳng ngon lành gì đâu!"
)

MAP["TalkNNpc_USen/G2_Ge/Spot/GE_Spot_Camp_Invite.msbt.json:309"] = (
    "Tớ đã sang hỏi {TAG:0e0028002900040000cd0000}{TAG:0e0073000100020000cd} như cậu\nbảo rồi đó{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028000700040000cd0000} và {TAG:0e00320007000e000400680065000600730068006500} đã đồng ý rồi!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}{TAG:0e00320007000e000400480065000600530068006500} bảo là hòn đảo này cực kỳ cần một\nnhạc sĩ nổi tiếng, {TAG:0e0028003b00040000cd0000}{TAG:0e000a0002000000}nhưng {TAG:0e00320007001600080068006500270073000a0073006800650027007300} bận quá\nchẳng tự mình đảm đương nổi {TAG:0e003200070020000e00680069006d00730065006c0066000e00680065007200730065006c006600}{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028001500040000cd0000}{TAG:0e00320007000e000400480065000600530068006500} sắp dọn đi nơi khác, và tớ sẽ\nchuyển tới đây siêu SIÊU sớm luôn!{TAG:0e00000004000000}Dù sao thì, tớ đoán là đã tới lúc\ncho phần tớ thích nhất rồi nè{TAG:0e006e0000000000}{TAG:0e0028001600040000cd0000}màn giới thiệu!{TAG:0e00000004000000}{TAG:0e0028001800040000cd0000}Tớ là {TAG:0e006e000a000000}!{TAG:0e000a00000002002800} {TAG:0e0028000000040000cd0000}Còn cậu là\n{TAG:0e006e0003000000}, đúng không nè?{TAG:0e00000004000000}Chà, giác quan của tớ nhạy bén về mấy chuyện này lắm,\nvà giác quan đang mách bảo tớ rằng{TAG:0e000a0001000000}{TAG:0e0028000200040000cd0000} chuyện này\nsẽ tuyệt vời chấn động luôn đó!"
)

MAP["TalkNNpc_USen/G2_Ge/Spot/GE_Spot_Camp_Invite.msbt.json:405"] = (
    "{TAG:0e0028003800040000cd0000}Eo ơi, {TAG:0e000000030002000100}Văn phòng Dân cư{TAG:0e00000003000200ffff} bảo là\nchẳng còn ô đất trống nào cả,{TAG:0e000a0002000000} nên tớ\nchưa thể xây nhà ngay lúc này được.\n{TAG:0e0028002900040000cd0000}Tớ đã đề xuất ý tưởng là hay để tớ xây\nnhà trên cây, hoặc đào hầm dưới đất,\nhay là mua một chiếc thuyền để ở.{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Tớ sẽ đặt tên nó là Thuyền Nổi Đỉnh Chóp: Căn Nhà\nTrôi Bồng Bềnh Của Tớ{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028001100040000cd0000} cơ mà họ bảo quanh đây\nkhông ai được phép sống trên thuyền cả.{TAG:0e00000004000000}{TAG:0e0028000c00040000cd0000}À ừ. Biết đâu sau này họ sẽ\nnới lỏng luật hàng hải quanh hòn đảo\ncủa cậu thì sao, {TAG:0e006e0006000000}."
)

print(f"Part 2 loaded {len(MAP)} items.")
with open("tools/part2_data.json", "w", encoding="utf-8") as f:
    json.dump(MAP, f, ensure_ascii=False, indent=2)
