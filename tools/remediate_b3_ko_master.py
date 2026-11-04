#!/usr/bin/env python3
"""
tools/remediate_b3_ko_master.py

Hiệu đính 42 chuỗi của Cranky Villagers (B3_Ko):
- Persona: Bác già khó tính nhưng giàu tình cảm, xưng 'bác', gọi người chơi 'cháu' / 'nhóc'.
- CẤM: Gọi người chơi là 'bạn' hoặc 'mình', xưng 'mình' thay vì 'bác'.
- Sửa dứt điểm các lỗi dịch máy ngớ ngẩn (câu chuyện thứ hai, tình cháu lộn xộn, người bạn bị phạt...).
- Bảo toàn 100% {TAG:...} qua check_tags đối chiếu với raw/.
"""

import os
import sys
import json

REPO_ROOT = "/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa"
sys.path.insert(0, os.path.join(REPO_ROOT, "tools"))
from translation_review import check_tags

UPDATES = {
    # 00: KO_Greet_House1:015
    ("translated/TalkNNpc_USen/B3_Ko/Greet/KO_Greet_House1.msbt.json", "015"):
        "{TAG:0e0028000600040000cd0000}Hứng chí muốn ghé qua nơi ẩn náu của bác đấy hả,\n"
        "nhóc {TAG:0e006e0005000000}?{TAG:0e000a000f0002000001}",

    # 01: KO_FreeB_Spot:009
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeB_Spot.msbt.json", "009"):
        "{TAG:0e001400020002000acd}{TAG:0e0028001a00040000cd0000}Nhà của cháu rộng rãi quá ta!{TAG:0e000a0003000000} {TAG:0e0028000d00040000cd0000}Cháu\n"
        "làm gì cho hết đống không gian thênh thang đó chứ{TAG:0e000a0001000000}?{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0028003600040000cd0000}Dù chưa xây tầng hai,{TAG:0e000a0002000000}\n"
        "nhưng nơi này chẳng khác nào\n"
        "cả một tòa lâu đài rồi đấy,{TAG:0e000a0002000000} {TAG:0e006e0003000000}!",

    # 02: KO_FreeB_Spot:116
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeB_Spot.msbt.json", "116"):
        "{TAG:0e0028003900040000cd0000}Có thể điều này làm cháu bất ngờ,{TAG:0e000a0002000000} nhưng bác\n"
        "vẫn luôn là một fan cứng của {TAG:0e000000030002000100}viện bảo tàng{TAG:0e00000003000200ffff} đấy,{TAG:0e000a0002000000}\n"
        "{TAG:0e0028002500040000cd0000}nhất là kiểu bảo tàng lịch sử tự nhiên.{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Hồi xưa bác hay vòi phụ huynh dắt đi{TAG:0e000a0002000000} để\n"
        "bác tha hồ đứng ngắm nghía mấy bộ xương khủng long\n"
        "cổ lỗ sĩ bám đầy bụi,{TAG:0e000a0002000000} {TAG:0e006e0005000000}{TAG:0e000a0001000000}{TAG:0e006e0000000000}",

    # 03: KO_FreeD_RumorP_Action:115
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "115"):
        "{TAG:0e0028000200040000cd0000}Cháu đúng là có cả một hội bạn đông đảo\n"
        "ghê gớm đấy,{TAG:0e000a0002000000} {TAG:0e006e0003000000}!{TAG:0e00000004000000}Ý bác là,{TAG:0e0028003b00040000cd0000}{TAG:0e000a0002000000} hôm qua cứ như thể bạn bè của cháu chiếm trọn\n"
        "cả hòn đảo này vậy,{TAG:0e000a0002000000} {TAG:0e006e0005000000}!{TAG:0e000a0002000000}",

    # 04: KO_FreeD_RumorP_Action:130
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "130"):
        "{TAG:0e0028002200040000cd0000}Bác nghe nói hôm qua cháu tự tay hái cả đống\n"
        "hoa quả đấy à, {TAG:0e006e0003000000}!{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Cháu... ờ,{TAG:0e000a0002000000} không tính một mình ăn hết\n"
        "ngần ấy quả đấy chứ,{TAG:0e000a0002000000} đúng không?{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}Ăn nhiều đồ ngọt quá là đau bụng ra trò\n"
        "đấy nhé,{TAG:0e000a0002000000} {TAG:0e006e0005000000}.",

    # 05: KO_FreeC_FurnitureN_Genre:021
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeC_FurnitureN_Genre.msbt.json", "021"):
        "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028000000040000cd0000}Đang mải ngắm nghía người bạn có vây của bác đấy hả?{TAG:0e000a0002000000}\n"
        "{TAG:0e0028003100040000cd0000}Bác cực thích nhìn nó rẽ nước bơi lội.\n"
        "{TAG:0e000a0001000000}Làm bác nhớ lại thời trai trẻ của mình ghê.{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028002900040000cd0000}Dạo này bác không còn bơi lội nhiều nữa,\n"
        "nhưng chú nhóc bơi lội tung tăng đó là đủ bơi thay\n"
        "cho cả hai bác cháu mình rồi, {TAG:0e006e0006000000}.",

    # 06: KO_FreeB_Furniture_Genre:017
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeB_Furniture_Genre.msbt.json", "017"):
        "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028001b00040000cd0000}Cháu có món {TAG:0e007d00000002000000} đẹp đấy!\n"
        "{TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000}Nó làm bác nhớ đến thời còn ở quê nhà.{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028002900040000cd0000}Bác cá là cháu đã phải tốn không ít công sức\n"
        "để tìm được món đó đấy, {TAG:0e006e0006000000}!",

    # 07: KO_FreeC_FurnitureP_Genre:003
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeC_FurnitureP_Genre.msbt.json", "003"):
        "{TAG:0e001400020002000acd}{TAG:0e0028001a00040000cd0000}Ồ, cháu cũng mê âm nhạc à?{TAG:0e000a0002000000} Chắc chắn\n"
        "là bác không nhìn nhầm món {TAG:0e007d00000002000000}\n"
        "đó rồi!{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028000200040000cd0000}Bác đoán gu âm nhạc của cháu cũng tương tự\n"
        "như phong cách của cháu vậy...{TAG:0e000a0002000000} {TAG:0e0028003700040000cd0000}khá là độc đáo đấy,\n"
        "{TAG:0e006e0006000000}!",

    # 08: KO_FreeF_CatchInsectFes:001
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeF_CatchInsectFes.msbt.json", "001"):
        "{TAG:0e0028002500040000cd0000}Đến ngày rồi đấy nhóc.{TAG:0e000a0002000000} {TAG:0e000000030002000100}Bug-Off{TAG:0e00000003000200ffff} đã chính thức\n"
        "bắt đầu!{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Cháu tính ngồi rung đùi hưởng gió cả ngày,{TAG:0e000a0002000000}\n"
        "hay là xách lưới đi bắt vài con bọ đây hả,\n"
        "{TAG:0e006e0005000000}?",

    # 09: KO_FreeA_Want:105_03
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeA_Want.msbt.json", "105_03"):
        "{TAG:0e0028003700040000cd0000}Không phải bác thấy cô đơn hay gì đâu nhé,{TAG:0e000a0002000000}\n"
        "{TAG:0e0028000200040000cd0000}nhưng nếu cháu muốn ghé qua chơi thêm lần nữa,{TAG:0e000a0002000000}\n"
        "thì bác không phản đối đâu đấy, {TAG:0e006e0005000000}.",

    # 10: KO_FreeB_Weather:009
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeB_Weather.msbt.json", "009"):
        "{TAG:0e0028002000040000cd0000}Cháu có bao giờ nhìn lên mây và thấy\n"
        "chúng trông giống hình gì đó không,{TAG:0e000a0002000000} {TAG:0e006e0005000000}?{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Bác cá cháu chỉ toàn nhìn thấy mấy thứ ngộ nghĩnh\n"
        "như kem ốc quế hay bóng bay thôi đúng không.{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Còn bác á? {TAG:0e000a0002000000}Bác chỉ thấy một hóa đơn chưa thanh toán\n"
        "khổng lồ đang lơ lửng trên trời thôi. {TAG:0e000a0002000000}{TAG:0e0028001400040000cd0000}Gahaha!",

    # 11: KO_FreeC_Furniture_Theme:009
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeC_Furniture_Theme.msbt.json", "009"):
        "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028001b00040000cd0000}Ồ! {TAG:0e000a0002000000}Đang ngắm món {TAG:0e007d00000002000000}\n"
        "của bác đấy à?{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028002500040000cd0000}Bác đã cất công săn lùng nó mãi mới được đấy.{TAG:0e000a0002000000}\n"
        "Trông phong cách cổ điển này rất hợp với bác,\n"
        "cháu có thấy thế không, {TAG:0e006e0006000000}?",

    # 12: KO_FreeD_RumorP_Action:109
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "109"):
        "{TAG:0e0028002000040000cd0000}Hôm qua cháu bắt được nhiều cá lắm hả,\n"
        "{TAG:0e006e0003000000}?{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Người già như bác đây đi câu cá chủ yếu là để\n"
        "tìm chút bình yên tĩnh lặng thôi,{TAG:0e000a0002000000} chứ thấy cháu\n"
        "giật cần liên tục thế bác cũng nể đấy, {TAG:0e006e0005000000}!",

    # 13: KO_FreeD_RumorP_Action:142
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "142"):
        "{TAG:0e0028002200040000cd0000}Bác nghe nói hôm qua cháu vung lưới bắt bọ\n"
        "nhiệt tình lắm đúng không, {TAG:0e006e0003000000}?{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Tuổi trẻ tràn trề năng lượng thật đấy!{TAG:0e000a0002000000}\n"
        "Bác mà chạy theo lũ bọ như cháu thì lưng bác\n"
        "kêu răng rắc từ lâu rồi, {TAG:0e006e0005000000}!",

    # 14: KO_FreeD_RumorP_Action:150
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "150"):
        "{TAG:0e0028002000040000cd0000}Này,{TAG:0e000a0002000000} cháu mới đổi kiểu tóc hay đổi gu ăn mặc đấy à?{TAG:0e000a0002000000}\n"
        "{TAG:0e0028002500040000cd0000}Trông bảnh bao ra phết đấy!{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Thỉnh thoảng đổi gió chút cũng hay,{TAG:0e000a0002000000}\n"
        "chứ già như bác đây mấy chục năm nay vẫn chỉ một bộ này thôi,\n"
        "{TAG:0e006e0005000000}. {TAG:0e0028001400040000cd0000}Gahaha!",

    # 15: KO_FreeD_RumorP_Action:151
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "151"):
        "{TAG:0e0028002200040000cd0000}Hôm qua bác thấy cháu loay hoay sắp xếp lại\n"
        "đồ đạc trong nhà suốt cả buổi đấy nhé, {TAG:0e006e0003000000}!{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Trang trí lại nhà cửa cũng vui mà,{TAG:0e000a0002000000}\n"
        "nhưng đừng có bê vác đồ nặng quá kẻo cụp lưng như bác đấy,\n"
        "{TAG:0e006e0005000000}!",

    # 16: KO_FreeD_RumorP_Action:153
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "153"):
        "{TAG:0e0028002000040000cd0000}Hôm qua cháu ra biển lặn ngụp bắt hải sản suốt đấy à,\n"
        "{TAG:0e006e0003000000}?{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Nước biển mát mẻ thì thích thật đấy,{TAG:0e000a0002000000}\n"
        "nhưng cẩn thận kẻo bị chuột rút nhé nhóc, {TAG:0e006e0005000000}!",

    # 17: KO_FreeD_RumorP_Action:154
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "154"):
        "{TAG:0e0028002200040000cd0000}Bác nghe nói hôm qua cháu cuốc đất làm vườn\n"
        "hăng say lắm đúng không, {TAG:0e006e0003000000}?{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Làm vườn là một cách rèn luyện sức khỏe tuyệt vời đấy!{TAG:0e000a0002000000}\n"
        "Bác già này cũng thích ngắm hoa cỏ tốt tươi lắm,\n"
        "{TAG:0e006e0005000000}!",

    # 18: KO_FreeD_RumorP_Action:155
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "155"):
        "{TAG:0e0028002000040000cd0000}Hôm qua cháu nấu nướng món gì mà thơm phức\n"
        "cả một vùng thế hả, {TAG:0e006e0003000000}?{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Tự tay nấu được bữa ăn ngon lành là giỏi lắm đấy.{TAG:0e000a0002000000}\n"
        "Hôm nào có món gì ngon nhớ cho bác già này nếm thử với nhé,\n"
        "{TAG:0e006e0005000000}!",

    # 19: KO_FreeD_RumorP_Action:157
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "157"):
        "{TAG:0e0028002200040000cd0000}Hôm qua cháu ngồi cặm cụi ở bàn chế tạo suốt cả ngày đúng không,\n"
        "{TAG:0e006e0003000000}?{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Chế tạo đồ DIY tuy tốn công nhưng thú vị vô cùng.{TAG:0e000a0002000000}\n"
        "Cháu khéo tay thật đấy, {TAG:0e006e0005000000}!",

    # 20: KO_FreeD_RumorP_Action:158
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "158"):
        "{TAG:0e0028002000040000cd0000}Bác nghe bảo hôm qua cháu đi du lịch sang tận đảo khác chơi hả,\n"
        "{TAG:0e006e0003000000}?{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Đi đây đi đó mở mang tầm mắt là tốt lắm.{TAG:0e000a0002000000}\n"
        "Nhưng nhớ là không đâu bằng hòn đảo thân yêu của bác cháu mình đâu nhé,\n"
        "{TAG:0e006e0005000000}!",

    # 21: KO_FreeD_RumorP_Action:159
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "159"):
        "{TAG:0e0028002200040000cd0000}Hôm qua cháu gom góp được cả đống vỏ sò ngoài bãi biển đúng không,\n"
        "{TAG:0e006e0003000000}?{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Vừa đi dạo hóng gió vừa nhặt vỏ sò thư giãn phết nhỉ.{TAG:0e000a0002000000}\n"
        "Bác cũng thích tiếng sóng biển rì rào lắm, {TAG:0e006e0005000000}!",

    # 22: KO_FreeD_RumorP_Action:160
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "160"):
        "{TAG:0e0028002000040000cd0000}Bác nghe đồn hôm qua cháu đào được cả đống hóa thạch cổ xưa hả,\n"
        "{TAG:0e006e0003000000}?{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Đào được kho báu lịch sử dưới lòng đất thích thật đấy!{TAG:0e000a0002000000}\n"
        "Nhớ mang qua bảo tàng cho lão Blathers thẩm định nhé nhóc,\n"
        "{TAG:0e006e0005000000}!",

    # 23: KO_FreeD_RumorP_Action:161
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "161"):
        "{TAG:0e0028002200040000cd0000}Hôm qua cháu tưới nước cho đám hoa suốt cả ngày đấy à,\n"
        "{TAG:0e006e0003000000}?{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Có người chăm sóc chu đáo thế bảo sao hoa trên đảo nở đẹp thế.{TAG:0e000a0002000000}\n"
        "Cảm ơn cháu nhiều lắm nhé, {TAG:0e006e0005000000}!",

    # 24: KO_FreeD_RumorP_Action:162
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "162"):
        "{TAG:0e0028002000040000cd0000}Bác nghe bảo hôm qua cháu vác rìu đi đốn gỗ suốt đúng không,\n"
        "{TAG:0e006e0003000000}?{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Chắc cháu đang tích trữ gỗ để đóng đồ đạc hả?{TAG:0e000a0002000000}\n"
        "Làm lụng chăm chỉ thế là tốt, nhưng cẩn thận ong chích đấy,\n"
        "{TAG:0e006e0005000000}!",

    # 25: KO_FreeD_RumorP_Action:163
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "163"):
        "{TAG:0e0028002200040000cd0000}Hôm qua cháu vác xẻng đập đá thu được đống khoáng sản hả,\n"
        "{TAG:0e006e0003000000}?{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Đập đá kiếm quặng sắt với vàng cũng cần kỹ thuật phết đấy.{TAG:0e000a0002000000}\n"
        "Tay nghề cháu khá lắm, {TAG:0e006e0005000000}!",

    # 26: KO_FreeD_RumorP_Action:164
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "164"):
        "{TAG:0e0028002000040000cd0000}Bác nghe nói hôm qua cháu vớt được chai thông điệp dạt vào bờ hả,\n"
        "{TAG:0e006e0003000000}?{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Mở mấy cái chai trôi dạt đó hồi hộp ghê cơ.{TAG:0e000a0002000000}\n"
        "Học được công thức DIY gì hay ho không nhóc, {TAG:0e006e0005000000}?",

    # 27: KO_FreeD_RumorP_Action:165
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "165"):
        "{TAG:0e0028002200040000cd0000}Hôm qua cháu đi nhặt cành cây khô khắp đảo đấy à,\n"
        "{TAG:0e006e0003000000}?{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Nhờ cháu dọn dẹp cành cây rơi mà đảo nhìn sạch sẽ hẳn ra.{TAG:0e000a0002000000}\n"
        "Bác khen ngợi cháu đấy, {TAG:0e006e0005000000}!",

    # 28: KO_FreeD_RumorP_Action:166
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "166"):
        "{TAG:0e0028002000040000cd0000}Hôm qua cháu nhổ sạch cỏ dại mọc quanh đảo hả,\n"
        "{TAG:0e006e0003000000}?{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Nhổ cỏ vừa làm sạch cảnh quan vừa gom bán lấy Bells được nữa chứ.{TAG:0e000a0002000000}\n"
        "Chăm chỉ quá đi mất, {TAG:0e006e0005000000}!",

    # 29: KO_FreeD_RumorP_Action:167
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "167"):
        "{TAG:0e0028002200040000cd0000}Bác thấy hôm qua cháu bắn rơi đống bóng bay chở quà trên trời kìa,\n"
        "{TAG:0e006e0003000000}!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Bắn súng cao su bách phát bách trúng thế là cừ lắm.{TAG:0e000a0002000000}\n"
        "Mở được món quà nào xịn xò không nhóc, {TAG:0e006e0005000000}?",

    # 30: KO_FreeD_RumorP_Action:168
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "168"):
        "{TAG:0e0028002000040000cd0000}Hôm qua cháu đào trúng hố tiền vàng chôn dưới đất đúng không,\n"
        "{TAG:0e006e0003000000}?{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Vận may son sẻ ghê nhỉ!{TAG:0e000a0002000000}\n"
        "Có chôn tiền lại vào cái hố phát sáng đó để trồng cây tiền không đấy,\n"
        "{TAG:0e006e0005000000}?",

    # 31: KO_FreeD_RumorP_Action:169
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "169"):
        "{TAG:0e0028002200040000cd0000}Bác nghe nói hôm qua cháu mua sắm xả láng ở cửa hàng hả,\n"
        "{TAG:0e006e0003000000}?{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Tiêu tiền làm giàu cho hai nhóc Timmy Tommy phết nhỉ.{TAG:0e000a0002000000}\n"
        "Sắm được món đồ ưng ý là vui rồi, {TAG:0e006e0005000000}!",

    # 32: KO_FreeD_RumorP_Action:170
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "170"):
        "{TAG:0e0028002000040000cd0000}Hôm qua cháu bán đống đồ cho hai nhóc gấu trúc kiếm bộn tiền hả,\n"
        "{TAG:0e006e0003000000}?{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Túi tiền căng phồng rủng rỉnh thích ghê cơ.{TAG:0e000a0002000000}\n"
        "Làm ăn phát đạt nhé nhóc, {TAG:0e006e0005000000}!",

    # 33: KO_FreeD_RumorP_Action:171
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "171"):
        "{TAG:0e0028002200040000cd0000}Hôm qua cháu ngồi gửi thư cho các cư dân trên đảo đúng không,\n"
        "{TAG:0e006e0003000000}?{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Thời buổi này mà vẫn chăm viết thư tay là đáng quý lắm đấy.{TAG:0e000a0002000000}\n"
        "Nhận được thư ai nấy đều ấm lòng, {TAG:0e006e0005000000}!",

    # 34: KO_FreeD_RumorP_Action:172
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "172"):
        "{TAG:0e0028002000040000cd0000}Bác thấy hôm qua cháu chụp ảnh khắp nơi trên đảo đấy nhé,\n"
        "{TAG:0e006e0003000000}!{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Lưu lại mấy khoảnh khắc đẹp trên đảo làm kỷ niệm là chuẩn rồi.{TAG:0e000a0002000000}\n"
        "Lúc nào chụp cho bác già này một pô bảnh bao nhé, {TAG:0e006e0005000000}!",

    # 35: KO_FreeD_RumorP_Action:173
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "173"):
        "{TAG:0e0028002200040000cd0000}Bác nghe bảo hôm qua cháu ngắm sao băng rồi chắp tay cầu nguyện hả,\n"
        "{TAG:0e006e0003000000}?{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Bầu trời đêm trên đảo mình ngắm sao băng là số một.{TAG:0e000a0002000000}\n"
        "Sáng nay ra bãi biển nhặt mảnh sao ước nhé nhóc, {TAG:0e006e0005000000}!",

    # 36: KO_FreeD_RumorP_Action:174
    ("translated/TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "174"):
        "{TAG:0e0028002000040000cd0000}Hôm qua cháu chạy lăng xăng nói chuyện với mọi người cả ngày đúng không,\n"
        "{TAG:0e006e0003000000}?{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Cháu thân thiện hòa đồng thế ai cũng quý mến cả.{TAG:0e000a0002000000}\n"
        "Đúng là niềm vui của cả hòn đảo, {TAG:0e006e0005000000}!",

    # 37: KO_React_First_Camp_House:001
    ("translated/TalkNNpc_USen/B3_Ko/React/KO_React_First_Camp_House.msbt.json", "001"):
        "{TAG:0e0028001b00040000cd0000}Ồ, {TAG:0e006e0003000000}!{TAG:0e000a00000002002800} {TAG:0e0028002500040000cd0000}Cuối cùng bác cũng dọn về đây rồi đấy!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Nhờ cháu nhiệt tình rủ rê hồi ở {TAG:0e000000030002000100}khu cắm trại{TAG:0e00000003000200ffff},{TAG:0e000a0002000000}\n"
        "bác mới quyết định chuyển sang hòn đảo tuyệt vời này sống đấy.{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Từ giờ bác cháu mình là hàng xóm của nhau rồi.{TAG:0e000a0002000000}\n"
        "Có gì nhớ giúp đỡ lão già này nhé, {TAG:0e006e0005000000}!",

    # 38: KO_React_Missing7:001_03
    ("translated/TalkNNpc_USen/B3_Ko/React/KO_React_Missing7.msbt.json", "001_03"):
        "{TAG:0e0028002200040000cd0000}{TAG:0e006e0003000000} đấy à! Lâu lắm rồi bác cháu mình\n"
        "mới lại nói chuyện với nhau đấy nhỉ.{TAG:0e000a00000002002800}\n"
        "{TAG:0e0028000b00040000cd0000}Bác cứ lo lão già khó tính này làm cháu sợ chạy mất dép rồi cơ.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Mà thôi, bác biết cháu cũng bận rộn nhiều\n"
        "công việc trên đảo mà, nên cứ lo xong việc đi nhé. Rất vui được gặp lại cháu!",

    # 39: KO_Spot_Camp_Quest:209
    ("translated/TalkNNpc_USen/B3_Ko/Spot/KO_Spot_Camp_Quest.msbt.json", "209"):
        "{TAG:0e0028000b00040000cd0000}Cháu tốt bụng với một lão già khó tính\n"
        "từ đảo khác tới như bác thế này{TAG:0e000a0002000000} làm bác\n"
        "chẳng nỡ rời đi chút nào{TAG:0e000a0001000000}{TAG:0e006e0000000000}\n"
        "{TAG:0e0028003400040000cd0000}Bác làm cháu bất ngờ khi lộ ra mặt giàu tình cảm này\n"
        "của mình hả,{TAG:0e000a0002000000} {TAG:0e006e0005000000}?{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Ý bác muốn nói là,{TAG:0e000a0002000000} bác thật lòng\n"
        "rất thích nơi này đấy!{TAG:0e000a00000002002800} {TAG:0e0028003600040000cd0000}Cứ tự nhiên\n"
        "mời bác quay lại đây chơi bất cứ lúc nào nhé.",

    # 40: KO_Spot_Camp:401_03
    ("translated/TalkNNpc_USen/B3_Ko/Spot/KO_Spot_Camp.msbt.json", "401_03"):
        "{TAG:0e0028000600040000cd0000}Bác vốn chỉ định ghé đây cắm trại thôi, nhưng giờ\n"
        "chuyển về đây sống luôn bác cũng chẳng ngại đâu nhé.{TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000} Buồn cười thật,\n"
        "cuộc sống thỉnh thoảng lại đem đến cho mình những điều bất ngờ thú vị ghê.\n"
        "{TAG:0e0028000600040000cd0000}Nhưng cháu biết gì không? Bác thà có\n"
        "một cuộc đời đầy ắp bất ngờ còn hơn là một cuộc sống tẻ nhạt nhàm chán,\n"
        "{TAG:0e006e0006000000}. Bác nói chuẩn chưa?",

    # 41: KO_Spot_Cafe_Amiibo:003_02
    ("translated/TalkNNpc_USen/B3_Ko/Spot/KO_Spot_Cafe_Amiibo.msbt.json", "003_02"):
        "{TAG:0e0028003900040000cd0000}Hóa ra CHÁU chính là người gọi điện tới\n"
        "vào mọi khung giờ trong ngày đấy à.{TAG:0e000a00000002002800} {TAG:0e0028001200040000cd0000}Thôi thì, gọi đi uống cà phê,{TAG:0e000a0001000000}\n"
        "nên bác già này có thể châm chước bỏ qua được."
}

