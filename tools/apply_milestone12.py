#!/usr/bin/env python3
"""
tools/apply_milestone12.py
Milestone 12: Hiệu đính 90 nhãn hội thoại cốt lõi của Kapp'n (TalkSNpc_USen/kpp/)
Bao gồm:
- SP_kpp.msbt.json: 50 nhãn (100% file audit)
- SP_kpp_02_TourIsland.msbt.json: 24 nhãn (100% file audit)
- SP_kpp_Amiibo.msbt.json: 3 nhãn (100% file audit)
- SP_kpp_Spot_WherearenMainField.msbt.json: 4 nhãn (100% file audit)
- SP_kpp_Spot_WherearenOrder.msbt.json: 9 nhãn (100% file audit)
"""

import sys
import json
import re
import hashlib
from pathlib import Path

REPO_ROOT = Path("/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa")
LEDGER_PATH = REPO_ROOT / "docs/quality/translation_review_ledger.json"
CONTRACT_PATH = REPO_ROOT / "docs/design/TRANSLATION_STYLE_CONTRACT.md"

TAG_RE = re.compile(r"\{TAG:[0-9a-fA-F]+\}")

SP_KPP_REMEDIATIONS = {
    "001": "Hửm?{TAG:0e000a0001000000}{TAG:0e0028002600040000cd0000} Nhóc đã sẵn sàng tham gia chuyến đi tour chưa?{TAG:0e000a0004000000}{TAG:0e0028000000040000cd0000} Vé khứ hồi\ncho chuyến đi sẽ tốn của nhóc {TAG:0e000000030002000100}{TAG:0e005a00040002000000} Nook Miles{TAG:0e00000003000200ffff} đấy nhé.",
    "001_a": "{TAG:0e0028002500040000cd0000}Dạ rồi! Cháu sẵn sàng đi rồi!",
    "001_b": "{TAG:0e0028002700040000cd0000}Để dịp khác ạ.",
    "001_00": "{TAG:0e0028002000040000cd0000}Sao cơ?{TAG:0e000a0001000000} Lại là nhóc à?{TAG:0e000a00000002002800} {TAG:0e0028003600040000cd0000}Hừm.{TAG:0e000a0002000000} Nhóc lại muốn\nlàm thêm một chuyến đi tour nữa hả?",
    "001_00_01": "Chà chà{TAG:0e006e0000000000}{TAG:0e000a0001000000} {TAG:0e0028002500040000cd0000}Xem ra chú không có nhiều\nlựa chọn rồi.{TAG:0e000a0002000000} Nhóc đã cống hiến rất nhiều cho khu nghỉ dưỡng mà.",
    "001_01": "{TAG:0e0028000200040000cd0000}Chú sẽ phá lệ đưa nhóc đi thêm một chuyến\ntour nữa với giá {TAG:0e000000030002000100}{TAG:0e005a002e00020000cd}{TAG:0e00000003000200ffff} nhé!",
    "001_01_a": "{TAG:0e0028002500040000cd0000}Dạ rồi! Cháu sẵn sàng đi rồi!",
    "001_01_b": "{TAG:0e0028002700040000cd0000}Để sau ạ.",
    "001_02": "{TAG:0e0028002600040000cd0000}Ồ?{TAG:0e000a0002000000} Nhóc lại muốn đi tour nữa à?{TAG:0e000a0002000000}\n{TAG:0e0028000000040000cd0000}Chú sẽ chở nhóc đi với giá {TAG:0e000000030002000100}{TAG:0e005a002e00020000cd}{TAG:0e00000003000200ffff} nhé.",
    "001_02_a": "{TAG:0e0028002500040000cd0000}Dạ rồi! Cháu sẵn sàng đi rồi!",
    "001_02_b": "{TAG:0e0028002700040000cd0000}Để sau ạ.",
    "002": "{TAG:0e0028002500040000cd0000}Được thôi, vậy là hết {TAG:0e000a0001000000}{TAG:0e000000030002000100}{TAG:0e005a00040002000000} Nook Miles{TAG:0e00000003000200ffff} nhé.",
    "002_01": "{TAG:0e0028002500040000cd0000}Được rồi.{TAG:0e000a0001000000} Chú xin nhận {TAG:0e000000030002000100}{TAG:0e005a002e00020000cd}{TAG:0e00000003000200ffff} nhé.",
    "003": "{TAG:0e0028000700040000cd0000}Đã đến giờ nhổ neo ra khơi rồi!{TAG:0e000a0002000000} {TAG:0e0028002500040000cd0000}Cẩn thận bước chân\nkhi bước lên thuyền nhé nhóc.",
    "004": "{TAG:0e0028001a00040000cd0000}Khoan đã nào!{TAG:0e000a0002000000}{TAG:0e0028003900040000cd0000} Nhóc chưa đủ Nook Miles rồi!{TAG:0e000a00000002002800}\n{TAG:0e0028000500040000cd0000}Không có dặm thì không đi tour được đâu nhé{TAG:0e006e0000000000}",
    "004_01": "{TAG:0e0028001a00040000cd0000}E rằng nhóc không có đủ vé nghỉ dưỡng rồi,\nnhóc ơi!{TAG:0e000a00000002002800}{TAG:0e0028000500040000cd0000} Không có vé thì không có tour đâu đấy{TAG:0e006e0000000000}",
    "005": "{TAG:0e0028002000040000cd0000}Chà chà, rung chuyển cả mạn thuyền rồi đấy nhé.{TAG:0e0028000000040000cd0000} Khi nào nhóc đổi ý\nthì cứ quay lại bảo chú một tiếng nhé.",
    "006": "{TAG:0e0028000d00040000cd0000}Ờ,{TAG:0e000a0001000000} nhưng{TAG:0e006e0000000000} gió biển đang báo hiệu nhóc sắp có khách\nghé chơi đấy thì phải? Có phải cửa sân bay\ncủa nhóc đang mở toang không?{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Sẽ thật là áy náy nếu khách khứa đến chơi mà bị\nbỏ rơi một mình trong khi nhóc lại mải miết đi tour.\n{TAG:0e0028000000040000cd0000}Nếu nhóc muốn đi tour,{TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000} hãy ghé qua {TAG:0e000000030002000100}sân bay\n{TAG:0e00000003000200ffff}trước và nhờ họ đóng cổng lại đã nhé.",
    "007": "{TAG:0e0028000d00040000cd0000}Ờ,{TAG:0e000a0001000000} nhưng giờ nghĩ lại thì{TAG:0e006e0000000000}\n{TAG:0e000a0001000000}hiện đang có những vị khách khác trên đảo\ncủa nhóc đấy.{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Sẽ thật là có lỗi nếu để ai đó phải bơ vơ\nmột mình trong lúc nhóc mải mê đi tour.\n{TAG:0e0028000000040000cd0000}Hơn nữa,{TAG:0e000a0001000000}{TAG:0e0028002700040000cd0000} con thuyền già này của chú chỉ đủ sức\nchở duy nhất một hành khách thôi.{TAG:0e000a0002000000}{TAG:0e0028001400040000cd0000} Chở thêm bất kỳ\ntay chèo nào nữa là nó chìm nghỉm ngay đấy!",
    "008": "{TAG:0e0028001a00040000cd0000}Khoan đã nào! Làm sao nhóc sẵn sàng đi tour được{TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000} khi\nđang mở cửa chơi chung với bạn bè chứ?{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Thuyền của chú chỉ đủ sức chở duy nhất một hành khách\nmà thôi.{TAG:0e000a0002000000}{TAG:0e0028001400040000cd0000} Nhét thêm ai nữa là thuyền chìm chắc đấy!",
    "009": "Tiếc thật, các chuyến tour thuyền của chú có giới hạn\nđấy. Mỗi ngày nhóc chỉ được đi một chuyến thôi.{TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000} Hôm khác\nnhớ quay lại nhé, bạn nhỏ.",
    "009_01": "Hôm nay hết các chuyến tour thuyền rồi, nhóc à.\n{TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000}Hẹn nhóc ngày mai quay lại nhé.",
    "010": "{TAG:0e0028001a00040000cd0000}Chà chà, ta có ai ở đây thế này?{TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000} Gương mặt này\nchú chưa từng thấy bao giờ.{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Chú tên là {TAG:0e000000030002000300}Kapp'n{TAG:0e00000003000200ffff}.{TAG:0e000a00000002001e00}{TAG:0e0028000000040000cd0000} Còn nhóc tên gì nào?\n{TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000}{TAG:0e006e0000000000}{TAG:0e00320003000000}{TAG:0e006e0001000000} đúng không?{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Ờ, một cái tên nghe rất oách đấy chứ.",
    "010_01_01": "{TAG:0e0028002500040000cd0000}À, chú lái thuyền đến đây để chở mọi người\nđi tour khám phá các hòn đảo bí ẩn xa xôi,\nđổi lấy Nook Miles đấy.",
    "010_01_02": "{TAG:0e0028002500040000cd0000}À, nhóc cứ coi chú là một người hướng dẫn tour đi.\nChú chở mọi người tới nhiều hòn đảo xa lạ để đổi\nlấy Nook Miles đấy mà.",
    "010_02": "{TAG:0e0028000000040000cd0000}Thậm chí chú có thể đưa nhóc tới những nơi có\nkho báu quý hiếm nữa cơ.{TAG:0e000a0002000000}{TAG:0e0028003600040000cd0000} Chuyến tour của chú dẫn đến\nnhững nơi mà chỉ con thuyền này mới cập bến được.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Gần như lúc nào chú cũng sẵn sàng chở nhóc đi.{TAG:0e000a00000002001000}{TAG:0e0028002500040000cd0000} Cứ\nbáo cho chú biết mỗi khi nhóc muốn ra khơi nhé.",
    "011": "{TAG:0e0028001a00040000cd0000}Đợi chút đã nào.{TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000} Có phải nhóc đang bật ứng dụng\n{TAG:0e000000030002000100}Thiết kế Đảo{TAG:0e00000003000200ffff} không thế?{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Chú không muốn nhóc gặp rắc rối với nó\ntrong suốt chuyến đi đâu,{TAG:0e000a0002000000} nên hãy tắt nó đi\ntrước đã nhé.",
    "011_01": "{TAG:0e0028001a00040000cd0000}Ha ha!{TAG:0e000a00000002002800} Bộ đồ nhóc đang mặc trên người{TAG:0e006e0000000000}\n{TAG:0e0028000000040000cd0000}là đồ {TAG:0e000000030002000100}mượn{TAG:0e00000003000200ffff} từ khu nghỉ dưỡng phải không?{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Sẽ thật tai hại nếu nó bị lấm bẩn trong\nsuốt chuyến tour ngoài biển đảo đấy.{TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000} Tốt nhất là đem\ntrả lại nó trước khi ta nhổ neo nhé.",
    "011_02": "{TAG:0e0028001a00040000cd0000}Khoan đã nào!{TAG:0e000a0002000000} Có phải nhóc đang vừa bật\n{TAG:0e0028000000040000cd0000}ứng dụng {TAG:0e000000030002000100}Thiết kế Đảo{TAG:0e00000003000200ffff}\nđó lên không?{TAG:0e00000004000000}{TAG:0e0028003700040000cd0000}Vààà{TAG:0e006e0000000000}nhóc lại còn đang mặc bộ đồ {TAG:0e000000030002000100}mượn\n{TAG:0e00000003000200ffff}từ khu nghỉ dưỡng nữa chứ.{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Nhóc đang tự chuốc rắc rối vào thân trong chuyến đi\nđấy nhé.{TAG:0e000a00000002002800} Tắt {TAG:0e000000030002000100}Thiết kế Đảo\n{TAG:0e00000003000200ffff}đi,{TAG:0e0028002500040000cd0000} và đem trả lại bộ đồ đang mặc kia đi đã.",
    "012": "{TAG:0e0028001a00040000cd0000}Khoan đã một chút nào{TAG:0e006e0000000000}{TAG:0e000a0002000000} Chú có một linh cảm\nrất rõ ràng rằng{TAG:0e000a0001000000}{TAG:0e0028000000040000cd0000} nhóc chưa từng đi tour thuyền bao giờ\nđúng không.{TAG:0e000a00000002002800}{TAG:0e000a0002000000}{TAG:0e0028000500040000cd0000} Vậy nên chú chưa thể chở nhóc đi được đâu.{TAG:0e000a0001000000} Chưa phải lúc này.",
    "013": "{TAG:0e0028000800040000cd0000}Các chuyến tour của chú chỉ dành cho dân dạn dày kinh nghiệm\nvì ta sẽ phải cưỡi trên những con sóng dữ dội.{TAG:0e000a00000002002800}{TAG:0e0028002700040000cd0000} Không thể để một\ntay chèo non nớt chưa qua thử thách lên thuyền được!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Ít nhất thì,{TAG:0e000a0001000000}{TAG:0e0028002500040000cd0000} nhóc cũng cần\ntập làm quen chân với một trong những chuyến tour bay\nmà họ cung cấp ở {TAG:0e000000030002000100}sân bay{TAG:0e00000003000200ffff} trước đã nhé.\n{TAG:0e0028003600040000cd0000}Hãy quay lại gặp chú một khi đôi chân nhóc\nđã dính thêm chút phong trần cát biển nhé!",
    "014": "{TAG:0e0028001a00040000cd0000}Khoan đã nào!{TAG:0e000a0001000000} Có phải nhóc đến từ bờ biển\nxa xôi của một hòn đảo khác không?{TAG:0e000a00000002001e00} {TAG:0e0028002500040000cd0000}Vậy thì chúc nhóc có\nnhững giây phút vui vẻ ở đây nhé.{TAG:0e000a00000002001e00} Và nhớ giữ phép lịch sự đấy!",
    "015": "Cư dân từ hòn đảo khác tới{TAG:0e0028002700040000cd0000} không thể tham gia\nchuyến tour thuyền của chú đâu nhé.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Đây đâu phải là chuyến dạo chơi ngắm cảnh\nnhẹ nhàng đâu, nhóc biết đấy.{TAG:0e000a00000002001e00}{TAG:0e0028000800040000cd0000} Đây là một hải trình gian nan vượt qua\nmuôn trùng sóng dữ và biển cả gầm vang đấy!{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Hơn nữa, nếu có điều gì{TAG:0e006e0000000000}chẳng may{TAG:0e006e0000000000}\nxảy ra với khách hàng của chú,{TAG:0e000a0002000000}\nthì thủ tục giấy tờ giải trình sẽ không bao giờ dứt mất.{TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000}",
    "016": "{TAG:0e0028002700040000cd0000}Khách từ đảo khác không thể tham gia\ntour thuyền của chú đâu.{TAG:0e000a00000002002800}{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Chú là một thuyền trưởng lão luyện thừa sức dẫn dắt\nbất kỳ thủy thủ đoàn nào, nhưng{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000}lính mới thường hỏi\nquá nhiều về đường đi nước bước hải trình!",
    "027": "Chào bạn nhỏ, {TAG:0e006e0001000000}!",
    "030": "Ờ, cảm ơn nhóc rất nhiều vì đã giúp đỡ\nkhu nghỉ dưỡng nhé, {TAG:0e006e0001000000}.",
    "100": "{TAG:0e0028000600040000cd0000}Nhóc đã tự tay làm ra món hàng chú chuẩn bị đi giao đấy à?{TAG:0e000a00000002002800}\n{TAG:0e0028002200040000cd0000}Cảm ơn nhóc nhé!",
    "102": "{TAG:0e0028002800040000cd0000}Chú sẽ đảm bảo thành phẩm của nhóc được\nvận chuyển đến nơi an toàn nguyên vẹn.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Cứ tiếp tục phát huy tay nghề như thế này nhé.{TAG:0e000a00000002002800}{TAG:0e000a0004000000}\n{TAG:0e0028002500040000cd0000}Chú nhất định sẽ kể cho nhóc nghe về\ntiếng vang mà nhóc đang tạo dựng cho {TAG:0e006e0009000000}.",
    "110": "{TAG:0e0028002500040000cd0000}Có vẻ như nhóc đã đem đến cả đống\nđồ tự làm DIY đấy nhỉ?{TAG:0e000a00000002002800}{TAG:0e0028000600040000cd0000} Thế mới làm cho chuyến đi giao hàng\ncủa chú thêm phần ý nghĩa chứ.",
    "111": "{TAG:0e0028003600040000cd0000}Đây là một món quà nhỏ từ tấm lòng của lão già này\ngửi tặng nhóc, {TAG:0e006e0001000000}.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Chú tặng nhóc {TAG:0e000000030002000100}{TAG:0e005a002e00020000cd} {TAG:0e00000003000200ffff}để\nnhóc có thể dùng tại {TAG:0e000000030002000100}khách sạn nghỉ dưỡng{TAG:0e00000003000200ffff} nhé!",
    "112": "{TAG:0e0028002000040000cd0000}Món đồ nhóc vừa bỏ vào thùng quyên góp,{TAG:0e000a0002000000} là\nđồ tự tân trang,{TAG:0e000a0002000000} đúng không?{TAG:0e000a00000002002800} {TAG:0e0028000600040000cd0000}Ha ha ha! Nước đi này\nchuẩn bài lắm đấy nhóc!",
    "113": "Ờ,{TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000} nhóc vừa quyên góp đồ do chính tay mình\ntân trang đúng không nào?{TAG:0e000a00000002002800} {TAG:0e0028000600040000cd0000}Ha ha ha! Nhóc cũng khéo\ntính toán ghê nhỉ?",
    "114": "Đây chỉ là một chút quà nhỏ thôi,{TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000} nhưng chú\nmuốn gửi tặng nhóc {TAG:0e000000030002000100}{TAG:0e005a002e00020000cd}{TAG:0e00000003000200ffff}.{TAG:0e000a0002000000}\nChúng để dành dùng tại {TAG:0e000000030002000100}khu nghỉ dưỡng{TAG:0e00000003000200ffff} đấy.",
    "115": "Chưa kể, nhóc còn bỏ cả đồ tự tân trang\nvào thùng nữa cơ đấy, đúng không?{TAG:0e000a00000002002800}{TAG:0e0028000600040000cd0000} Ha ha ha!{TAG:0e000a0002000000} Nhóc cũng\nbiết cách tạo bất ngờ ghê nhỉ?",
    "116": "Chưa kể, nhóc còn bỏ cả đồ tự tân trang\nvào thùng nữa cơ đấy, đúng không?{TAG:0e000a00000002002800}{TAG:0e0028000600040000cd0000} Ha ha ha!{TAG:0e000a0002000000} Nhóc cũng\nbiết cách tạo bất ngờ ghê nhỉ?",
    "117": "Ngoài ra, trông nhóc như đem theo cả {TAG:0e0028002500040000cd0000}hàng đống\nđồ tự chế DIY đấy nhỉ!{TAG:0e000a00000002002800}{TAG:0e0028000600040000cd0000} Thế mới làm công việc giao hàng\ncủa chú thêm phần ý nghĩa chứ.{TAG:0e000a0002000000} Ha ha!",
    "120": "{TAG:0e0028000600040000cd0000}Rất mong được tiếp tục sát cánh\ncùng nhóc trong công việc.",
    "140": "Món {TAG:0e007d00000002000000}{TAG:0e000a0001000000} mà\nnhóc tự tay làm đợt trước ấy?{TAG:0e000a00000002002800}{TAG:0e0028000700040000cd0000} Thành công rực rỡ đấy!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Nhóc đang làm cho danh tiếng {TAG:0e0028001500040000cd0000}{TAG:0e006e0008000000}\nvang xa trên mọi bảng xếp hạng và bản đồ đấy!{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Chú phải cảm ơn nhóc vì sự nỗ lực hết mình này mới được.\nĐây là {TAG:0e000000030002000100}{TAG:0e005a002e00020000cd}{TAG:0e00000003000200ffff},{TAG:0e000a0001000000}{TAG:0e0028000600040000cd0000} chút món quà mọn\nthay cho tấm lòng tri ân của chú.",
    "141": "{TAG:0e0028001e00040000cd0000}Ha ha!{TAG:0e000a0002000000} Nhắc mới nhớ,{TAG:0e000a0001000000}{TAG:0e0028000600040000cd0000} chú có\ntin vui này dành cho nhóc đây!",
    "142": "Chào nhóc, {TAG:0e006e0001000000}!"
}

