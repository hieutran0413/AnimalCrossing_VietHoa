#!/usr/bin/env python3
"""
tools/apply_audit_remediation.py
Áp dụng sửa đổi 16 nhãn thuộc 11 nhóm lỗi từ báo cáo audit 2026-10-26:
- Có kiểm tra expected_old_dst (chống stale overwrite).
- Đối chiếu raw/ để đảm bảo 100% khớp thẻ tag và nội dung src.
- Đảm bảo ngữ nghĩa, văn phong tự nhiên, đúng hợp đồng đại từ.
"""

import json
import re
import os
import sys

BASE_DIR = "/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa"
RAW_DIR = os.path.join(BASE_DIR, "raw")
TRANS_DIR = os.path.join(BASE_DIR, "translated")

REMEDIATION_ITEMS = [
    # 1. [P1] Label: SP_hgc.msbt.json:010
    {
        "file": "TalkSNpc_USen/hgc/SP_hgc.msbt.json",
        "label": "010",
        "desc": "Label: sửa hướng dẫn phối đồ theo chủ đề, bỏ ton-sur-ton",
        "expected_old_dst": "{TAG:0e0028000200040000cd0000}Của bạn đây. Món này là {TAG:0e00320002000000}\n{TAG:0e000000030002000100}{TAG:0e007d00000002000000}{TAG:0e00000003000200ffff}.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Bạn chỉ cần lấy món đồ này làm điểm nhấn khi phối\n{TAG:0e00320002000000}{TAG:0e000000030002000100}{TAG:0e008c000300020000cd}{TAG:0e00000003000200ffff} cho trang phục của mình.\nNếu bạn chưa biết bắt đầu từ đâu,{TAG:0e0028002200040000cd0000}\ncứ chọn mặc thêm những món thật ăn rơ với nó là được.\n{TAG:0e0028000300040000cd0000}Nếu bạn phối đồ ton-sur-ton từ đầu đến chân,\nthì bộ cánh sẽ cực kỳ \"thời thượng\" luôn đấy.\n{TAG:0e0028003700040000cd0000}À mà, đó là cách giới thời trang vẫn hay khen ngợi thôi nhé.",
        "new_dst": "{TAG:0e0028000200040000cd0000}Của bạn đây. Món này là {TAG:0e00320002000000}\n{TAG:0e000000030002000100}{TAG:0e007d00000002000000}{TAG:0e00000003000200ffff}.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Bạn chỉ cần lấy món này làm cảm hứng khi phối\nmột bộ trang phục {TAG:0e00320002000000}{TAG:0e000000030002000100}{TAG:0e008c000300020000cd}{TAG:0e00000003000200ffff}.\nNếu bạn chưa biết làm sao,{TAG:0e0028002200040000cd0000}\ncứ chọn mặc thêm những món thật ăn rơ với nó là được.\n{TAG:0e0028000300040000cd0000}Nếu bạn phối hợp mọi thứ hài hòa từ đầu đến chân,\nthì bộ cánh sẽ cực kỳ \"thời thượng\" luôn đấy.\n{TAG:0e0028003700040000cd0000}À mà, đó là cách giới thời trang vẫn hay khen ngợi thôi nhé.",
    },
    # 2. [P2] Snooty: OT_FreeB_Furniture_Genre.msbt.json:033
    {
        "file": "TalkNNpc_USen/G3_Ot/Free/OT_FreeB_Furniture_Genre.msbt.json",
        "label": "033",
        "desc": "Snooty: giữ cảm nhận hơi ấm dễ chịu, bỏ ngắm kỹ",
        "expected_old_dst": "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028000f00040000cd0000}Khoan đã, dừng lại một chút coi! {TAG:0e000a0002000000}Ai lại vứt món\n{TAG:0e00320002000000}{TAG:0e007d00000002000000}\nchỏng chơ ngoài này thế này?!{TAG:0e00000004000000}{TAG:0e0014000300020003cd}{TAG:0e0014000300020006cd}{TAG:0e0028002d00040000cd0000}Nhỡ trời nóng quá,{TAG:0e000a0001000000} tôi sẽ đổ mồ hôi nhễ nhại,{TAG:0e000a0002000000}\nrồi cả lớp phấn trang điểm xinh đẹp của tôi sẽ trôi nhem nhuốc ra mất, và{TAG:0e006e0000000000}{TAG:0e000a0003000000}và{TAG:0e006e0000000000}{TAG:0e000a0003000000}{TAG:0e0028003400040000cd0000}\ncơ mà thực ra ngắm kỹ lại thấy cũng hay ho phết nhỉ{TAG:0e006e0000000000}",
        "new_dst": "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028000f00040000cd0000}Khoan đã, dừng lại một chút coi! {TAG:0e000a0002000000}Ai lại vứt món\n{TAG:0e00320002000000}{TAG:0e007d00000002000000}\nchỏng chơ ngoài này thế này?!{TAG:0e00000004000000}{TAG:0e0014000300020003cd}{TAG:0e0014000300020006cd}{TAG:0e0028002d00040000cd0000}Nhỡ trời nóng quá,{TAG:0e000a0001000000} tôi sẽ đổ mồ hôi nhễ nhại,{TAG:0e000a0002000000}\nrồi cả lớp trang điểm của tôi sẽ trôi nhem nhuốc ra mất, và{TAG:0e006e0000000000}{TAG:0e000a0003000000}và{TAG:0e006e0000000000}{TAG:0e000a0003000000}{TAG:0e0028003400040000cd0000}\nmà… thật ra cũng dễ chịu đấy chứ…{TAG:0e006e0000000000}",
    },
    # 3. [P2] Blathers: SP_owl_Comment_DiveFish.msbt.json:DiveFish_07303
    {
        "file": "TalkSNpc_USen/owl/SP_owl_Comment_DiveFish.msbt.json",
        "label": "DiveFish_07303",
        "desc": "Blathers: giữ ý vị thuốc độc, khớp lợn biển sâu với String_USen",
        "expected_old_dst": "{TAG:0e0028003700040000cd0000}Chưa từng có sinh vật nào nằm giữa ranh giới\nkỳ dị và dễ thương tài tình như\nloài {TAG:0e000000030002000100}lợn biển{TAG:0e00000003000200ffff} này cả.\n{TAG:0e0028002900040000cd0000}{TAG:0e000000030002000100}Lợn biển{TAG:0e00000003000200ffff} thực chất là một loài {TAG:0e000000030002000100}hải\nsâm{TAG:0e00000003000200ffff} cư trú sâu thẳm dưới\nđáy đại dương.\nDài khoảng bốn inch, {TAG:0e000a0001000000}{TAG:0e0028002200040000cd0000}những sinh vật màu hồng mềm mại\nkỳ quặc này dùng các ống chân và\nxúc tu để bò đi khắp nơi.\n{TAG:0e0028002900040000cd0000}Chúng lùng sục kiếm ăn trong bùn đất,{TAG:0e000a0001000000}\nhút lấy các mảnh vụn hữu cơ từ\nxác động vật phân hủy.\nTuy nhiên, kẻ săn mồi hãy coi chừng{TAG:0e006e0000000000}\n{TAG:0e0028003900040000cd0000}Chú 'lợn con' này chứa độc tố chết người đấy!",
        "new_dst": "{TAG:0e0028003700040000cd0000}Chưa từng có sinh vật nào nằm giữa ranh giới\nkỳ dị và dễ thương tài tình như\nloài {TAG:0e000000030002000100}lợn biển sâu{TAG:0e00000003000200ffff} này cả.\n{TAG:0e0028002900040000cd0000}{TAG:0e000000030002000100}Lợn biển sâu{TAG:0e00000003000200ffff} thực chất là một loài {TAG:0e000000030002000100}hải\nsâm{TAG:0e00000003000200ffff} cư trú sâu thẳm dưới\nđáy đại dương.\nDài khoảng bốn inch, {TAG:0e000a0001000000}{TAG:0e0028002200040000cd0000}những sinh vật màu hồng mềm mại\nkỳ quặc này dùng các ống chân và\nxúc tu để bò đi khắp nơi.\n{TAG:0e0028002900040000cd0000}Chúng lùng sục kiếm ăn trong bùn đất,{TAG:0e000a0001000000}\nhút lấy các mảnh vụn hữu cơ từ\nxác động vật phân hủy.\nTuy nhiên, kẻ săn mồi hãy coi chừng{TAG:0e006e0000000000}\n{TAG:0e0028003900040000cd0000}Chú 'lợn con' này có vị chẳng khác nào thuốc độc!",
    },
    # 4. [P2] Kapp’n: SP_kpp_Amiibo.msbt.json:101
    {
        "file": "TalkSNpc_USen/kpp/SP_kpp_Amiibo.msbt.json",
        "label": "101",
        "desc": "Kapp'n: xưng chú - nhóc, bỏ phi thuyền / lão già",
        "expected_old_dst": "{TAG:0e0028000200040000cd0000}Hè hè,{TAG:0e000a0002000000}{TAG:0e0028002400040000cd0000} nhóc con có việc gì cần tới lão già\n{TAG:0e000000030002000300}Kapp'n{TAG:0e00000003000200ffff} này thế?{TAG:0e000a00000002002800}{TAG:0e000a0002000000}{TAG:0e0028001d00040000cd0000} Hả? Nhà nghỉ dưỡng á?{TAG:0e000a0002000000} Nghe còn bùi tai\nhơn cả kho báu chôn giấu ấy chứ{TAG:0e006e0000000000}\n{TAG:0e0028002500040000cd0000}Lão đồng ý hai tay hai chân luôn.{TAG:0e000a00000002002800}{TAG:0e0028002900040000cd0000} Nhưng nhóc phải\nthiết kế nó thành một chốn nghỉ ngơi bề thế đủ chỗ\ncho cả ba thế hệ nhà lão cùng hưởng đấy nhé!{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Lão sẽ giương buồm phi thuyền qua đó ngay để\nnghe nhóc trình bày kế hoạch.{TAG:0e000a00000002002800}{TAG:0e0028000200040000cd0000} Căn nhà này chắc chắn phải trữ sẵn thật nhiều dưa leo đấy, đúng không nào?",
        "new_dst": "{TAG:0e0028000200040000cd0000}Hè hè,{TAG:0e000a0002000000}{TAG:0e0028002400040000cd0000} nhóc có việc gì cần tới chú\n{TAG:0e000000030002000300}Kapp'n{TAG:0e00000003000200ffff} này thế?{TAG:0e000a00000002002800}{TAG:0e000a0002000000}{TAG:0e0028001d00040000cd0000} Hả? Nhà nghỉ dưỡng á?{TAG:0e000a0002000000} Nghe còn bùi tai\nhơn cả kho báu chôn giấu ấy chứ{TAG:0e006e0000000000}\n{TAG:0e0028002500040000cd0000}Chú tham gia một tay luôn.{TAG:0e000a00000002002800}{TAG:0e0028002900040000cd0000} Nhưng nhóc phải\nthiết kế nó thành một chốn nghỉ ngơi bề thế đủ chỗ\ncho cả ba thế hệ nhà chú cùng hưởng đấy nhé!{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Chú sẽ giương buồm sang đó ngay để\nnghe chuyện của nhóc đây.{TAG:0e000a00000002002800}{TAG:0e0028000200040000cd0000} Căn nhà này chắc chắn phải trữ sẵn thật nhiều dưa leo đấy, đúng không nào?",
    },
    # 5. [P2] Isabelle: SP_sza_50_IslandEvaluation.msbt.json:021
    {
        "file": "TalkSNpc_USen/sza/SP_sza_50_IslandEvaluation.msbt.json",
        "label": "021",
        "desc": "Isabelle: xưng mình, khắp hòn đảo... từ suối ra tới biển",
        "expected_old_dst": "{TAG:0e0028002900040000cd0000}Theo các phản hồi gần đây,\nấn tượng chung của mọi người là hòn đảo của chúng ta\nvẫn còn thiếu {TAG:0e000000030002000100}cảnh quan hấp dẫn{TAG:0e00000003000200ffff}.\n{TAG:0e0028000d00040000cd0000}Và tôi tin rằng chỉ có một cách duy nhất\nđể chúng ta đáp lại những góp ý này{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028001e00040000cd0000}{TAG:0e000a0002000000}{TAG:0e00000004000000}{TAG:0e0028000300040000cd0000}{TAG:0e000000030002000100}Trang hoàng lại toàn bộ hòn đảo{TAG:0e00000003000200ffff},\ntừ đầu đến chân{TAG:0e006e0000000000}{TAG:0e0028003200040000cd0000}{TAG:0e000a0002000000}, từ đầu nguồn ra tới tận biển khơi!",
        "new_dst": "{TAG:0e0028002900040000cd0000}Theo các phản hồi gần đây,\nấn tượng chung của mọi người là hòn đảo của tụi mình\nvẫn còn thiếu {TAG:0e000000030002000100}cảnh quan hấp dẫn{TAG:0e00000003000200ffff}.\n{TAG:0e0028000d00040000cd0000}Và mình nghĩ chỉ có một cách duy nhất\nđể tụi mình đáp lại những góp ý này thôi{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028001e00040000cd0000}{TAG:0e000a0002000000}{TAG:0e00000004000000}{TAG:0e0028000300040000cd0000}{TAG:0e000000030002000100}Trang hoàng lại toàn bộ hòn đảo{TAG:0e00000003000200ffff},\nkhắp hòn đảo…{TAG:0e006e0000000000}{TAG:0e0028003200040000cd0000}{TAG:0e000a0002000000} từ suối ra tới biển!",
    },
    # 6. [P2] Lazy: BO_Select_General.msbt.json:010
    {
        "file": "TalkNNpc_USen/B1_Bo/Select/BO_Select_General.msbt.json",
        "label": "010",
        "desc": "Lazy: sửa xưng mình thành tớ",
        "expected_old_dst": "{TAG:0e0028000600040000cd0000}Mình đang định tặng quà để cảm ơn cậu nè{TAG:0e0028001a00040000cd0000}, cơ mà túi đồ của cậu đang chật ních đủ thứ rồi!{TAG:0e00000004000000}Hình như trong đó có cả mấy con còn sống nữa hả?{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Đừng bận tâm nha.{TAG:0e000a00000002003200} {TAG:0e0028002200040000cd0000}Để lát nữa mình gửi quà về tận nhà cho cậu sau nhé, {TAG:0e006e0006000000}!",
        "new_dst": "{TAG:0e0028000600040000cd0000}Tớ đang định tặng quà để cảm ơn cậu nè{TAG:0e0028001a00040000cd0000}, cơ mà túi đồ của cậu đang chật ních đủ thứ rồi!{TAG:0e00000004000000}Hình như trong đó có cả mấy con còn sống nữa hả?{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Đừng bận tâm nha.{TAG:0e000a00000002003200} {TAG:0e0028002200040000cd0000}Để lát nữa tớ gửi quà về tận nhà cho cậu sau nhé, {TAG:0e006e0006000000}!",
    },
    # 7. [P2] Leap Year Birthday: OT_GEvent_BirthdayP_G.msbt.json:016
    {
        "file": "TalkNNpc_USen/G3_Ot/GEvent/OT_GEvent_BirthdayP_G.msbt.json",
        "label": "016",
        "desc": "Leap Year Birthday: ăn mừng bù những lần trước",
        "expected_old_dst": "{TAG:0e0028003400040000cd0000}Sinh nhật của cậu bốn năm mới có một lần{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028001500040000cd0000} nhưng cuối cùng thì{TAG:0e000a0001000000} ngày trọng đại ấy cũng đã tới rồi!\n{TAG:0e0028001b00040000cd0000}Tôi đề nghị tụi mình phải ăn mừng lớn gấp bốn lần bình thường mới bõ! {TAG:0e000a00000002002800}{TAG:0e0028000600040000cd0000}Dù sao thì, {TAG:0e000a0001000000}tụi mình cũng còn bao nhiêu chuyện phải bù đắp lại cho nhau mà.",
        "new_dst": "{TAG:0e0028003400040000cd0000}Sinh nhật của bạn bốn năm mới có một lần{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028001500040000cd0000} nhưng cuối cùng thì{TAG:0e000a0001000000} ngày trọng đại ấy cũng đã tới rồi!\n{TAG:0e0028001b00040000cd0000}Tôi đề nghị tụi mình phải ăn mừng lớn gấp bốn lần bình thường mới bõ! {TAG:0e000a00000002002800}{TAG:0e0028000600040000cd0000}Dù sao thì, {TAG:0e000a0001000000}còn phải ăn mừng bù những lần trước nữa chứ.",
    },
    # 8. [P2] K.K.: SP_tkk.msbt.json:001
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk.msbt.json",
        "label": "001",
        "desc": "K.K. Slider: hôm nay tôi diễn đến đây thôi",
        "expected_old_dst": "Thứ lỗi nhé, người anh em sành điệu, nhưng tôi vừa chơi hết các bản nhạc rồi.{TAG:0e000a00000002003c00} {TAG:0e002d000500040000cd0000}Lúc nào rảnh cứ ghé lại đây nếu muốn thưởng thức buổi diễn nhé, hiểu chứ?",
        "new_dst": "Thứ lỗi nhé, người anh em sành điệu, nhưng hôm nay tôi diễn đến đây thôi.{TAG:0e000a00000002003c00} {TAG:0e002d000500040000cd0000}Lúc nào rảnh cứ ghé lại đây nếu muốn thưởng thức buổi diễn nhé, hiểu chứ?",
    },
    # 9. [P2] Smug: ZK_FreeA_ClothesP.msbt.json:309
    {
        "file": "TalkNNpc_USen/B4_Zk/Free/ZK_FreeA_ClothesP.msbt.json",
        "label": "309",
        "desc": "Smug: giữ từ lóng tự tạo NOODLING",
        "expected_old_dst": "{TAG:0e0028001a00040000cd0000}Chà. {TAG:0e000a00000002002800}Không phải ai cũng có thể diện nổi bộ trang phục nổi bật đến thế đâu.{TAG:0e000a00000002002800} {TAG:0e0028000700040000cd0000}Cơ mà trông cậu lúc này đúng là CHẤT CHƠI vô cùng, {TAG:0e006e0005000000}!{TAG:0e00000004000000}{TAG:0e0028003200040000cd0000}Cậu thấy từ đó thế nào?{TAG:0e000a0001000000} Chất chơi ấy?{TAG:0e000a0002000000} Tôi đang cố biến nó thành tiếng lóng thịnh hành đấy.",
        "new_dst": "{TAG:0e0028001a00040000cd0000}Chà. {TAG:0e000a00000002002800}Không phải ai cũng có thể diện nổi bộ trang phục nổi bật đến thế đâu.{TAG:0e000a00000002002800} {TAG:0e0028000700040000cd0000}Cơ mà trông cậu lúc này đúng là NOODLING hết nấc luôn, {TAG:0e006e0005000000}!{TAG:0e00000004000000}{TAG:0e0028003200040000cd0000}Cậu thấy từ đó thế nào?{TAG:0e000a0001000000} Noodling ấy?{TAG:0e000a0002000000} Tôi đang cố biến nó thành tiếng lóng thịnh hành đấy.",
    },
    # 10. [P2] Sisterly: 7 nhãn thay cưng
    {
        "file": "TalkNNpc_USen/G4_An/Free/AN_FreeA_ClothesP.msbt.json",
        "label": "308",
        "desc": "Sisterly: thay cưng bằng em",
        "expected_old_dst": "{TAG:0e0028002600040000cd0000}Cưng sắp sửa tham gia trận đấu vật hay sao thế hả, {TAG:0e006e0005000000}?{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Đừng lo nhé. {TAG:0e000a0001000000}Cưng làm được mà.{TAG:0e000a0002000000} Thấy cưng chạy lăng xăng suốt ngày thế kia,{TAG:0e000a0001000000} {TAG:0e0028000200040000cd0000}cưng cứ né đòn cho tới khi đối thủ kiệt sức là thắng chắc!",
        "new_dst": "{TAG:0e0028002600040000cd0000}Em sắp sửa tham gia trận đấu vật hay sao thế hả, {TAG:0e006e0005000000}?{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Đừng lo nhé. {TAG:0e000a0001000000}Em làm được mà.{TAG:0e000a0002000000} Thấy em chạy lăng xăng suốt ngày thế kia,{TAG:0e000a0001000000} {TAG:0e0028000200040000cd0000}em cứ né đòn cho tới khi đối thủ kiệt sức là thắng chắc!",
    },
    {
        "file": "TalkNNpc_USen/G4_An/Free/AN_FreeA_First01.msbt.json",
        "label": "017",
        "desc": "Sisterly: thay cưng bằng nhóc",
        "expected_old_dst": "{TAG:0e0028002000040000cd0000}Mưa đang trút nước xối xả luôn ấy{TAG:0e006e0000000000}{TAG:0e000a0002000000} {TAG:0e0028003700040000cd0000}Có khi cưng phải nói thật to thì chị mới nghe thấy được đấy, {TAG:0e006e0005000000}!",
        "new_dst": "{TAG:0e0028002000040000cd0000}Mưa đang trút nước xối xả luôn ấy{TAG:0e006e0000000000}{TAG:0e000a0002000000} {TAG:0e0028003700040000cd0000}Có khi nhóc phải nói thật to thì chị mới nghe thấy được đấy, {TAG:0e006e0005000000}!",
    },
    {
        "file": "TalkNNpc_USen/G4_An/Free/AN_FreeA_First02.msbt.json",
        "label": "017",
        "desc": "Sisterly: thay cưng bằng nhóc",
        "expected_old_dst": "{TAG:0e0028002000040000cd0000}Mưa đang trút nước xối xả luôn ấy{TAG:0e006e0000000000}{TAG:0e000a0002000000} {TAG:0e0028003700040000cd0000}Có khi cưng phải nói thật to thì chị mới nghe thấy được đấy, {TAG:0e006e0005000000}!",
        "new_dst": "{TAG:0e0028002000040000cd0000}Mưa đang trút nước xối xả luôn ấy{TAG:0e006e0000000000}{TAG:0e000a0002000000} {TAG:0e0028003700040000cd0000}Có khi nhóc phải nói thật to thì chị mới nghe thấy được đấy, {TAG:0e006e0005000000}!",
    },
    {
        "file": "TalkNNpc_USen/G4_An/Game/AN_Game_HighLow.msbt.json",
        "label": "115",
        "desc": "Sisterly: thay cưng bằng nhóc",
        "expected_old_dst": "{TAG:0e0028003700040000cd0000}Xem ra hôm nay không phải ngày may mắn của cưng rồi. {TAG:0e000a0002000000}Ai mà chẳng có lúc như vậy, đừng bận tâm làm gì nhé. {TAG:0e000a0002000000}{TAG:0e0028000600040000cd0000}Vẫn còn dịp khác phục thù mà, {TAG:0e006e0005000000}!",
        "new_dst": "{TAG:0e0028003700040000cd0000}Xem ra hôm nay không phải ngày may mắn của nhóc rồi. {TAG:0e000a0002000000}Ai mà chẳng có lúc như vậy, đừng bận tâm làm gì nhé. {TAG:0e000a0002000000}{TAG:0e0028000600040000cd0000}Vẫn còn dịp khác phục thù mà, {TAG:0e006e0005000000}!",
    },
    {
        "file": "TalkNNpc_USen/G4_An/OneRoom/AN_Facility_Cafe.msbt.json",
        "label": "024_01",
        "desc": "Sisterly: thay cưng bằng em",
        "expected_old_dst": "{TAG:0e0028002500040000cd0000}Này, không có gì phải ngại đâu nha.{TAG:0e000a0002000000} Cứ ới chị một tiếng nếu cưng cần gì nhé, {TAG:0e006e0005000000}!",
        "new_dst": "{TAG:0e0028002500040000cd0000}Này, không có gì phải ngại đâu nha.{TAG:0e000a0002000000} Cứ ới chị một tiếng nếu em cần gì nhé, {TAG:0e006e0005000000}!",
    },
    {
        "file": "TalkNNpc_USen/G4_An/OneRoom/AN_Spot_WherearenMainField.msbt.json",
        "label": "117_02",
        "desc": "Sisterly: thay cưng bằng em",
        "expected_old_dst": "{TAG:0e0028001a00040000cd0000}Ơ, kìa{TAG:0e006e0000000000}cưng đang trong ca làm việc đúng không nè?{TAG:0e000a00000002002800} {TAG:0e0028002400040000cd0000}Đừng bận tâm nhé.{TAG:0e000a0001000000} Chuyện này để lúc khác cũng được mà.",
        "new_dst": "{TAG:0e0028001a00040000cd0000}Ơ, kìa{TAG:0e006e0000000000}em đang trong ca làm việc đúng không nè?{TAG:0e000a00000002002800} {TAG:0e0028002400040000cd0000}Đừng bận tâm nhé.{TAG:0e000a0001000000} Chuyện này để lúc khác cũng được mà.",
    },
    {
        "file": "TalkNNpc_USen/G4_An/Quest/AN_Quest_CatchFishInsect_Begin.msbt.json",
        "label": "016",
        "desc": "Sisterly: thay cưng bằng nhóc",
        "expected_old_dst": "{TAG:0e0028002500040000cd0000}Ừ{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028003700040000cd0000}Chị biết dạo này cưng đang bận bịu trăm công nghìn việc mà.{TAG:0e000a0002000000} Không sao đâu nè, {TAG:0e006e0005000000}!",
        "new_dst": "{TAG:0e0028002500040000cd0000}Ừ{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028003700040000cd0000}Chị biết dạo này nhóc đang bận bịu trăm công nghìn việc mà.{TAG:0e000a0002000000} Không sao đâu nè, {TAG:0e006e0005000000}!",
    },
]

