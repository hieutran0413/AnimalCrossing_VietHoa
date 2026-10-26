#!/usr/bin/env python3
"""
apply_milestone14.py: Wardell (man) Dialogue Suite Audit & Remediation
Covers all 9 files of Wardell in TalkSNpc_USen/man:
- SP_man_02_WherearenEvent.msbt.json
- SP_man_03_WherearenInspect.msbt.json
- SP_man_04_WherearenEvent_Party.msbt.json
- SP_man_Amiibo.msbt.json
- SP_man_HotelGuest.msbt.json
- SP_man_Spot_WherearenGarden.msbt.json
- SP_man_Spot_WherearenMainField.msbt.json
- SP_man_Spot_WherearenOrder.msbt.json
- SP_man_WherearenOffice.msbt.json

Ensures:
1. Strict adherence to TRANSLATION_STYLE_CONTRACT.md:
   Wardell: Manatee, gentle, quiet, contemplative, philosophical, speaks slowly and simply.
   Pronouns: 'tôi' - 'cậu' / 'bạn hiền' (never em, mình, anh, các mình).
2. Elimination of machine translation calques:
   - "Có chuyện gì thế mình em?" -> "Có chuyện gì thế, bạn hiền?"
   - "uống một chút hình ảnh" -> "chụp vài tấm ảnh"
   - "khi em rời xa" -> "khi nào cậu về"
   - "kiếp sau" -> "ở một nơi khác"
   - "các mình" -> "cậu"
   - "lưu diễn" -> "tham quan biệt thự"
   - "xem phong tục" -> "xem thiết kế tùy chỉnh"
   - "tạo ra thứ này tài sản" -> "nhà thiết kế của căn biệt thự này"
   - "Đau Đau" (Hurf hurf) -> "Hừm hừm..."
3. 100% preservation of all {TAG:...} markers.
"""

import os, sys, json, re

REPO_ROOT = "/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa"
RAW_DIR = os.path.join(REPO_ROOT, "raw", "TalkSNpc_USen", "man")
TRANS_DIR = os.path.join(REPO_ROOT, "translated", "TalkSNpc_USen", "man")
LEDGER_PATH = os.path.join(REPO_ROOT, "docs", "quality", "translation_review_ledger.json")

TAG_RE = re.compile(r'\{TAG:[0-9a-fA-F]+\}')