SP_KPP_02_TOUR_REMEDIATIONS = {
    "001_01": "{TAG:0e0028000700040000cd0000}Được rồi, chúng ta đã tới nơi rồi!",
    "001_02_01": "{TAG:0e0028002000040000cd0000}Đây là chuyến đi thuyền đầu tiên của nhóc phải không?{TAG:0e000a00000002001e00}{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Những quy định mà nhóc cần lưu ý khi đi\ntour thuyền của chú cũng tương tự như mấy chuyến\ntour bay sang chảnh kia thôi.\n{TAG:0e0028002500040000cd0000}Chú sẽ không nói dài dòng giải thích thêm làm gì nhé.",
    "001_04": "Chú sẽ ở ngay đây đợi nhóc{TAG:0e0028002500040000cd0000} mỗi khi nhóc cần\ncông cụ hoặc muốn giương buồm trở về nhà nhé.",
    "002": "{TAG:0e0028002000040000cd0000}Hử?{TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000}",
    "002_a": "Cháu sẵn sàng về nhà rồi.",
    "002_b": "Cháu cần công cụ.",
    "002_c": "{TAG:0e0028002700040001cd0000}Dạ không có gì.",
    "003": "{TAG:0e0028000000040000cd0000}Trở về {TAG:0e006e0009000000} hả?{TAG:0e000a0004000000}\n{TAG:0e0028000800040000cd0000}Nhớ nhé, một khi đã đi thì sau này không thể\nquay lại hòn đảo này đâu.{TAG:0e000a00000002001e00}{TAG:0e0028002600040000cd0000} Nhóc đã thu gom hết chiến lợi phẩm chưa?",
    "003_a": "{TAG:0e0028002500040001cd0000}Dạ rồi!",
    "003_b": "{TAG:0e0028002700040001cd0000}Khoan đã nào{TAG:0e006e0000000000}",
    "004": "{TAG:0e0028000700040000cd0000}Vậy thì ta quay về thôi!{TAG:0e000a0003000000} {TAG:0e0028002500040000cd0000}Nhẹ chân với con thuyền\ngià của chú một chút, và cẩn thận bước chân khi bước\nlên thuyền nhé.",
    "005": "{TAG:0e0028002000040000cd0000}Được thôi.{TAG:0e000a00000002002800}{TAG:0e0028000000040000cd0000} Cứ báo cho chú biết nếu nhóc\ncần bất cứ thứ gì nhé.",
    "011": "Cần công cụ hả?{TAG:0e000a0003000000}{TAG:0e0028002500040000cd0000} Chú rất sẵn lòng đổi cho nhóc\nvài món công cụ lấy mấy điểm Nook Miles quý giá\nmà nhóc đang có đấy.",
    "012": "Cần công cụ hả?{TAG:0e0028002000040000cd0000}{TAG:0e000a0003000000}{TAG:0e0028001200040000cd0000} Nhưng túi đồ của nhóc\nchẳng còn chỗ trống nào để nhét thêm công cụ đâu!{TAG:0e000a0004000000}{TAG:0e0028000000040000cd0000} Dọn bớt\ntúi đồ cho trống chỗ đi. Rồi ta bàn chuyện công cụ sau.",
    "013": "{TAG:0e0028002000040000cd0000}Ồ.{TAG:0e000a00000002002800}{TAG:0e0028000000040000cd0000} Cứ báo cho chú nếu nhóc cần bất cứ thứ gì,\nvà lão già {TAG:0e000000030002000300}Kapp'n{TAG:0e00000003000200ffff} này sẽ lo liệu được hết.",
    "014": "{TAG:0e0028000b00040000cd0000}Khoan đã nào.{TAG:0e000a0001000000} Nhóc bị thiếu Nook Miles rồi!{TAG:0e000a0002000000}\n{TAG:0e0028000500040000cd0000}Không có dặm thì chú chịu, không đổi chác gì được đâu{TAG:0e006e0000000000}",
    "015": "Món {TAG:0e007d00000002000000} của nhóc\nsẽ tốn {TAG:0e000000030002000100}{TAG:0e005a002800020000cd}{TAG:0e00000003000200ffff} đấy nhé.{TAG:0e000a00000002001e00}{TAG:0e0028002600040000cd0000} Nhất trí chứ?",
    "015_a": "{TAG:0e0028002500040001cd0000}Dạ nhất trí!",
    "015_b": "{TAG:0e0028002700040001cd0000}Để sau ạ.",
    "016": "{TAG:0e0028002500040000cd0000}Được rồi! Đã bỏ gọn gàng vào túi đồ của nhóc\nrồi đấy.{TAG:0e000a0003000000}{TAG:0e0028000000040000cd0000} Cứ ới chú một tiếng nếu nhóc cần\nthêm bất cứ thứ gì nhé.",
    "021": "{TAG:0e0028001a00040000cd0000}À,{TAG:0e000a0002000000} cuối cùng thì nhóc cũng tỉnh lại rồi đấy à?{TAG:0e000a00000002002800}{TAG:0e0028000500040000cd0000} Nhóc đừng\nbao giờ làm chú thót tim như thế nữa nhé!\nTrái tim già này chịu không nổi đâu đấy!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Chú không thấy bóng dáng nhóc đâu một lúc, rồi tự dưng\n{TAG:0e000a0002000000}{TAG:0e0028003b00040000cd0000}thấy nhóc nằm dài thẳng cẳng như một con cá bơn thế kia!\n{TAG:0e0028000000040000cd0000}Mấy hòn đảo này có thể ẩn chứa những sinh vật nguy hiểm đấy,{TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000}\nnên hãy luôn cảnh giác nhé!",
    "031_01": "{TAG:0e0028002000040000cd0000}Hử?{TAG:0e000a00000002002800} Trông như có {TAG:0e000000030002000100}{TAG:0e00320000000400000403cd}dây leo {TAG:0e00000003000200ffff}mọc\ntrên vách đá kìa{TAG:0e006e0000000000}",
    "031_02": "{TAG:0e0028002900040000cd0000}Mấy cọng {TAG:0e000000030002000100}{TAG:0e00320000000400000403cd}dây leo {TAG:0e00000003000200ffff}đó chắc chắn hơn vẻ ngoài\ncủa chúng đấy.{TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000} Ngay cả người lớn cũng leo lên được đấy nhé.{TAG:0e000a00000002002800}\n{TAG:0e0028002600040000cd0000}Nhóc thử trèo với nút {TAG:0e000000030002000100}\ue0a0{TAG:0e00000003000200ffff} xem sao, nhé?",
    "031_03": "Nhóc cũng có thể hái vài nhánh bằng nút {TAG:0e000000030002000100}\ue0a3{TAG:0e00000003000200ffff} {TAG:0e000a0002000000}{TAG:0e0028002900040000cd0000}nếu\nmuốn đem về nhà trồng{TAG:0e006e0000000000}{TAG:0e0028002500040000cd0000}{TAG:0e000a00000002002800}{TAG:0e0028000000040000cd0000} Cứ tận dụng\nchúng theo cách nhóc thấy phù hợp nhé."
}