def extract_tags(text):
    return re.findall(r"\{TAG:[^}]+\}", text)

def main():
    print("=== BẮT ĐẦU KIỂM TRA VÀ ÁP DỤNG REMEDIATION ===")
    errors = 0
    
    # Bước 1: Validate tất cả các mục trước khi ghi
    for item in REMEDIATION_ITEMS:
        fpath_raw = os.path.join(RAW_DIR, item["file"])
        fpath_trans = os.path.join(TRANS_DIR, item["file"])
        
        if not os.path.exists(fpath_raw):
            print(f"LỖI: Không tìm thấy raw file: {fpath_raw}")
            errors += 1
            continue
        if not os.path.exists(fpath_trans):
            print(f"LỖI: Không tìm thấy translated file: {fpath_trans}")
            errors += 1
            continue
            
        with open(fpath_raw, "r", encoding="utf-8") as f:
            raw_data = json.load(f)
        with open(fpath_trans, "r", encoding="utf-8") as f:
            trans_data = json.load(f)
            
        raw_entry = next((e for e in raw_data["entries"] if e["label"] == item["label"]), None)
        trans_entry = next((e for e in trans_data["entries"] if e["label"] == item["label"]), None)
        
        if not raw_entry or not trans_entry:
            print(f"LỖI: Không tìm thấy label {item['label']} trong {item['file']}")
            errors += 1
            continue
            
        # Kiểm tra expected_old_dst
        if trans_entry["dst"] != item["expected_old_dst"]:
            print(f"CẢNH BÁO / LỖI STALE trong {item['file']}:{item['label']}:")
            print("  Hiện tại:", repr(trans_entry["dst"]))
            print("  Kỳ vọng :", repr(item["expected_old_dst"]))
            errors += 1
            continue
            
        # Kiểm tra tags giữa raw_entry["src"] và item["new_dst"]
        raw_tags = extract_tags(raw_entry["src"])
        new_tags = extract_tags(item["new_dst"])
        if raw_tags != new_tags:
            print(f"LỖI TAG MISMATCH trong {item['file']}:{item['label']}:")
            print("  Raw tags :", raw_tags)
            print("  New tags :", new_tags)
            errors += 1
            continue

    if errors > 0:
        print(f"\n❌ Dừng lại: Phát hiện {errors} lỗi kiểm định trước khi ghi.")
        sys.exit(1)
        
    print(f"✅ Đã kiểm định hoàn hảo {len(REMEDIATION_ITEMS)}/{len(REMEDIATION_ITEMS)} mục! Tiến hành áp dụng...")

    # Bước 2: Áp dụng vào translated/
    files_modified = set()
    for item in REMEDIATION_ITEMS:
        fpath_trans = os.path.join(TRANS_DIR, item["file"])
        with open(fpath_trans, "r", encoding="utf-8") as f:
            trans_data = json.load(f)
        for e in trans_data["entries"]:
            if e["label"] == item["label"]:
                e["dst"] = item["new_dst"]
                break
        with open(fpath_trans, "w", encoding="utf-8") as f:
            json.dump(trans_data, f, ensure_ascii=False, indent=2)
        files_modified.add(item["file"])
        print(f"  [ĐÃ CẬP NHẬT] {item['file']}:{item['label']} - {item['desc']}")

    print(f"\n🎉 Hoàn thành áp dụng cho {len(REMEDIATION_ITEMS)} nhãn trên {len(files_modified)} files!")

if __name__ == "__main__":
    main()