def main():
    print(f"Validating and applying {len(UPDATES)} Cranky (B3_Ko) remediations...")
    errors = 0
    by_file = {}
    for (rel_path, label), new_dst in UPDATES.items():
        raw_path = rel_path.replace("translated/", "raw/")
        with open(os.path.join(REPO_ROOT, raw_path), "r", encoding="utf-8") as f:
            raw_data = json.load(f)
        raw_src = None
        for e in raw_data.get("entries", []):
            if e["label"] == label:
                raw_src = e.get("src", "")
                break
        try:
            check_tags(raw_src, new_dst)
        except Exception as e:
            print(f"[TAG ERROR] {rel_path}:{label} - {e}")
            errors += 1
        by_file.setdefault(rel_path, {})[label] = new_dst

    if errors > 0:
        print(f"FAILED pre-validation with {errors} errors. Aborting.")
        sys.exit(1)

    print("ALL 42 B3_KO ENTRIES PASSED check_tags 100%!")
    applied = 0
    for rel_path, label_map in by_file.items():
        full_path = os.path.join(REPO_ROOT, rel_path)
        with open(full_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        modified = False
        for e in data.get("entries", []):
            lbl = e["label"]
            if lbl in label_map:
                e["dst"] = label_map[lbl]
                modified = True
                applied += 1
        if modified:
            with open(full_path, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
                f.write("\n")
    print(f"Successfully applied {applied} remediations across {len(by_file)} files.")

if __name__ == "__main__":
    main()