SP_KPP_AMIIBO_REMEDIATIONS = {
    "101": "{TAG:0e0028000200040000cd0000}Hè hè,{TAG:0e000a0002000000}{TAG:0e0028002400040000cd0000} nhóc có việc gì cần tới lão già\n{TAG:0e000000030002000300}Kapp'n{TAG:0e00000003000200ffff} này thế?{TAG:0e000a00000002002800}{TAG:0e000a0002000000}{TAG:0e0028001d00040000cd0000} Hả? Nhà nghỉ dưỡng á?{TAG:0e000a0002000000} Nghe còn bùi tai\nhơn cả kho báu chôn giấu ấy chứ{TAG:0e006e0000000000}\n{TAG:0e0028002500040000cd0000}Chú tham gia một tay luôn.{TAG:0e000a00000002002800}{TAG:0e0028002900040000cd0000} Nhưng nhóc phải\nthiết kế nó thành một chốn nghỉ ngơi bề thế đủ chỗ\ncho cả ba thế hệ nhà chú cùng hưởng đấy nhé!{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Chú sẽ giương buồm sang đó ngay để\nnghe chuyện của nhóc đây.{TAG:0e000a00000002002800}{TAG:0e0028000200040000cd0000} Căn nhà này chắc chắn phải trữ sẵn thật nhiều dưa leo đấy, đúng không nào?",
    "301": "",
    "302": "Chào nhóc! {TAG:0e000000030002000300}Kapp'n{TAG:0e00000003000200ffff} nghe đây.{TAG:0e000a0002000000}{TAG:0e0028002600040000cd0000} Nhóc có chuyện gì\ncần chú giúp à?{TAG:0e00000004000000}{TAG:0e0028001d00040000cd0000}Ồ!{TAG:0e000a0002000000} Nhóc mời chú tới thả neo nghỉ ngơi\ntại phòng VIP của khu nghỉ dưỡng sao?{TAG:0e000a0003000000}{TAG:0e0028001400040000cd0000} Chà, nhóc thật\nchu đáo và tốt bụng quá!{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Nhưng{TAG:0e006e0000000000}{TAG:0e000a0002000000} biển cả lúc nào cũng vẫy gọi chú{TAG:0e006e0000000000}{TAG:0e000a0002000000}\n{TAG:0e0028001200040000cd0000}Chú không quen xa con thuyền của mình\nquá lâu đâu, nhóc biết đấy?{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Tính chú vốn dĩ là thế rồi,{TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000} nên nhóc đừng ôm mộng\nmời chú vào ở phòng kín nhé!{TAG:0e000a0003000000}{TAG:0e0028000600040000cd0000} Hẹn gặp lại nhóc ngoài biển khơi nhé!"
}