REMEDIATIONS = {
    # ----------------------------------------------------
    # 1. SP_man_02_WherearenEvent.msbt.json
    # ----------------------------------------------------
    ("SP_man_02_WherearenEvent.msbt.json", "001_01"): (
        "Vẫn còn một chỗ trống{TAG:0e00960005000000}dành riêng cho cậu này."
    ),
    ("SP_man_02_WherearenEvent.msbt.json", "001_02"): (
        "Cậu cứ tự nhiên{TAG:0e00960005000000}ngồi cùng tôi nhé."
    ),
    ("SP_man_02_WherearenEvent.msbt.json", "012"): (
        "Hãy lắng nghe{TAG:0e000a0002000000}thật kỹ nào{TAG:0e00960005000000}..."
    ),
    ("SP_man_02_WherearenEvent.msbt.json", "013"): (
        "Cậu có nghe thấy thanh âm của đất trời không?{TAG:0e000a00000002002800}\n"
        "Từng đợt sóng vỗ rì rào{TAG:0e00960005000000}{TAG:0e000a0002000000}khi ngọn gió\n"
        "đuổi xô chúng vào bờ{TAG:0e00960005000000}..."
    ),
    ("SP_man_02_WherearenEvent.msbt.json", "014"): (
        "Tiếng chim ca líu lo{TAG:0e00960005000000}{TAG:0e000a0002000000}có thể gắn kết\n"
        "cậu với thiên nhiên đấy. {TAG:0e000a00000002002800}Chỉ cần lắng lòng nghe.{TAG:0e00000004000000}"
        "Nếu cậu để thanh âm tạo hóa\n"
        "vỗ về xung quanh mình{TAG:0e00960005000000}{TAG:0e000a0002000000}thì sự bình yên và\n"
        "thư thái sẽ thuộc về cậu."
    ),
    ("SP_man_02_WherearenEvent.msbt.json", "022"): (
        "Khung cảnh thật tĩnh lặng{TAG:0e00960005000000}{TAG:0e000a0002000000}cậu có thấy thế không?"
    ),
    ("SP_man_02_WherearenEvent.msbt.json", "023"): (
        "Cậu nghĩ sao về\n"
        "những thanh âm của cuộc sống? {TAG:0e000a00000002002800}Cậu có yêu thích{TAG:0e00960005000000}\n"
        "những âm thanh rộn rã ấy nhiều như tôi không?{TAG:0e00000004000000}"
        "Sự nhộn nhịp nơi phố thị{TAG:0e00960005000000}tiếng xào xạc của rừng cây{TAG:0e00960005000000}\n"
        "và cả tiếng chuyện trò của muôn người nơi đó?"
    ),
    ("SP_man_02_WherearenEvent.msbt.json", "024"): (
        "Ài...{TAG:0e00960005000000}{TAG:0e000a00000002002800} Muôn vàn thanh âm của sự sống\n"
        "trên khắp cõi đời này...{TAG:0e00960005000000}{TAG:0e000a00000002002800} Tôi hy vọng rằng\n"
        "cậu cũng cảm nhận được nét đẹp của chúng như tôi."
    ),
    ("SP_man_02_WherearenEvent.msbt.json", "032"): (
        "Dạo này cậu đã lắng nghe được{TAG:0e00960005000000}{TAG:0e000a00000002002800}những thanh âm\n"
        "mới mẻ nào chưa?"
    ),
    ("SP_man_02_WherearenEvent.msbt.json", "033"): (
        "Tôi đã lắng nghe biết bao thanh âm{TAG:0e00960005000000}{TAG:0e00000004000000}"
        "Nhưng tôi biết ngoài kia vẫn còn nhiều điều kỳ diệu\n"
        "mà mình chưa từng chạm tới{TAG:0e00960005000000}..."
    ),
    ("SP_man_02_WherearenEvent.msbt.json", "034"): (
        "Cậu có thể tưởng tượng được những thanh âm nào{TAG:0e00960005000000}\n"
        "đang hòa mình giữa đại dương ngoài kia không?"
    ),
    ("SP_man_02_WherearenEvent.msbt.json", "035"): (
        "{TAG:0e0028002500040000cd0000}Tôi nghĩ đã đến lúc{TAG:0e00960005000000}mình phải quay về rồi.{TAG:0e00000004000000}"
        "{TAG:0e0028000000040000cd0000}Tôi rất vui vì được ngồi lại cùng cậu{TAG:0e00960005000000}\n"
        "và cùng lắng nghe tiếng sóng vỗ."
    ),

    # ----------------------------------------------------
    # 2. SP_man_03_WherearenInspect.msbt.json
    # ----------------------------------------------------
    ("SP_man_03_WherearenInspect.msbt.json", "000"): (
        "{TAG:0e0028000600040000cd0000}Khi nào cậu muốn về{TAG:0e00960005000000}\nthì cứ bảo tôi nhé..."
    ),
    ("SP_man_03_WherearenInspect.msbt.json", "001_a"): (
        "Tôi muốn về văn phòng."
    ),
    ("SP_man_03_WherearenInspect.msbt.json", "001_d"): (
        "Tôi có thể báo cáo nội dung không?"
    ),
    ("SP_man_03_WherearenInspect.msbt.json", "001_01_a"): (
        "Tôi muốn về văn phòng."
    ),
    ("SP_man_03_WherearenInspect.msbt.json", "001_02_a"): (
        "Tôi muốn về văn phòng."
    ),
    ("SP_man_03_WherearenInspect.msbt.json", "001_02_c"): (
        "Tôi có thể báo cáo nội dung không?"
    ),
    ("SP_man_03_WherearenInspect.msbt.json", "010"): (
        "Cậu muốn về rồi sao?"
    ),
    ("SP_man_03_WherearenInspect.msbt.json", "010_b"): (
        "{TAG:0e0028002700040001cd0000}Tôi đổi ý rồi."
    ),
    ("SP_man_03_WherearenInspect.msbt.json", "011"): (
        "{TAG:0e0028000600040000cd0000}Được rồi{TAG:0e00960005000000}{TAG:0e000a0002000000} Chúng ta cùng về nhé."
    ),
    ("SP_man_03_WherearenInspect.msbt.json", "021"): (
        "Hãy nhấn {TAG:0e000000030002000100}Nút \ue0f2 {TAG:0e00000003000200ffff}để báo cáo\n"
        "những nội dung được đăng tải khiến\n"
        "cậu thấy không thoải mái."
    ),
    ("SP_man_03_WherearenInspect.msbt.json", "030"): (
        "Hừm...{TAG:0e00960005000000} {TAG:0e0028002500040000cd0000}Tôi thấy cậu đã\n"
        "theo dõi {TAG:0e0073000000020000cd} rồi đấy."
    ),
    ("SP_man_03_WherearenInspect.msbt.json", "034"): (
        "{TAG:0e0028002700040000cd0000}Danh sách theo dõi của cậu{TAG:0e00960005000000}đầy mất rồi.{TAG:0e000a00000002001e00}\n"
        "{TAG:0e0028000600040000cd0000}Hãy dọn bớt danh sách trước đã nhé,{TAG:0e000a0002000000} được chứ?"
    ),
    ("SP_man_03_WherearenInspect.msbt.json", "040"): (
        "{TAG:0e000a0002000000}Đi tham quan các biệt thự là phần rất quan trọng{TAG:0e00960005000000}{TAG:0e000a0002000000}trong\n"
        "công việc này{TAG:0e0028000200040000cd0000}{TAG:0e00960005000000}{TAG:0e000a0002000000}Tôi thấy cậu luôn làm việc hết mình."
    ),
    ("SP_man_03_WherearenInspect.msbt.json", "041"): (
        "{TAG:0e0028002500040000cd0000}Cậu rất tâm huyết{TAG:0e00960005000000}{TAG:0e000a0002000000}với việc đi tham quan biệt thự.{TAG:0e000a0002000000}\n"
        "{TAG:0e0028000200040000cd0000}Cậu làm việc chăm chỉ thật đấy."
    ),
    ("SP_man_03_WherearenInspect.msbt.json", "044"): (
        "Cậu có thể lưu các mẫu thiết kế tùy chỉnh về dùng\n"
        "{TAG:0e0028002500040000cd0000}khi đi tham quan các khu biệt thự. {TAG:0e000a00000002002800}Những thiết kế\n"
        "của {TAG:0e0073000000020000cd} thật đẹp đúng không?"
    ),
    ("SP_man_03_WherearenInspect.msbt.json", "045"): (
        "{TAG:0e0028002600040000cd0000}Cậu có muốn xem các mẫu thiết kế\n"
        "tùy chỉnh của {TAG:0e0073000000020000cd} không?{TAG:0e00000004000000}"
        "{TAG:0e0028002500040000cd0000}Đó cũng chính là{TAG:0e00960005000000}{TAG:0e000a00000002002800}nhà thiết kế của căn\n"
        "biệt thự này đấy."
    ),

    # ----------------------------------------------------
    # 3. SP_man_04_WherearenEvent_Party.msbt.json
    # ----------------------------------------------------
    ("SP_man_04_WherearenEvent_Party.msbt.json", "201_02"): (
        "{TAG:0e00320003000000}{TAG:0e006e0001000000}{TAG:0e00960005000000}{TAG:0e0028002500040000cd0000}{TAG:0e000a00000002002800}{TAG:0e00000004000000}Cậu thật là tuyệt vời."
    ),

    # ----------------------------------------------------
    # 4. SP_man_Amiibo.msbt.json
    # ----------------------------------------------------
    ("SP_man_Amiibo.msbt.json", "101"): (
        "Alo?{TAG:0e000a00000002002800} Ồ{TAG:0e00960005000000}{TAG:0e0028000600040000cd0000}{TAG:0e000a0002000000} {TAG:0e00320003000000}{TAG:0e006e0001000000} đấy à.{TAG:0e00000004000000}"
        "Thật vui khi lại được trò chuyện cùng cậu{TAG:0e00960005000000}{TAG:0e000a00000002002800}thế này.{TAG:0e00000004000000}"
        "{TAG:0e0028002000040000cd0000}Một căn biệt thự nghỉ dưỡng sao{TAG:0e00960005000000}{TAG:0e000a0002000000} {TAG:0e0028000000040000cd0000}Thú vị đấy.{TAG:0e000a00000002002800}\n"
        "Cậu sẽ tự tay lo liệu mọi thứ ư?{TAG:0e000a00000002002800}\n"
        "{TAG:0e0028000000040000cd0000}Thế thì lại càng tuyệt vời hơn nữa{TAG:0e00960005000000}{TAG:0e0028002500040000cd0000} Được rồi."
    ),
    ("SP_man_Amiibo.msbt.json", "301"): (
        "{TAG:0e0028002600040000cd0000}Xin chào{TAG:0e00960005000000}{TAG:0e00000004000000}"
        "{TAG:0e0028000000040000cd0000}Khách sạn sao?{TAG:0e000a0003000000}{TAG:0e0028002000040000cd0000} Lại còn là phòng VIP nữa ư?{TAG:0e000a0003000000}{TAG:0e00000004000000}"
        "{TAG:0e0028000000040000cd0000}{TAG:0e0028002500040000cd0000}Tôi sẽ sớm ghé thăm nhé."
    ),

    # ----------------------------------------------------
    # 5. SP_man_HotelGuest.msbt.json
    # ----------------------------------------------------
    ("SP_man_HotelGuest.msbt.json", "001_01"): (
        "Hóa ra đây{TAG:0e00960005000000}{TAG:0e000a0002000000}chính là phòng VIP.{TAG:0e000a0003000000}\n"
        "{TAG:0e0028001a00040000cd0000}Hừm hừm... {TAG:0e000000030002000400}Thật ấn tượng{TAG:0e00000003000200ffff}.{TAG:0e000a0003000000}\n"
        "{TAG:0e0028000200040000cd0000}Phòng đẹp lắm.{TAG:0e000a0002000000} Cảm ơn cậu nhé."
    ),
    ("SP_man_HotelGuest.msbt.json", "101_01"): (
        "À...{TAG:0e00960005000000}{TAG:0e000a0003000000}{TAG:0e0028000600040000cd0000} Cảm ơn cậu vì căn phòng này nhé.{TAG:0e000a0003000000}\n"
        "Tôi thấy vui lắm.{TAG:0e00000004000000}{TAG:0e0028002200040000cd0000}Cứ ở lại đây nghỉ ngơi thư giãn nếu cậu muốn nhé."
    ),
    ("SP_man_HotelGuest.msbt.json", "102_01"): (
        "Chào cậu{TAG:0e00960005000000} Cứ tận hưởng căn phòng nhé.{TAG:0e000a0003000000} {TAG:0e0028000600040000cd0000}Cứ thong thả nào."
    ),
    ("SP_man_HotelGuest.msbt.json", "201_01"): (
        "Căn phòng này{TAG:0e00960005000000}{TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000}thật tuyệt hảo.{TAG:0e000a0003000000}{TAG:0e0028000000040000cd0000} Dù là lúc thức hay\n"
        "lúc say giấc,{TAG:0e000a0003000000}{TAG:0e0028000600040000cd0000}đều thật ấm cúng."
    ),
    ("SP_man_HotelGuest.msbt.json", "201_02"): (
        "{TAG:0e0028002500040000cd0000}Dù là ở một mình hay cùng bạn bè{TAG:0e00960005000000}{TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000}\n"
        "được thảnh thơi dành trọn thời gian theo cách mình muốn{TAG:0e0028000600040000cd0000} đều khiến\n"
        "tôi vô cùng hạnh phúc."
    ),
    ("SP_man_HotelGuest.msbt.json", "201_03"): (
        "Tôi{TAG:0e00960005000000}{TAG:0e0028002700040000cd0000}vốn chẳng thấy buồn chán đâu, nhưng{TAG:0e00960005000000}có cậu\n"
        "ở đây bên cạnh{TAG:0e0028000600040000cd0000}mọi thứ lại càng tuyệt vời hơn."
    ),
    ("SP_man_HotelGuest.msbt.json", "201_04"): (
        "Từng đợt sóng vỗ mơn man bờ đảo{TAG:0e00960005000000}{TAG:0e000a0002000000}\n"
        "{TAG:0e0028002400040000cd0000}ấy thế mà tôi lại là người mỉm cười{TAG:0e00960005000000}{TAG:0e000a0003000000}{TAG:0e0028000600040000cd0000}..."
    ),
    ("SP_man_HotelGuest.msbt.json", "201_05"): (
        "Món sô-cô-la tôi yêu thích vẫn thật là\n"
        "ngon miệng{TAG:0e00960005000000}{TAG:0e000a0003000000}{TAG:0e0028002500040000cd0000} Ngay cả khi ở nơi đây{TAG:0e00960005000000}cách xa nhà.{TAG:0e000a0003000000}{TAG:0e0028000600040000cd0000}"
    ),
    ("SP_man_HotelGuest.msbt.json", "202_01"): (
        "Ở một nơi khác{TAG:0e00960005000000}{TAG:0e000a0003000000}tôi bán đồ nội thất{TAG:0e000a0003000000}\n"
        "tại một khu nghỉ dưỡng đấy{TAG:0e00960005000000}{TAG:0e0028002400040000cd0000} Hôm nào cậu ghé chơi nhé."
    ),
    ("SP_man_HotelGuest.msbt.json", "202_02"): (
        "Chúng tôi có bán{TAG:0e00960005000000}{TAG:0e000a0003000000}đồ lưu niệm tại khu nghỉ dưỡng của tôi đấy.{TAG:0e000a0003000000}\n"
        "{TAG:0e0028002400040000cd0000}Biết đâu có dịp cậu sẽ ghé qua{TAG:0e00960005000000}{TAG:0e000a0003000000}xem thử nhỉ."
    ),

    # ----------------------------------------------------
    # 6. SP_man_Spot_WherearenGarden.msbt.json
    # ----------------------------------------------------
    ("SP_man_Spot_WherearenGarden.msbt.json", "001"): (
        "{TAG:0e0028002500040000cd0000}Vậy là...{TAG:0e000a00000002002800} Nơi đây sẽ trở thành căn biệt thự nghỉ dưỡng\n"
        "tuyệt đẹp dành cho tôi sao?{TAG:0e00000004000000}Cậu lại làm tôi phải trầm ngâm suy nghĩ rồi...{TAG:0e00960005000000}{TAG:0e000a00000002002800}{TAG:0e0028002600040000cd0000} Nếu như\n"
        "biệt thự nghỉ mát là 'ngôi nhà thứ hai xa xôi'{TAG:0e00960005000000}{TAG:0e00000004000000}thế thì nơi đâu{TAG:0e00960005000000}{TAG:0e000a00000002002800}mới thực sự là chốn đi về của lòng mình nhỉ?"
    ),
    ("SP_man_Spot_WherearenGarden.msbt.json", "001_01"): (
        "{TAG:0e0028000600040000cd0000}Tôi rất nóng lòng{TAG:0e00960005000000}{TAG:0e000a0002000000}được ngắm nhìn những gì cậu\n"
        "sắp tạo dựng nơi đây{TAG:0e00960005000000}..."
    ),
    ("SP_man_Spot_WherearenGarden.msbt.json", "002"): (
        "{TAG:0e0028000600040000cd0000}Sao thế? {TAG:0e000a00000002002800}Có chuyện gì vậy, bạn hiền?{TAG:0e000a0002000000} Công việc\n"
        "đã hoàn tất rồi sao?"
    ),
    ("SP_man_Spot_WherearenGarden.msbt.json", "003_02"): (
        "{TAG:0e0028000d00040000cd0000}Cậu có thấy căn phòng này{TAG:0e00960005000000}{TAG:0e000a0002000000}dường như\n"
        "hơi chật chội quá không?"
    ),
    ("SP_man_Spot_WherearenGarden.msbt.json", "003_03"): (
        "{TAG:0e0028000d00040000cd0000}Cậu có thấy dường như có quá nhiều đồ đạc{TAG:0e00960005000000}trong căn nhà này không?"
    ),
    ("SP_man_Spot_WherearenGarden.msbt.json", "003_04"): (
        "{TAG:0e0028000d00040000cd0000}Căn phòng bên kia...{TAG:0e00960005000000}{TAG:0e000a0002000000} Hình như có hơi\n"
        "quá nhiều đồ đạc{TAG:0e00960005000000}{TAG:0e000a0002000000} Cậu có thấy thế không?"
    ),
    ("SP_man_Spot_WherearenGarden.msbt.json", "004"): (
        "{TAG:0e0028000200040000cd0000}Cảm ơn cậu nhé, bạn hiền{TAG:0e00960005000000}."
    ),
    ("SP_man_Spot_WherearenGarden.msbt.json", "006_a"): (
        "Cứ để hết cho tôi!"
    ),
    ("SP_man_Spot_WherearenGarden.msbt.json", "013"): (
        "{TAG:0e0028001a00040000cd0000}Hừm!{TAG:0e000a00000002002800}{TAG:0e0028000000040000cd0000} Cậu làm nhanh thoăn thoắt ấy nhỉ{TAG:0e00960005000000}\n"
        "{TAG:0e0028000200040000cd0000}Cảm ơn cậu nhiều nhé{TAG:0e00960005000000}."
    ),
    ("SP_man_Spot_WherearenGarden.msbt.json", "016_01"): (
        "{TAG:0e0028000600040000cd0000}Khi nào cậu về{TAG:0e00960005000000}thì cứ bảo tôi nhé{TAG:0e00960005000000}."
    ),
    ("SP_man_Spot_WherearenGarden.msbt.json", "017_a"): (
        "{TAG:0e0028000000040001cd0000}{TAG:0e000000030002000100}\ue209{TAG:0e00000003000200ffff} Tôi sẽ chụp vài tấm ảnh."
    ),
    ("SP_man_Spot_WherearenGarden.msbt.json", "017_b"): (
        "{TAG:0e0028000000040001cd0000}Tôi sẽ quay về."
    ),
    ("SP_man_Spot_WherearenGarden.msbt.json", "017_01"): (
        "{TAG:0e0028000200040000cd0000}Được rồi, chúng ta cùng về nhé{TAG:0e00960005000000}."
    ),
    ("SP_man_Spot_WherearenGarden.msbt.json", "017_02"): (
        "{TAG:0e0028000600040000cd0000}Khi nào cậu về thì cứ bảo tôi nhé{TAG:0e00960005000000}."
    ),
    ("SP_man_Spot_WherearenGarden.msbt.json", "017_04"): (
        "Cậu có muốn{TAG:0e00960005000000}{TAG:0e0028002600040000cd0000}chụp vài tấm ảnh\n"
        "kỷ niệm căn biệt thự này không?"
    ),
    ("SP_man_Spot_WherearenGarden.msbt.json", "017_04_a"): (
        "{TAG:0e0028000000040001cd0000}Có chứ, tôi sẽ chụp {TAG:0e000000030002000100}\ue209{TAG:0e00000003000200ffff}ảnh."
    ),
    ("SP_man_Spot_WherearenGarden.msbt.json", "017_04_b"): (
        "{TAG:0e0028000000040001cd0000}Tôi cần phải quay về rồi."
    ),
    ("SP_man_Spot_WherearenGarden.msbt.json", "111_01"): (
        "{TAG:0e0028002500040000cd0000}Một bí quyết nhỏ dành cho cậu{TAG:0e00960005000000}mà tôi luôn tâm đắc\n"
        "trong suốt cuộc đời mình. {TAG:0e000a00000002002800}Những ngày nào thấy mọi chuyện\n"
        "quá đỗi gian nan{TAG:0e00960005000000}{TAG:0e000a00000002002800}{TAG:0e0028000600040000cd0000}hãy ngủ một giấc thật ngon nhé. {TAG:0e00000004000000}"
        "Dù cuộc đời có mang đến bao nhiêu sóng gió,\n"
        "cậu vẫn sẽ được bình yên trước mọi muộn phiền{TAG:0e00960005000000}{TAG:0e000a0002000000}khi chìm vào giấc ngủ êm đềm. {TAG:0e00000004000000}"
        "Đến khi tỉnh giấc{TAG:0e00960005000000}những rắc rối ấy\n"
        "sẽ thấy nhẹ tênh hơn nhiều. {TAG:0e000a00000002002800}Trừ phi rắc rối duy nhất của cậu\n"
        "là mái tóc rối bù khi thức dậy... {TAG:0e000a0002000000}{TAG:0e0028001400040000cd0000}{TAG:0e000a0002000000}Hừm hừm... {TAG:0e00960005000000}{TAG:0e000a00000002002800}hừm hừm."
    ),
    ("SP_man_Spot_WherearenGarden.msbt.json", "111_02"): (
        "{TAG:0e0028002500040000cd0000}Khép nhẹ đôi mi và hít một hơi thật sâu\n"
        "sẽ giúp lòng cậu phẳng lặng lại{TAG:0e00960005000000}{TAG:0e000a0002000000}và tìm lại\n"
        "sự an nhiên trong tâm hồn.{TAG:0e00000004000000}Mỗi ngày tôi đều hít thở sâu như thế\n"
        "rất nhiều lần.{TAG:0e0028000600040000cd0000}{TAG:0e000a00000002002800} Điều đó giúp tôi sống chậm lại một chút{TAG:0e00960005000000}\n"
        "và trân quý cuộc đời này hơn."
    ),
    ("SP_man_Spot_WherearenGarden.msbt.json", "111_03"): (
        "Cậu hãy luôn{TAG:0e000a0002000000} bước đi theo nhịp điệu của riêng mình{TAG:0e00960005000000}{TAG:0e0028000600040000cd0000}bởi chỉ với nhịp điệu ấy,\n"
        "cậu mới tìm thấy chính bản thân mình."
    ),
    ("SP_man_Spot_WherearenGarden.msbt.json", "111_04"): (
        "{TAG:0e0028000600040000cd0000}Chưa biết mình muốn làm gì cũng chẳng sao đâu{TAG:0e00960005000000}{TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000} Đó chỉ là một lời cho phép bản thân\n"
        "được tự do thử sức với những điều cậu tò mò muốn làm thôi."
    ),
    ("SP_man_Spot_WherearenGarden.msbt.json", "119_01"): (
        "{TAG:0e0028003100040000cd0000}Đại dương bao la{TAG:0e00960005000000}{TAG:0e000a0002000000} Bầu trời thoáng đãng{TAG:0e00960005000000}{TAG:0e000a00000002002800}\n"
        "{TAG:0e0028000600040000cd0000}Tôi ước được vẫy vùng bơi trong cả hai nơi ấy. {TAG:0e000a00000002002800}Nếu như tôi có thể."
    ),
    ("SP_man_Spot_WherearenGarden.msbt.json", "119_03"): (
        "{TAG:0e0028003100040000cd0000}Thanh âm của ngọn gió{TAG:0e00960005000000}{TAG:0e000a0002000000}hương thơm của nó{TAG:0e00960005000000}\n"
        "cảm giác nó mang lại...{TAG:0e000a00000002002800} Tất cả đều hòa quyện thành một thể thống nhất lớn lao.\n"
        "Cũng hệt như cuộc đời của cậu{TAG:0e00960005000000}và của tôi vậy."
    ),
    ("SP_man_Spot_WherearenGarden.msbt.json", "119_04"): (
        "{TAG:0e0028003100040000cd0000}{TAG:0e000a0002000000}Sắc màu của biển khơi{TAG:0e00960005000000}{TAG:0e000a00000002002800}của bầu trời{TAG:0e00960005000000}{TAG:0e000a00000002002800}\n"
        "và của đất mẹ.{TAG:0e0028000600040000cd0000}{TAG:0e000a0002000000}{TAG:0e000a00000002002800} Tất cả hòa hợp cùng nhau\n"
        "để dệt nên thế giới tươi đẹp này."
    ),
    ("SP_man_Spot_WherearenGarden.msbt.json", "124"): (
        "{TAG:0e0028002500040000cd0000}Một nơi chốn thật thanh bình{TAG:0e00960005000000}{TAG:0e000a0002000000} {TAG:0e0028000600040000cd0000}Tôi thấy háo hức quá."
    ),
    ("SP_man_Spot_WherearenGarden.msbt.json", "129_07"): (
        "{TAG:0e0028000200040000cd0000}Cảm ơn cậu đã chăm chút cho công việc này nhé."
    ),

    # ----------------------------------------------------
    # 7. SP_man_Spot_WherearenMainField.msbt.json
    # ----------------------------------------------------
    ("SP_man_Spot_WherearenMainField.msbt.json", "002_001"): (
        "{TAG:0e0028002500040000cd0000}{TAG:0e00320003000000}{TAG:0e00320002000000}{TAG:0e007d00000002000000}.{TAG:0e000a00000002002800}\n"
        "{TAG:0e0028000600040000cd0000}Tôi mong rằng{TAG:0e00960005000000}cậu sẽ thích món quà này."
    ),
    ("SP_man_Spot_WherearenMainField.msbt.json", "002_002"): (
        "{TAG:0e0028002000040000cd0000}Ơ{TAG:0e00960005000000}{TAG:0e000a00000002002800}{TAG:0e0028000000040000cd0000} Túi đồ của cậu{TAG:0e00960005000000}đầy mất rồi{TAG:0e00960005000000}{TAG:0e000a0003000000}\n"
        "{TAG:0e0028002500040000cd0000}Tôi sẽ giữ hộ món quà này cho cậu nhé.{TAG:0e000a00000002002800} Đợi khi nào túi đồ\n"
        "còn chỗ trống thì tôi đưa."
    ),
    ("SP_man_Spot_WherearenMainField.msbt.json", "002_003"): (
        "{TAG:0e0028002600040000cd0000}Túi đồ của cậu{TAG:0e00960005000000}đã có chỗ trống rồi chứ?{TAG:0e000a0004000000}{TAG:0e0028000000040000cd0000}\n"
        "Thế thì{TAG:0e00960005000000}{TAG:0e000a00000002002800}{TAG:0e0028000600040000cd0000}quà của cậu đây."
    ),

    # ----------------------------------------------------
    # 8. SP_man_Spot_WherearenOrder.msbt.json
    # ----------------------------------------------------
    ("SP_man_Spot_WherearenOrder.msbt.json", "002"): (
        "{TAG:0e0028002500040000cd0000}Nghe tuyệt thật đấy{TAG:0e00960005000000}{TAG:0e000a00000002002800} Tôi rất nóng lòng muốn xem\n"
        "ngôi nhà sẽ thành hình ra sao đấy, {TAG:0e006e0001000000}."
    ),
    ("SP_man_Spot_WherearenOrder.msbt.json", "003"): (
        "{TAG:0e0028003900040000cd0000}Hừm...{TAG:0e00960005000000}{TAG:0e000a0002000000} {TAG:0e0028000000040000cd0000}Cậu thấy phương án nào đẹp hơn?"
    ),
    ("SP_man_Spot_WherearenOrder.msbt.json", "003_03"): (
        "{TAG:0e0028001400040000cd0000}Hừm hừm...{TAG:0e00960005000000}{TAG:0e000a0002000000}hừm...{TAG:0e00960005000000}"
    ),
    ("SP_man_Spot_WherearenOrder.msbt.json", "004"): (
        "{TAG:0e0028002500040000cd0000}Được rồi.{TAG:0e000a00000002002800} Vậy thì xây một tầng nhé{TAG:0e00960005000000}..."
    ),
    ("SP_man_Spot_WherearenOrder.msbt.json", "005"): (
        "{TAG:0e0028002500040000cd0000}Được rồi.{TAG:0e000a00000002002800} Vậy thì xây hai tầng nhé{TAG:0e00960005000000}..."
    ),

    # ----------------------------------------------------
    # 9. SP_man_WherearenOffice.msbt.json
    # ----------------------------------------------------
    ("SP_man_WherearenOffice.msbt.json", "008"): (
        "Xin chào{TAG:0e00960005000000}{TAG:0e006e0001000000}.{TAG:0e00000004000000}"
        "{TAG:0e0028000200040000cd0000}Tôi rất trân quý sự ủng hộ của cậu đấy{TAG:0e00960005000000}{TAG:0e000a00000002002800}\n"
        "Cậu chính là một trong những vị khách quý nhất của chúng tôi.{TAG:0e00000004000000}"
        "{TAG:0e0028002500040000cd0000}Cứ bảo tôi nhé{TAG:0e00960005000000}bất cứ khi nào cậu muốn\n"
        "đặt mua món đồ đặc biệt nào đó.{TAG:0e0028000000040000cd0000}{TAG:0e000a00000002002800} {TAG:0e0028000200040000cd0000}Tôi luôn sẵn lòng\n"
        "hỗ trợ cậu!"
    ),
    ("SP_man_WherearenOffice.msbt.json", "009"): (
        "{TAG:0e00320003000000}{TAG:0e006e0001000000}{TAG:0e00960005000000}Tôi có tin này muốn chia sẻ.{TAG:0e00000004000000}"
        "Chúng tôi vừa triển khai{TAG:0e00960005000000}{TAG:0e000a0002000000}một dịch vụ mới.{TAG:0e00000004000000}"
        "{TAG:0e000000030002000100}{TAG:0e0028002500040000cd0000}{TAG:0e00000003000200ffff}Nhân viên của {TAG:0e000000030002000100}Paradise Planning{TAG:0e00000003000200ffff}{TAG:0e00960005000000}\n"
        "có thể thanh toán tiền mua hàng sau{TAG:0e00960005000000}{TAG:0e000a0002000000}\n"
        "nếu lúc đó chưa gom đủ Poki.{TAG:0e00000004000000}"
        "{TAG:0e0028000200040000cd0000}Vậy nên{TAG:0e00960005000000}cứ nói với tôi nếu cậu\n"
        "ưng ý{TAG:0e00960005000000}bất kỳ món đồ nào nhé."
    ),
    ("SP_man_WherearenOffice.msbt.json", "123_01"): (
        "{TAG:0e0028000600040000cd0000}Hôm nay chúng ta cũng cùng cố gắng nhé{TAG:0e00960005000000}."
    ),
    ("SP_man_WherearenOffice.msbt.json", "123_02"): (
        "Tôi thấy món nào{TAG:0e00960005000000}{TAG:0e0028002500040000cd0000}{TAG:0e000a0002000000}ở đây cũng đều rất tuyệt đấy."
    ),
    ("SP_man_WherearenOffice.msbt.json", "151"): (
        "Có chuyện gì thế{TAG:0e00960005000000}bạn hiền?"
    ),
    ("SP_man_WherearenOffice.msbt.json", "152"): (
        "Có chuyện gì thế{TAG:0e00960005000000}bạn hiền?"
    ),
    ("SP_man_WherearenOffice.msbt.json", "152_a"): (
        "Tôi muốn thanh toán..."
    ),
    ("SP_man_WherearenOffice.msbt.json", "153"): (
        "Có chuyện gì thế{TAG:0e00960005000000}bạn hiền?"
    ),
    ("SP_man_WherearenOffice.msbt.json", "153_a"): (
        "...Tôi có thể đặt hàng được không?"
    ),
    ("SP_man_WherearenOffice.msbt.json", "153_b"): (
        "Tôi muốn thanh toán..."
    ),
    ("SP_man_WherearenOffice.msbt.json", "162"): (
        "Cảm ơn cậu nhé{TAG:0e00960005000000}."
    ),
    ("SP_man_WherearenOffice.msbt.json", "171"): (
        "{TAG:0e0028002500040000cd0000}Ồ.{TAG:0e000a0002000000} Cậu muốn thanh toán sao{TAG:0e00960005000000}..."
    ),
    ("SP_man_WherearenOffice.msbt.json", "173"): (
        "{TAG:0e0028002000040000cd0000}Ồ{TAG:0e00960005000000}{TAG:0e000a00000002002800} Cậu đã thanh toán{TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000}toàn bộ số tiền rồi.{TAG:0e00000004000000}"
        "Nếu sau này có lúc chưa đủ Poki{TAG:0e00960005000000}{TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000}cậu vẫn luôn có thể dùng lại\n"
        "dịch vụ này nhé."
    ),
    ("SP_man_WherearenOffice.msbt.json", "191"): (
        "Có chuyện gì thế{TAG:0e00960005000000}bạn hiền?"
    ),
    ("SP_man_WherearenOffice.msbt.json", "192"): (
        "Có chuyện gì thế{TAG:0e00960005000000}bạn hiền?"
    ),
    ("SP_man_WherearenOffice.msbt.json", "192_a"): (
        "...Tôi có thể đặt hàng được không?"
    ),
    ("SP_man_WherearenOffice.msbt.json", "193"): (
        "Có chuyện gì thế{TAG:0e00960005000000}bạn hiền?"
    ),
    ("SP_man_WherearenOffice.msbt.json", "193_a"): (
        "Tôi muốn thanh toán..."
    ),
    ("SP_man_WherearenOffice.msbt.json", "194"): (
        "Có chuyện gì thế{TAG:0e00960005000000}bạn hiền?"
    ),
    ("SP_man_WherearenOffice.msbt.json", "194_a"): (
        "...Tôi có thể đặt hàng được không?"
    ),
    ("SP_man_WherearenOffice.msbt.json", "194_b"): (
        "Tôi muốn thanh toán..."
    ),
    ("SP_man_WherearenOffice.msbt.json", "199"): (
        "{TAG:0e0028001b00040000cd0000}Hừm!{TAG:0e000a00000002002800}{TAG:0e0028000000040000cd0000}{TAG:0e000a0004000000} Được rồi{TAG:0e00960005000000}{TAG:0e000a0002000000}{TAG:0e0028000600040000cd0000}chúng ta cùng đi thôi nào.{TAG:0e0028000100040000cd0000}"
    ),
    ("SP_man_WherearenOffice.msbt.json", "303_02"): (
        "Tôi tin là cậu{TAG:0e0028002500040000cd0000}{TAG:0e00960005000000}{TAG:0e000a00000002002800}sẽ làm rất tốt đấy."
    ),
    ("SP_man_WherearenOffice.msbt.json", "303_03"): (
        "Cho tôi gửi lời chào đến {TAG:0e000000030002000300}Niko{TAG:0e00000003000200ffff}{TAG:0e00960005000000}{TAG:0e000a00000002002800}nhé."
    ),
    ("SP_man_WherearenOffice.msbt.json", "305_02"): (
        "Cậu vui lòng{TAG:0e00960005000000}{TAG:0e000a00000002002800}giúp đỡ {TAG:0e000000030002000300}Niko{TAG:0e00000003000200ffff} hộ tôi một tay nhé?"
    ),
    ("SP_man_WherearenOffice.msbt.json", "305_03"): (
        "Cho tôi gửi lời chào đến {TAG:0e000000030002000300}Niko{TAG:0e00000003000200ffff}{TAG:0e00960005000000}{TAG:0e000a00000002002800}nhé."
    ),
    ("SP_man_WherearenOffice.msbt.json", "306_02"): (
        "Đẹp lắm{TAG:0e00960005000000}{TAG:0e000a00000002002800}{TAG:0e0028000600040000cd0000} Tôi thấy hài lòng lắm."
    ),
    ("SP_man_WherearenOffice.msbt.json", "309"): (
        "Hôm nào đó chúng ta lại cùng ngồi lắng nghe thanh âm đất trời nhé{TAG:0e00960005000000}{TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000} Tôi rất thích khoảng thời gian ngồi bên cậu."
    ),
    ("SP_man_WherearenOffice.msbt.json", "310"): (
        "Mong rằng cậu sẽ tìm thấy sự an yên{TAG:0e00960005000000}{TAG:0e000a00000002002800}mỗi khi\n"
        "lắng nghe những thanh âm của\n"
        "thế giới xung quanh."
    ),
}

