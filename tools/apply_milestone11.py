#!/usr/bin/env python3
"""
tools/apply_milestone11.py
Milestone 11: Hiệu đính 95 nhãn trong SP_tkk.msbt.json và 19 nhãn trong SP_tkk_HotelGuest.msbt.json
Hoàn thành 100% toàn bộ hội thoại K.K. Slider trên đảo và khách sạn VIP.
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

SP_TKK_REMEDIATIONS = {
    "007": "{TAG:0e002d000600040000cd0000}Sao nào, {TAG:0e000a0001000000}cậu có nhã hứng nghe một bản nhạc không?",
    "007_b": "{TAG:0e0028002700040000cd0000}Cảm ơn anh, để khi khác nhé.",
    "011_a": "{TAG:0e0028002500040000cd0000}Biểu diễn đi nào!",
    "011_b": "{TAG:0e0028002700040000cd0000}Cảm ơn anh, để khi khác nhé.",
    "012": "{TAG:0e002d000400040000cd0000}Tối nay không tiện à?{TAG:0e000a0002000000} Tôi hiểu mà.\nChính tôi giờ cũng mệt phờ người rồi.",
    "013": "Gương mặt này quen lắm nhé.{TAG:0e000a0002000000} Cậu từng đến nghe tôi\nbiểu diễn rồi đúng không?{TAG:0e000a0004000000} Tối nay cậu có nhã hứng\n{TAG:0e000a0002000000}{TAG:0e002d000600040000cd0000}nghe một bản nhạc không?",
    "013_a": "{TAG:0e0028002500040000cd0000}Biểu diễn đi nào!",
    "013_b": "{TAG:0e0028002700040000cd0000}Cảm ơn anh, để khi khác nhé.",
    "014": "{TAG:0e002d000400040000cd0000}Chà chà.{TAG:0e000a00000002002800}{TAG:0e0028000000040000cd0000} Chẳng phải là fan ruột số một\ncủa tôi đây sao.{TAG:0e000a0004000000} {TAG:0e002d000600040000cd0000}Tối nay cậu lại ghé qua {TAG:0e000a0002000000}để nghe thêm\nmột bản nhạc nữa à?",
    "014_a": "{TAG:0e0028002500040000cd0000}Biểu diễn đi nào!",
    "014_b": "{TAG:0e0028002700040000cd0000}Cảm ơn anh, để khi khác nhé.",
    "015": "Có gì vui không, {TAG:0e006e0001000000}.{TAG:0e000a0002000000}{TAG:0e002d000500040000cd0000}\nCó cậu ở đây không khí lúc nào cũng sôi nổi\nhẳn lên.{TAG:0e000a0004000000} {TAG:0e002d000600040000cd0000}Tối nay cậu có hứng nghe một bản nhạc không?",
    "015_a": "{TAG:0e0028002500040000cd0000}Biểu diễn đi nào!",
    "015_b": "{TAG:0e0028002700040000cd0000}Cảm ơn anh, để khi khác nhé.",
    "016": "{TAG:0e002d000400040000cd0000}Buổi diễn chưa thể trọn vẹn nếu thiếu đi\nsự có mặt của cậu đấy,{TAG:0e000a0002000000} {TAG:0e006e0001000000}.{TAG:0e0028000000040000cd0000}{TAG:0e00000004000000}{TAG:0e002d000600040000cd0000}Cậu có muốn tôi gảy vài nốt đàn\ncho cậu nghe không?",
    "016_a": "{TAG:0e0028002500040000cd0000}Tuyệt quá, mình rất muốn nghe!",
    "016_b": "{TAG:0e0028002700040000cd0000}Cảm ơn anh, để khi khác nhé.",
    "017": "{TAG:0e002d000400040000cd0000}Thật tuyệt vời. Cứ như một giấc mơ vậy.{TAG:0e000a0002000000} Tôi biết ngay\nlà cậu sẽ ghé qua mà, {TAG:0e006e0001000000}.{TAG:0e0028000000040000cd0000}{TAG:0e000a0004000000}\n{TAG:0e002d000600040000cd0000}Cậu có nhã hứng nghe một bản nhạc không?",
    "017_a": "{TAG:0e0028002500040000cd0000}Biểu diễn đi nào!",
    "017_b": "{TAG:0e0028002700040000cd0000}Cảm ơn anh, để khi khác nhé.",
    "018": "{TAG:0e002d000400040000cd0000}Này, {TAG:0e006e0001000000}. Cậu đúng là\ntuyệt nhất trần đời.{TAG:0e000a0002000000} Mừng vì cậu đã đến.{TAG:0e0028000000040000cd0000}{TAG:0e000a0004000000} {TAG:0e002d000600040000cd0000}Đã sẵn sàng\nđể tôi cất lên tiếng đàn chưa?",
    "018_a": "{TAG:0e0028002500040000cd0000}Tất nhiên rồi!",
    "018_b": "{TAG:0e0028002700040000cd0000}Cảm ơn anh, để khi khác nhé.",
    "019": "{TAG:0e006e0000000000}{TAG:0e002d000500040000cd0000}Thật ấm lòng khi được mọi người yêu mến.{TAG:0e000a00000002002800}\n{TAG:0e0028000000040000cd0000}Cậu đã sẵn sàng{TAG:0e000a0001000000}{TAG:0e002d000600040000cd0000} nhún nhảy theo giai điệu\nmới nhất từ xứ sở âm nhạc chưa?",
    "019_a": "{TAG:0e0028002500040000cd0000}Tuyệt quá, mình rất muốn nghe!",
    "019_b": "{TAG:0e0028002700040000cd0000}Cảm ơn anh, để khi khác nhé.",
    "020": "Tối nay tôi đang rất có cảm xúc.{TAG:0e000a00000002002800}\n{TAG:0e002d000500040000cd0000}Nhất là {TAG:0e000a0002000000}khi thấy cậu cũng có mặt\nở đây chung vui.{TAG:0e000a0004000000} {TAG:0e002d000600040000cd0000}Cậu đã sẵn sàng nghe một bản nhạc chưa?",
    "020_a": "{TAG:0e0028002500040000cd0000}Biểu diễn đi nào!",
    "020_b": "{TAG:0e0028002700040000cd0000}Cảm ơn anh, để khi khác nhé.",
    "021": "Chẳng phải người anh em sành điệu luôn truyền\ncảm hứng cho từng bước chân của tôi đây sao. {TAG:0e00320003000000}{TAG:0e006e0001000000},{TAG:0e000a0002000000}{TAG:0e002d000600040000cd0000}\ncậu đã sẵn sàng để tôi phiêu hết mình trên phím đàn chưa?",
    "021_a": "{TAG:0e0028002500040000cd0000}Biểu diễn đi nào!",
    "021_b": "{TAG:0e0028002700040000cd0000}Cảm ơn anh, để khi khác nhé.",
    "022": "Chào buổi tối.{TAG:0e000a0002000000} Một đêm thật đẹp trời,{TAG:0e000a00000002002800} phải không.\n{TAG:0e002d000600040000cd0000}Cậu có muốn {TAG:0e000a0001000000}nghe một bản nhạc tối nay không?",
    "022_a": "{TAG:0e0028002500040000cd0000}Biểu diễn đi nào!",
    "022_b": "{TAG:0e0028002700040000cd0000}Cảm ơn anh, để khi khác nhé.",
    "023": "{TAG:0e002d000400040000cd0000}Xem ai đến này, các bạn khán giả thân mến.{TAG:0e000a0002000000}\nThế là tôi mãn nguyện rồi.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Chà, một khi cậu đã ở đây,{TAG:0e000a0002000000}{TAG:0e002d000600040000cd0000} sao\ntôi không dạo tặng cậu một bản nhạc\ncực đỉnh nhỉ?",
    "023_a": "{TAG:0e0028002500040000cd0000}Tất nhiên rồi!",
    "023_b": "{TAG:0e0028002700040000cd0000}Cảm ơn anh, để khi khác nhé.",
    "025": "Cậu có cảm nhận được giai điệu tôi vừa gửi gắm\nkhông?{TAG:0e000a00000002002800}{TAG:0e002d000600040000cd0000} Làm thêm một bản encore\nnữa nhé,{TAG:0e000a0002000000} người anh em?",
    "025_a": "{TAG:0e0028002500040000cd0000}Tuyệt quá, mình rất muốn nghe!",
    "025_b": "{TAG:0e0028002700040000cd0000}Cảm ơn anh, để khi khác nhé.",
    "026": "{TAG:0e002d000500040000cd0000}Tuyệt, tuyệt lắm.{TAG:0e000a0002000000}{TAG:0e002d000600040000cd0000} Cậu có yêu cầu bài nào không?{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Tôi có thể đàn lại một khúc ca quen thuộc, hoặc cậu\ncứ nói cho tôi biết tâm trạng hiện tại của cậu,{TAG:0e000a0002000000}\n{TAG:0e002d000500040000cd0000}rồi tôi sẽ phiêu theo cảm xúc đó.",
    "026_a": "Tùy anh chọn bài đó!",
    "026_b": "Mình đang có tâm trạng...",
    "026_c": "Cho mình nghe bài hát này.",
    "026_d": "{TAG:0e0028002700040000cd0000}Ừm, mình đổi ý rồi.",
    "027": "Được rồi, nói cho tôi nghe tên bản nhạc ruột của cậu nào.{TAG:0e000a0002000000}\n{TAG:0e002d000600040000cd0000}Bài đó tên là gì?",
    "028": "{TAG:0e002d000600040000cd0000}Cậu đổi ý rồi à?{TAG:0e000a0002000000} Vậy sao không\nnói cho tôi biết cậu muốn giai điệu\nhướng về đâu nhỉ?",
    "028_a": "Tùy anh chọn bài đó!",
    "028_b": "Mình đang có tâm trạng...",
    "028_c": "Cho mình nghe bài hát này.",
    "028_d": "{TAG:0e0028002700040000cd0000}Ừm, mình đổi ý rồi.",
    "029": "Ôi, người anh em à.{TAG:0e002d000500040000cd0000} Tôi chỉ có thể chơi bài đó\nvào những dịp thực sự đặc biệt thôi,{TAG:0e000a0002000000} hiểu chứ?{TAG:0e00000004000000}Cậu có {TAG:0e002d000600040000cd0000}giai điệu nào khác đang ngân vang\ntrong đầu không?",
    "029_a": "Tùy anh chọn bài đó!",
    "029_b": "Mình đang có tâm trạng...",
    "029_c": "Cho mình nghe bài hát này.",
    "029_d": "{TAG:0e0028002700040000cd0000}Ừm, mình đổi ý rồi.",
    "030": "{TAG:0e002d000400040000cd0000}Này,{TAG:0e000a0002000000} xem ai nắm được mật mã bí mật\nkìa.{TAG:0e000a0002000000}{TAG:0e002d000600040000cd0000} Sao cậu lại biết được\nbài hát ẩn của tôi hay thế?\n{TAG:0e002d000500040000cd0000}Hãy ngồi xuống và sẵn sàng thưởng thức\n{TAG:0e007d00000002000000}{TAG:0e006e0000000000}",
    "031": "{TAG:0e002d000400040000cd0000}Này,{TAG:0e000a0002000000} xem ai nắm được mật mã bí mật\nkìa.{TAG:0e000a0002000000}{TAG:0e002d000600040000cd0000} Sao cậu lại biết được\nbài hát ẩn của tôi hay thế?\nĐược rồi, các bạn khán giả gần xa. Hãy kiếm\nmột chỗ ngồi và{TAG:0e002d000500040000cd0000} cùng hướng đôi tai lắng nghe\n{TAG:0e007d00000002000000}.",
    "032": "Nói tôi nghe nào.{TAG:0e000a0002000000}{TAG:0e002d000600040000cd0000} Tâm trạng của bạn nhỏ\n{TAG:0e00320003000000}{TAG:0e006e0001000000} hôm nay ra sao?",
    "032_a": "Đang rất phấn khởi!",
    "032_b": "Hơi cáu kỉnh một chút...",
    "032_c": "Thảnh thơi thư thái.",
    "032_d": "Hơi buồn một chút...",
    "032_e": "Cũng khó tả lắm...",
    "033": "Tuyệt,{TAG:0e002d000500040000cd0000} tôi bắt được tần số cảm xúc rồi.{TAG:0e000a0002000000} Ngồi xuống đi\nvà để tôi chơi đàn nhé.",
    "034": "Tuyệt, tôi bắt được cảm xúc rồi.{TAG:0e000a0002000000} Ngay khi mọi người\nan tọa nghỉ ngơi,{TAG:0e000a0002000000}{TAG:0e002d000500040000cd0000} tôi sẽ sẵn sàng hòa nhịp đàn.",
    "036": "{TAG:0e002d000400040000cd0000}Tùy tôi chọn bài,{TAG:0e000a0001000000} hả?{TAG:0e00000004000000}{TAG:0e006e0000000000}{TAG:0e000a0002000000}Tuyệt, {TAG:0e000a0002000000}tôi có ngay một bài cực bén cho cậu đây.{TAG:0e000a0004000000}\n{TAG:0e002d000500040000cd0000}Kiếm chỗ ngồi đi, rồi ta cùng hòa nhịp nào.",
    "037": "{TAG:0e002d000600040000cd0000}Tùy ý tôi chọn hả? {TAG:0e000a0002000000}Được thôi.{TAG:0e000a00000002002800}{TAG:0e0028000000040000cd0000} Bản nhạc này\nđúng là cực phẩm trong bộ sưu tập đấy.{TAG:0e000a0004000000} Kiếm một chỗ\nngồi đi,{TAG:0e000a0002000000} rồi tôi sẽ cất giọng hát cho cậu nghe.{TAG:0e00000004000000}Ồ, {TAG:0e000a0001000000}và nếu có ai muốn cùng lắng nghe\ngiai điệu, {TAG:0e000a0002000000}{TAG:0e002d000500040000cd0000}nhớ bảo họ kiếm chỗ ngồi yên vị nhé.",
    "042": "{TAG:0e002d000400040000cd0000}Chào người bạn,{TAG:0e000a0001000000} có gì vui không?{TAG:0e000a0004000000}{TAG:0e0028000000040000cd0000} Tôi tên là {TAG:0e000000030002000300}K.K.\nSlider{TAG:0e00000003000200ffff}.{TAG:0e000a00000002002800} Tôi ghé qua hòn đảo này chơi nhạc một thời gian\ntrước khi lại tiếp tục lên đường lưu diễn.{TAG:0e00000004000000}Tôi thực sự rất thích bầu không khí\ntrên hòn đảo này của các bạn.{TAG:0e000a0004000000} {TAG:0e002d000500040000cd0000}Nó truyền cho tôi nguồn cảm hứng\nmuốn dạo vài phím đàn.{TAG:0e00000004000000}{TAG:0e002d000600040000cd0000}Cậu thấy sao{TAG:0e000a0002000000} nếu ta cùng thưởng thức một bài hát?",
    "042_a": "{TAG:0e0028002500040000cd0000}Biểu diễn đi nào!",
    "042_b": "{TAG:0e0028002700040000cd0000}Cảm ơn anh, để khi khác nhé.",
    "050": "{TAG:0e002d000400040000cd0000}Chà, xem ai ghé đây này.{TAG:0e000a00000002002800} Hôm nay trông cậu\n{TAG:0e002d000500040000cd0000}rạng rỡ như ngôi sao sáng nhất trên bầu trời vậy.{TAG:0e000a0004000000}\n{TAG:0e002d000600040000cd0000}Cậu đã sẵn sàng nghe một bài hát chưa?",
    "050_a": "{TAG:0e0028002500040000cd0000}Biểu diễn đi nào!",
    "050_b": "{TAG:0e0028002700040000cd0000}Cảm ơn anh, để khi khác nhé.",
    "051": "{TAG:0e002d000400040000cd0000}Thế à?{TAG:0e000a00000002001e00} Tôi rất mong được đàn hát tặng\ncậu nhân ngày sinh nhật đặc biệt này đấy.",
    "052": "Tối nay tôi có một kế hoạch hơi khác\nmột chút.{TAG:0e002d000500040000cd0000}{TAG:0e000a0002000000} Tôi đến đây để hát một\nbản nhạc dành tặng một người bạn đặc biệt trên hòn đảo này.\n{TAG:0e002d000600040000cd0000}Giúp tôi một tay dẫn bạn ấy đến đây,\nđược chứ?",
    "053": "{TAG:0e002d000600040000cd0000}Cậu có muốn nghe lại bài hát đó không?",
    "053_a": "Nghe chứ!",
    "053_b": "Mình nghe thế đủ rồi.",
    "054": "{TAG:0e002d000400040000cd0000}Tôi hiểu mà.{TAG:0e000a00000002001e00} Nhưng không cần phải ngại ngùng đâu nhé.",
    "060": "{TAG:0e00320003000000}{TAG:0e006e0001000000}.{TAG:0e000a0002000000}{TAG:0e002d000600040000cd0000} Cậu rảnh một lát không?{TAG:0e000a0004000000}\nTôi muốn bàn với cậu chuyện này một chút.",
    "061": "{TAG:0e002d000600040000cd0000}Có ai tên là {TAG:0e0073000000020000cd} sống ở\n{TAG:0e006e0008000000} này không?{TAG:0e00000004000000}Tôi hỏi vậy là vì {TAG:0e005a002300020000cd} {TAG:0e005a002400020000cd}{TAG:0e000a0002000000} là\nsinh nhật của {TAG:0e0073000000020000cd}.{TAG:0e00000004000000}{TAG:0e002d000500040000cd0000}Chuyện riêng giữa tôi với cậu thôi nhé, tôi đang\ntính tổ chức một buổi diễn sinh nhật đặc biệt\ndành tặng bạn ấy.{TAG:0e00000004000000}Và{TAG:0e000a0002000000} tôi cũng muốn gom vài lời chúc\nsinh nhật từ mọi người nữa.{TAG:0e000a0003000000}\n{TAG:0e002d000600040000cd0000}Cậu có muốn tham gia cùng không?",
    "061_a": "{TAG:0e0028002500040000cd0000}Tất nhiên rồi!",
    "061_b": "{TAG:0e0028002700040000cd0000}Thôi, cảm ơn anh.",
    "062": "Tuyệt lắm.{TAG:0e000a00000002001e00}{TAG:0e002d000600040000cd0000} Lời nhắn của cậu là gì?",
    "063": "{TAG:0e002d000400040000cd0000}Chưa muốn à?{TAG:0e000a0004000000} Được thôi,{TAG:0e000a0002000000} nếu đổi ý thì cậu\nbiết tìm tôi ở đâu rồi đấy{TAG:0e002d000500040000cd0000}.",
    "065": "{TAG:0e002d000400040000cd0000}Được rồi.{TAG:0e000a0003000000}{TAG:0e002d000500040000cd0000} Tôi đã ghi nhận lời nhắn.",
    "066": "Còn cậu thì sao?{TAG:0e000a0002000000}{TAG:0e002d000600040000cd0000} Hôm nay cậu cũng muốn nghe\nmột bài hát chứ?",
    "066_a": "{TAG:0e0028002500040000cd0000}Biểu diễn đi nào!",
    "066_b": "{TAG:0e0028002700040000cd0000}Cảm ơn anh, để khi khác nhé.",
    "067": "Cậu thấy sao nào?{TAG:0e000a0002000000}{TAG:0e002d000600040000cd0000} Còn thời gian nghe thêm\nmột bản nhạc nữa chứ?",
    "067_a": "{TAG:0e0028002500040000cd0000}Biểu diễn đi nào!",
    "067_b": "{TAG:0e0028002700040000cd0000}Cảm ơn anh, để khi khác nhé.",
    "080": "Hiện tại tôi chưa nhận yêu cầu bài hát đâu.{TAG:0e000a0002000000}{TAG:0e002d000500040000cd0000}\nTôi chỉ muốn đàn hát tự do theo cảm xúc thôi.{TAG:0e000a0002000000} Cứ để\nâm nhạc dẫn lối đến bất cứ nơi nào nó muốn."
}

SP_TKK_HOTELGUEST_REMEDIATIONS = {
    "001": "{TAG:0e003c0014000000}",
    "001_01": "{TAG:0e0028002500040000cd0000}Hóa ra đây là căn phòng V.I.P dành riêng cho\nnghệ sĩ biểu diễn à?{TAG:0e000a00000002002800} Tôi không khoái mấy cái danh xưng\nmàu mè lắm, nhưng không gian này thì tôi ưng rồi đấy.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Những nơi thế này khiến đuôi tôi muốn vẫy tít mù.{TAG:0e000a00000002002800}\nCó lẽ tôi sẽ ngả lưng thư giãn và cho đôi chân\nnghỉ ngơi một chút.{TAG:0e000a0002000000} {TAG:0e0028002200040000cd0000}Cảm ơn cậu nhé.",
    "101": "{TAG:0e003c0014000000}",
    "101_01": "{TAG:0e0028002200040000cd0000}Tôi đã hy vọng đôi ta sẽ có một dịp\ntái ngộ.{TAG:0e000a0002000000} Tôi có thêm một lời \"cảm ơn\"\ntại đây, và nó được gửi trọn đến cậu đấy.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Không gì sánh bằng chút khoảng lặng nghỉ ngơi để khơi gợi\nvài nốt nhạc từ tận đáy tâm hồn.{TAG:0e000a00000002002800} {TAG:0e0028000200040000cd0000}Cảm ơn cậu\nvì đã tạo nên nơi này.",
    "102": "{TAG:0e003c0014000000}",
    "102_01": "{TAG:0e0028000200040000cd0000}Xem ai tới này!{TAG:0e000a0002000000} Tôi đang ngồi nghỉ ngơi\nthảnh thơi một chút.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Thật tuyệt khi được thấy nhiều gương mặt\nthân quen.{TAG:0e000a00000002002800} Giờ tôi mới cảm nhận được không khí sôi nổi\ntừ phía hàng ghế khán giả chứ không phải từ sân khấu.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Ngoài ra, tôi muốn giữ mọi thứ ở đây thật\nlắng đọng và thư thái.{TAG:0e000a00000002002800} Nếu cậu muốn nán lại ngồi chơi\nmột lát,{TAG:0e000a0002000000} {TAG:0e0028002400040000cd0000}thì cứ tự nhiên nhé.",
    "201": "{TAG:0e003c0014000000}",
    "201_01": "{TAG:0e0028003900040000cd0000}Tôi có một thói quen nhỏ trước khi để âm nhạc\nlấp đầy đôi tai cụp này{TAG:0e006e0000000000}\nnhấm nháp một tách cà phê mới pha nóng hổi.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Ừ, hương vị hạt cà phê chính là chân ái\ntrong lòng tôi.{TAG:0e000a00000002002800} Tôi luôn uống cà phê đen,{TAG:0e000a0001000000} mộc mạc nguyên bản\nnhất như chất jazz tự nhiên vốn có.",
    "201_02": "Ngồi xuống đi,{TAG:0e000a0002000000} lắng tai nghe,{TAG:0e000a0002000000} {TAG:0e0028002400040000cd0000}rồi ta sẽ bắt đầu\nbuổi biểu diễn này.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Đùa thôi, tôi chỉ trêu cậu chút thôi.{TAG:0e000a0002000000} Tiếc là\nhôm nay tôi không diễn đâu.{TAG:0e00000004000000}{TAG:0e0028003a00040000cd0000}Nhưng hãy lắng nghe thật kỹ nhé.{TAG:0e000a00000002002800} Vẫn còn biết bao\ngiai điệu quanh ta—từ tiếng gió và\nbiển cả.{TAG:0e000a0002000000} Giúp tâm hồn luôn giữ đúng nhịp điệu.",
    "201_03": "{TAG:0e0028002200040000cd0000}Du lịch một mình à?{TAG:0e000a0002000000} Một cuộc sống tự do\ntự tại chứ gì?{TAG:0e000a00000002002800} Như thế cũng rất tuyệt, nhưng dừng chân\nan cư cũng hay không kém.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Một khi đôi chân cậu đã gắn bó với\nmột vùng đất,{TAG:0e000a0001000000} cậu sẽ bắt đầu cảm nhận được nơi\nmình thực sự thuộc về.",
    "201_04": "{TAG:0e0028002500040000cd0000}Cuộc sống là một khúc nhịp điệu, và tôi thích cách căn phòng\nnày làm nó lắng dịu lại.{TAG:0e000a0002000000} Đã qua vài khuông nhạc\nrồi tôi mới lại cảm thấy thư thái đến thế.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Không gì sánh bằng chút thời gian dạo phím ngẫu hứng\ncho buổi diễn kế tiếp.{TAG:0e000a00000002002800} {TAG:0e0028002400040000cd0000}Người hâm mộ của tôi cứ chuẩn bị\nđón chờ điều đặc biệt nhé.",
    "201_05": "{TAG:0e0028002500040000cd0000}Làm một người nghệ sĩ giúp tôi gặp gỡ biết bao chàng trai,\ncô gái sành điệu và đủ mọi tính cách trên đời.{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Không gì tuyệt vời bằng việc ngắm nhìn biển nụ cười\nđung đưa theo từng phím đàn của tôi.{TAG:0e000a0002000000} Đó chính là điều\nkhiến thế giới của tôi luôn tràn đầy ý nghĩa.",
    "202": "{TAG:0e003c0014000000}",
    "202_01": "",
    "202_02": "",
    "301": "{TAG:0e003c0014000000}",
    "301_01": "",
    "302": "{TAG:0e003c0014000000}",
    "302_01": ""
}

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
    raw_tkk_path = REPO_ROOT / "raw/TalkSNpc_USen/tkk/SP_tkk.msbt.json"
    raw_hotel_path = REPO_ROOT / "raw/TalkSNpc_USen/tkk/SP_tkk_HotelGuest.msbt.json"

    with open(raw_tkk_path) as f:
        raw_tkk = {e["label"]: e["src"] for e in json.load(f)["entries"]}
    with open(raw_hotel_path) as f:
        raw_hotel = {e["label"]: e["src"] for e in json.load(f)["entries"]}

    # Update SP_tkk
    for label, dst in SP_TKK_REMEDIATIONS.items():
        key = f"TalkSNpc_USen/tkk/SP_tkk.msbt.json:{label}"
        src = raw_tkk.get(label, "")
        ledger[key] = {
            "speaker": "K.K. Slider / Player",
            "listener": "Player / K.K. Slider",
            "situation": "Hội thoại tương tác, chọn bài hát, encore, sinh nhật và dạo đàn của K.K. Slider tại quảng trường thị trấn.",
            "context_evidence": f"Loại bỏ triệt để dịch máy thô ('Làm cho tôi một viên rắn', 'yêu cầu họ tự trồng', 'bắt đầu sủa cậu', 'sự lựa chọn của lứa', 'đặt gan trong bước', 'Một chút xanh...'). Chuẩn hóa tiếng lóng jazz và đại từ theo ma trận TRANSLATION_STYLE_CONTRACT v1.1.",
            "notes": "Bảo toàn 100% thẻ điều khiển {TAG:...} chuẩn thứ tự và mã hex.",
            "reviewer": "Hughie & Antigravity (Pair Programming)",
            "src_sha256": hashlib.sha256(src.encode("utf-8")).hexdigest(),
            "dst_sha256": hashlib.sha256(dst.encode("utf-8")).hexdigest(),
            "contract_sha256": contract_hash,
            "status": "context_reviewed"
        }

    # Update SP_tkk_HotelGuest
    for label, dst in SP_TKK_HOTELGUEST_REMEDIATIONS.items():
        key = f"TalkSNpc_USen/tkk/SP_tkk_HotelGuest.msbt.json:{label}"
        src = raw_hotel.get(label, "")
        ledger[key] = {
            "speaker": "K.K. Slider",
            "listener": "Player",
            "situation": "K.K. Slider nghỉ ngơi tại phòng khách VIP trong khu nghỉ dưỡng DLC, trò chuyện về âm nhạc, cà phê và cuộc sống nghệ sĩ.",
            "context_evidence": f"Hiệu đính toàn bộ lời thoại nghệ sĩ: 'bean brew' -> hương vị hạt cà phê, 'paws a pause' -> cho đôi chân nghỉ ngơi, 'noodle out the next gig' -> dạo phím ngẫu hứng cho buổi diễn, loại bỏ 'ăn mì' và 'quán đậu'.",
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

    ok1, count1 = apply_file("TalkSNpc_USen/tkk/SP_tkk.msbt.json", SP_TKK_REMEDIATIONS, dry_run=dry_run)
    if not ok1:
        sys.exit(1)

    ok2, count2 = apply_file("TalkSNpc_USen/tkk/SP_tkk_HotelGuest.msbt.json", SP_TKK_HOTELGUEST_REMEDIATIONS, dry_run=dry_run)
    if not ok2:
        sys.exit(1)

    update_ledger(contract_hash, dry_run=dry_run)
    print(f"Total remediations: {count1 + count2}")

if __name__ == "__main__":
    main()