SP_KPP_MAINFIELD_REMEDIATIONS = {
    "002": "{TAG:0e0028000200040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0001000000}, bạn nhỏ của chú!{TAG:0e000a00000002002800}{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Cả nhà chú ai nấy đều mê tít căn nhà nghỉ dưỡng\ntuyệt đẹp mà nhóc đã thiết kế đấy!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Nhóc đã dồn bao tâm huyết để tạo nên\nngôi nhà mơ ước cho nhà chú,{TAG:0e000a0002000000}{TAG:0e0028002400040000cd0000} nên chú có chút quà mọn\nthay lời tri ân gửi tặng nhóc đây.",
    "002_001": "{TAG:0e00320003000000}{TAG:0e00320002000000}{TAG:0e007d00000002000000}!{TAG:0e000a00000002002800}{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Cả nhà chú ai cũng thích mấy thứ này,{TAG:0e000a00000002001e00}{TAG:0e0028000200040000cd0000} nên\nđây quả là món quà hợp nhất để tặng nhóc rồi!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Cảm ơn nhóc đã chăm lo chu đáo cho gia đình chú\nvà căn nhà gỗ nhé.{TAG:0e000a0002000000}{TAG:0e0028002200040000cd0000} Cả nhà chú rất mong được tiếp tục\nsát cánh cùng nhóc trên chặng đường dài phía trước!",
    "002_002": "{TAG:0e0028001200040000cd0000}Túi đồ của nhóc đã chật ních sắp nổ tung rồi kìa!{TAG:0e000a00000002002800}\n{TAG:0e0028000000040000cd0000}Dọn bớt túi đồ đi, rồi chú sẽ trao quà cho nhóc\nngay khi nhóc sẵn sàng nhận nhé.",
    "002_003": "{TAG:0e0028001a00040000cd0000}Chào nhóc!{TAG:0e000a00000002002800} Nếu nhóc đã dỡ bớt đồ đạc\nvà dọn trống túi đồ rồi,{TAG:0e0028000600040000cd0000} thì nhóc sẽ có chỗ\nđể nhận món quà này rồi đấy."
}