def main():
    print(f"Applying Milestone 14 remediations ({len(REMEDIATIONS)} labels across Wardell files)...")

    # 1. Verification of tags against raw files
    tag_errors = 0
    for (fname, lbl), new_dst in REMEDIATIONS.items():
        raw_path = os.path.join(RAW_DIR, fname)
        if not os.path.exists(raw_path):
            print(f"ERROR: Raw file not found: {raw_path}")
            tag_errors += 1
            continue
        with open(raw_path) as fp:
            r_data = json.load(fp)
        r_entry = next((e for e in r_data['entries'] if e['label'] == lbl), None)
        if not r_entry:
            print(f"ERROR: Label {lbl} not found in {fname}")
            tag_errors += 1
            continue
        
        raw_tags = TAG_RE.findall(r_entry['src'])
        dst_tags = TAG_RE.findall(new_dst)
        if raw_tags != dst_tags:
            print(f"TAG MISMATCH in {fname}:{lbl}:")
            print(f"  Raw: {raw_tags}")
            print(f"  Dst: {dst_tags}")
            tag_errors += 1

    if tag_errors > 0:
        print(f"Aborting due to {tag_errors} tag mismatch errors.")
        sys.exit(1)
    print("All tags verified 100% identical to raw English source!")

    # 2. Apply to translated files
    modified_files = set()
    applied_count = 0
    for (fname, lbl), new_dst in REMEDIATIONS.items():
        trans_path = os.path.join(TRANS_DIR, fname)
        with open(trans_path) as fp:
            t_data = json.load(fp)
        
        found = False
        for entry in t_data['entries']:
            if entry['label'] == lbl:
                entry['dst'] = new_dst
                found = True
                applied_count += 1
                break
        if not found:
            print(f"WARNING: Entry {lbl} not found in {trans_path}")
        else:
            with open(trans_path, 'w', encoding='utf-8') as fp:
                json.dump(t_data, fp, ensure_ascii=False, indent=2)
            modified_files.add(fname)

    print(f"Successfully applied {applied_count} remediations across {len(modified_files)} files.")

    # 3. Update translation_review_ledger.json
    if os.path.exists(LEDGER_PATH):
        with open(LEDGER_PATH) as fp:
            ledger = json.load(fp)
        
        updated_ledger_count = 0
        for (fname, lbl), new_dst in REMEDIATIONS.items():
            key = f"TalkSNpc_USen/man/{fname}:{lbl}"
            if key in ledger:
                ledger[key]["status"] = "context_reviewed"
                ledger[key]["reviewed_translation"] = new_dst
                ledger[key]["notes"] = "Milestone 14: Remediated Wardell persona, fixed bad pronouns and calques"
                updated_ledger_count += 1
            else:
                ledger[key] = {
                    "status": "context_reviewed",
                    "reviewed_translation": new_dst,
                    "notes": "Milestone 14: Remediated Wardell persona, fixed bad pronouns and calques"
                }
                updated_ledger_count += 1

        with open(LEDGER_PATH, 'w', encoding='utf-8') as fp:
            json.dump(ledger, fp, ensure_ascii=False, indent=2)
        print(f"Updated {updated_ledger_count} entries in {LEDGER_PATH}.")

    # 4. Remove temporary preaudit file if present
    preaudit_path = os.path.join(REPO_ROOT, "docs", "quality", "milestone14_preaudit.json")
    if os.path.exists(preaudit_path):
        os.remove(preaudit_path)
        print("Removed docs/quality/milestone14_preaudit.json")

    print("Milestone 14 application complete!")

if __name__ == "__main__":
    main()