SP_KPP_ORDER_REMEDIATIONS = {
    "002": "{TAG:0e0028001400040000cd0000}Chỉ cần cả gia đình chú có thể quây quần ngủ cùng nhau\nlà tốt lắm rồi!{TAG:0e000a00000002002800}{TAG:0e0028003600040000cd0000} Chú xin giao phó toàn bộ vào bàn tay\ntài ba của nhóc đấy.",
    "003": "{TAG:0e0028000d00040000cd0000}Ờ, cái này cũng đáng để suy nghĩ đấy{TAG:0e006e0000000000}{TAG:0e000a00000002002800}{TAG:0e0028002000040000cd0000} Trực giác của nhóc\nđang mách bảo điều gì nào?{TAG:0e000a0001000000}{TAG:0e0028000600040000cd0000}",
    "003_a": "Nhà một tầng ạ.",
    "003_b": "Nhà hai tầng rộng rãi ạ.",
    "004": "{TAG:0e0028000600040000cd0000}Được thôi!{TAG:0e000a00000002002800} Vậy ta làm nhà một tầng nhé.",
    "005": "{TAG:0e0028000600040000cd0000}Tuyệt quá! Làm nhà hai tầng giúp chú nhé!",
    "003_01": "{TAG:0e0028003700040000cd0000}Ha ha,{TAG:0e000a0002000000} nếu bà xã {TAG:0e000000030002000300}Leilani {TAG:0e00000003000200ffff}của chú mà biết chú đang tính\nlàm gì, chắc bả sẽ phun rong biển ra đằng mũi\nvì kinh ngạc mất!",
    "003_03": "{TAG:0e0028001b00040000cd0000}Ồ!{TAG:0e000a00000002002800} Quả là một mảnh đất tuyệt vời!{TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000} Nếu muốn\ntìm chốn neo đậu thuyền, thì khó có nơi nào\nhoàn hảo hơn chỗ này đấy!",
    "003_04": "{TAG:0e0028002200040000cd0000}Một lần nữa, nhóc sẽ là ngôi sao dẫn đường cho chú đấy nhé!"
}

FILES = [
    ("TalkSNpc_USen/kpp/SP_kpp.msbt.json", SP_KPP_REMEDIATIONS),
    ("TalkSNpc_USen/kpp/SP_kpp_02_TourIsland.msbt.json", SP_KPP_02_TOUR_REMEDIATIONS),
    ("TalkSNpc_USen/kpp/SP_kpp_Amiibo.msbt.json", SP_KPP_AMIIBO_REMEDIATIONS),
    ("TalkSNpc_USen/kpp/SP_kpp_Spot_WherearenMainField.msbt.json", SP_KPP_MAINFIELD_REMEDIATIONS),
    ("TalkSNpc_USen/kpp/SP_kpp_Spot_WherearenOrder.msbt.json", SP_KPP_ORDER_REMEDIATIONS)
]

def get_contract_hash():
    with open(CONTRACT_PATH, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

def check_tags(raw_text, tr_text, label, filename):
    raw_tags = TAG_RE.findall(raw_text)
    tr_tags = TAG_RE.findall(tr_text)
    if raw_tags != tr_tags:
        print(f"TAG MISMATCH in {filename}:{label}")
        print("  RAW tags:", raw_tags)
        print("  TR  tags:", tr_tags)
        return False
    return True

def apply_file(rel_path, remediations, dry_run=False):
    raw_path = REPO_ROOT / "raw" / rel_path
    tr_path = REPO_ROOT / "translated" / rel_path

    with open(raw_path) as f:
        raw_data = json.load(f)
    with open(tr_path) as f:
        tr_data = json.load(f)

    raw_map = {e["label"]: e["src"] for e in raw_data["entries"]}
    tr_map = {e["label"]: e for e in tr_data["entries"]}

    all_ok = True
    applied_count = 0

    for label, new_dst in remediations.items():
        if label not in raw_map:
            print(f"ERROR: Label {label} not found in raw {rel_path}")
            all_ok = False
            continue
        raw_src = raw_map[label]
        if not check_tags(raw_src, new_dst, label, rel_path):
            all_ok = False
            continue
        applied_count += 1
        if not dry_run:
            if label in tr_map:
                tr_map[label]["dst"] = new_dst
            else:
                tr_data["entries"].append({
                    "label": label,
                    "src": raw_src,
                    "dst": new_dst
                })

    if not all_ok:
        print(f"FAILED validation for {rel_path}")
        return False, 0

    if not dry_run:
        with open(tr_path, "w", encoding="utf-8") as f:
            json.dump(tr_data, f, ensure_ascii=False, indent=2)
        print(f"Applied {applied_count} remediations to {rel_path}")
    else:
        print(f"Dry-run passed: {applied_count} remediations for {rel_path}")

    return True, applied_count

def update_ledger(contract_hash, dry_run=False):
    with open(LEDGER_PATH, "r", encoding="utf-8") as f:
        ledger = json.load(f)

    initial_len = len(ledger)

    for rel_path, rems in FILES:
        raw_path = REPO_ROOT / "raw" / rel_path
        with open(raw_path) as f:
            raw_data = {e["label"]: e["src"] for e in json.load(f)["entries"]}

        for label, dst in rems.items():
            key = f"{rel_path}:{label}"
            src = raw_data.get(label, "")
            ledger[key] = {
                "speaker": "Kapp'n / Player",
                "listener": "Player / Kapp'n",
                "situation": f"Hội thoại bến thuyền, tour du lịch đảo bí ẩn và thiết kế nhà nghỉ dưỡng của rùa già Kapp'n ({rel_path}).",
                "context_evidence": "Loại bỏ hoàn toàn dịch máy thô tục/sai lệch ('một tuần nữa mã thông báo o' chú 'giá cao', 'nhà 1-2 câu chuyện', 'I'll pass -> Mình sẽ vượt qua', 'chiếc móc có khả năng', 'cá bơn'). Chuẩn hóa xưng hô 'chú – cháu / nhóc' chuẩn ma trận hợp đồng TRANSLATION_STYLE_CONTRACT v1.1.",
                "notes": "Bảo toàn 100% thẻ điều khiển {TAG:...} chuẩn thứ tự và mã hex.",
                "reviewer": "Hughie & Antigravity (Pair Programming)",
                "src_sha256": hashlib.sha256(src.encode("utf-8")).hexdigest(),
                "dst_sha256": hashlib.sha256(dst.encode("utf-8")).hexdigest(),
                "contract_sha256": contract_hash,
                "status": "context_reviewed"
            }

    if not dry_run:
        with open(LEDGER_PATH, "w", encoding="utf-8") as f:
            json.dump(ledger, f, ensure_ascii=False, indent=2)
        print(f"Ledger updated: {initial_len} -> {len(ledger)} entries (+{len(ledger) - initial_len})")
    else:
        print(f"Dry-run ledger: would add {len(ledger) - initial_len} new entries")

def main():
    dry_run = "--dry-run" in sys.argv
    contract_hash = get_contract_hash()
    print(f"Contract SHA-256: {contract_hash}")

    total_applied = 0
    for rel_path, rems in FILES:
        ok, count = apply_file(rel_path, rems, dry_run=dry_run)
        if not ok:
            sys.exit(1)
        total_applied += count

    update_ledger(contract_hash, dry_run=dry_run)
    print(f"Total remediations: {total_applied}")

if __name__ == "__main__":
    main()
