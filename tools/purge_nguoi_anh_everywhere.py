#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/purge_nguoi_anh_everywhere.py
Purges all machine-translated 'người Anh' artifacts across all files,
restoring faithful Vietnamese context and character persona while preserving 100% of control tags.
"""

import json
import os
import re

BASE_DIR = "/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/translated"

# Map of (relative_path, label) -> replacement dst string
FIXES = {
    # 1: MNC Wherearen Garden
    ("TalkSNpc_USen/mnc/SP_mnc_Spot_WherearenGarden.msbt.json", "111_01"): (
        "{TAG:0e0028003400040000cd0000}Những người quen biết gần đây đã đến đây\n"
        "và cảm ơn tớ rất nhiều. {TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Khi dự án phát triển khu đất đó\n"
        "dừng lại, những người sống ở đây\n"
        "thực sự rất thất vọng.{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Thế nên thấy bây giờ đảo náo nhiệt thế này, với\n"
        "các cơ sở mới mở cửa và khách du lịch\n"
        "ghé thăm nhiều hơn,{TAG:0e0028000200040000cd0000}{TAG:0e006e0000000000} họ vui lắm.{TAG:0e00000004000000}Tớ không cảm thấy mình làm được nhiều đến thế,\n"
        "{TAG:0e0028003200040000cd0000}nhưng thật vui khi biết mọi người đều thích\n"
        "những gì đang diễn ra."
    ),

    # 2: UPA Hotel Guest
    ("TalkSNpc_USen/upa/SP_upa_HotelGuest.msbt.json", "201_01"): (
        "{TAG:0e0028000200040000cd0000}Tôi thực sự nên chụp vài bức ảnh để\n"
        "kỷ niệm thời gian tôi ở trong\n"
        "khách sạn sang trọng này. {TAG:0e00000004000000}{TAG:0e0028001800040000cd0000}Dù sao thì, {TAG:0e000a0001000000}mọi người ai cũng thích ngắm những bức ảnh\n"
        "hậu trường lộng lẫy của các\n"
        "ngôi sao bận rộn như tôi mà! {TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Chà, {TAG:0e000a0001000000}thực ra tôi đâu có bận rộn chạy vạy đâu,{TAG:0e006e0000000000}{TAG:0e0028001400040000cd0000}\n"
        "nên chắc mọi bức ảnh tôi chụp\n"
        "đều là hậu trường rồi!"
    ),

    # 3: GUL Pirate
    ("TalkSNpc_USen/gul/SP_gulB.msbt.json", "126"): (
        "{TAG:0e0028001b00040000cd0000}Kìa! {TAG:0e000a0001000000}Chẳng phải người anh em chiến hữu yêu quý của ta đây sao!"
    ),

    # 4 & 5: OWL Deinonychus
    ("TalkSNpc_USen/owl/SP_owl_Comment_Fossil.msbt.json", "Fossil_00210"): (
        "{TAG:0e0028001200040000cd0000}Khụ khụ{TAG:0e006e0000000000} Vâng, có thể bạn chưa từng nghe\n"
        "về {TAG:0e000000030002000100}Deinonychus{TAG:0e00000003000200ffff}, nhưng bạn có thể đã\n"
        "nghe nói về loài họ hàng của nó là Velociraptor.\n"
        "{TAG:0e0028000d00040000cd0000}Cả hai đều là thú săn mồi nổi tiếng với\n"
        "móng vuốt ngón chân khổng lồ đáng sợ.\n"
        "Chúng cũng có thể có cả lông vũ nữa.\n"
        "{TAG:0e0028002600040000cd0000}Sự khác biệt chính giữa chúng là gì?\n"
        "Kích cỡ. {TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000}{TAG:0e000000030002000100}Deinonychus{TAG:0e00000003000200ffff} cao khoảng 7\n"
        "feet và nặng tới 160 pound.\n"
        "{TAG:0e0028000500040000cd0000}Còn Velociraptor nhỏ bé, mặt khác,\n"
        "chỉ cao gọn gàng khoảng 2 feet\n"
        "và nặng chừng 33 pound mà thôi!\n"
        "{TAG:0e0028001400040000cd0000}Tôi nghe nói những người gặp người nổi\n"
        "tiếng ngoài đời thường rất bất ngờ\n"
        "khi thấy họ lại thấp bé đến thế!"
    ),
    ("TalkSNpc_USen/owl/SP_owl_Comment_Fossil.msbt.json", "Fossil_00211"): (
        "{TAG:0e0028001200040000cd0000}Khụ khụ{TAG:0e006e0000000000} Vâng, có thể bạn chưa từng nghe\n"
        "về {TAG:0e000000030002000100}Deinonychus{TAG:0e00000003000200ffff}, nhưng bạn có thể đã\n"
        "nghe nói về loài họ hàng của nó là Velociraptor.\n"
        "{TAG:0e0028000d00040000cd0000}Cả hai đều là thú săn mồi nổi tiếng với\n"
        "móng vuốt ngón chân khổng lồ đáng sợ.\n"
        "Chúng cũng có thể có cả lông vũ nữa.\n"
        "{TAG:0e0028002600040000cd0000}Sự khác biệt chính giữa chúng là gì?\n"
        "Kích cỡ. {TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000}{TAG:0e000000030002000100}Deinonychus{TAG:0e00000003000200ffff} cao khoảng 7\n"
        "feet và nặng tới 160 pound.\n"
        "{TAG:0e0028000500040000cd0000}Còn Velociraptor nhỏ bé, mặt khác,\n"
        "chỉ cao gọn gàng khoảng 2 feet\n"
        "và nặng chừng 33 pound mà thôi!\n"
        "{TAG:0e0028001400040000cd0000}Tôi nghe nói những người gặp người nổi\n"
        "tiếng ngoài đời thường rất bất ngờ\n"
        "khi thấy họ lại thấp bé đến thế!"
    ),

    # 6, 7, 8: OWL Spinosaurus
    ("TalkSNpc_USen/owl/SP_owl_Comment_Fossil.msbt.json", "Fossil_00222"): (
        "{TAG:0e0028002900040000cd0000}Khụ khụ. Vâng. {TAG:0e000000030002000100}Spinosaurus{TAG:0e00000003000200ffff} là một loài\n"
        "khủng long ăn thịt khổng lồ,\n"
        "kích thước xấp xỉ một con T. Rex.\n"
        "{TAG:0e0028000d00040000cd0000}Tuy nhiên, không giống người họ hàng nổi tiếng hơn,\n"
        "{TAG:0e000000030002000100}Spinosaurus{TAG:0e00000003000200ffff} dường như đã dành phần lớn\n"
        "thời gian sinh sống dưới nước.\n"
        "{TAG:0e0028001a00040000cd0000}Tương tự như loài cá sấu ngày nay, sinh vật này\n"
        "sống bằng chế độ ăn cả cá LẪN\n"
        "động vật trên cạn.\n"
        "{TAG:0e0028002b00040000cd0000}Riêng cá nhân tôi chỉ thấy nhẹ nhõm vì\n"
        "nó không đi săn con mồi BIẾT BAY!"
    ),
    ("TalkSNpc_USen/owl/SP_owl_Comment_Fossil.msbt.json", "Fossil_00223"): (
        "{TAG:0e0028002900040000cd0000}Khụ khụ. Vâng. {TAG:0e000000030002000100}Spinosaurus{TAG:0e00000003000200ffff} là một loài\n"
        "khủng long ăn thịt khổng lồ,\n"
        "kích thước xấp xỉ một con T. Rex.\n"
        "{TAG:0e0028000d00040000cd0000}Tuy nhiên, không giống người họ hàng nổi tiếng hơn,\n"
        "{TAG:0e000000030002000100}Spinosaurus{TAG:0e00000003000200ffff} dường như đã dành phần lớn\n"
        "thời gian sinh sống dưới nước.\n"
        "{TAG:0e0028001a00040000cd0000}Tương tự như loài cá sấu ngày nay, sinh vật này\n"
        "sống bằng chế độ ăn cả cá LẪN\n"
        "động vật trên cạn.\n"
        "{TAG:0e0028002b00040000cd0000}Riêng cá nhân tôi chỉ thấy nhẹ nhõm vì\n"
        "nó không đi săn con mồi BIẾT BAY!"
    ),
    ("TalkSNpc_USen/owl/SP_owl_Comment_Fossil.msbt.json", "Fossil_00224"): (
        "{TAG:0e0028002900040000cd0000}Khụ khụ. Vâng. {TAG:0e000000030002000100}Spinosaurus{TAG:0e00000003000200ffff} là một loài\n"
        "khủng long ăn thịt khổng lồ,\n"
        "kích thước xấp xỉ một con T. Rex.\n"
        "{TAG:0e0028000d00040000cd0000}Tuy nhiên, không giống người họ hàng nổi tiếng hơn,\n"
        "{TAG:0e000000030002000100}Spinosaurus{TAG:0e00000003000200ffff} dường như đã dành phần lớn\n"
        "thời gian sinh sống dưới nước.\n"
        "{TAG:0e0028001a00040000cd0000}Tương tự như loài cá sấu ngày nay, sinh vật này\n"
        "sống bằng chế độ ăn cả cá LẪN\n"
        "động vật trên cạn.\n"
        "{TAG:0e0028002b00040000cd0000}Riêng cá nhân tôi chỉ thấy nhẹ nhõm vì\n"
        "nó không đi săn con mồi BIẾT BAY!"
    ),

    # 9: OWL Fish Puffer
    ("TalkSNpc_USen/owl/SP_owl_Comment_Fish.msbt.json", "Fish_02263"): (
        "{TAG:0e0028000600040000cd0000}Giống như loài họ hàng cá nóc nhím, khi\n"
        "cá nóc cảm thấy bị đe dọa, nó sẽ\n"
        "phồng to thành một quả bóng đầy gai.\n"
        "{TAG:0e0028000d00040000cd0000}Điểm khác biệt lớn nhất giữa chúng\n"
        "là cá nóc này không chứa kịch độc\n"
        "chết người như họ hàng của nó.\n"
        "{TAG:0e0028000300040000cd0000}Nên dù trông có vẻ đáng sợ, mối nguy hiểm\n"
        "giảm bớt đáng kể cho tính mạng khiến\n"
        "nó dễ làm bạn hơn nhiều."
    ),

    # 10: ALW Wherearen Garden
    ("TalkSNpc_USen/alw/SP_alw_Spot_WherearenGarden.msbt.json", "111_04"): (
        "{TAG:0e0028000200040000cd0000}Tôi yêu cách người chồng chăm chỉ của tôi\n"
        "đặt trọn tâm huyết vào mỗi và\n"
        "mọi dự án tân trang.{TAG:0e00000004000000}{TAG:0e0028003800040000cd0000}Thành thật mà nói, niềm đam mê của anh ấy khiến tôi\n"
        "cảm thấy ghen tị một chút xíu{TAG:0e006e0000000000}{TAG:0e000a0003000000}\n"
        "{TAG:0e0028003200040000cd0000}Đừng nói với anh ấy là tôi bảo thế nhé."
    ),

    # 11: CHM Wherearen Garden 119_03
    ("TalkSNpc_USen/chm/SP_chm_Spot_WherearenGarden.msbt.json", "119_03"): (
        "{TAG:0e0028003700040000cd0000}Tớ phải nói rằng, tớ chưa bao giờ thích\n"
        "chạy nhảy loanh quanh các thứ{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028001500040000cd0000}Nhưng một khoảng sân như thế này truyền cảm hứng cho người ta\n"
        "vận động cơ bắp và di chuyển cơ thể,\n"
        "thật là tuyệt vời!"
    ),

    # 12: CHM Wherearen Garden 129_07
    ("TalkSNpc_USen/chm/SP_chm_Spot_WherearenGarden.msbt.json", "129_07"): (
        "{TAG:0e0028000200040000cd0000}Vậy thì, như người ta hay nói, hãy hoàn thành công việc thôi!\n"
        "{TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000}Không phải câu nói bay bướm nhất, nhưng\n"
        "khá là đúng lúc, phải nói vậy đấy{TAG:0e006e0000000000}"
    ),

    # 13: PLO Hotel Guest
    ("TalkSNpc_USen/plo/SP_plo_HotelGuest.msbt.json", "201_03"): (
        "{TAG:0e0028002000040000cd0000}Ôi!{TAG:0e000a0001000000} Cậu thích trang phục của tôi à?{TAG:0e000a0003000000}{TAG:0e0028000200040000cd0000} Ừ, bộ đồng\n"
        "phục giao hàng đã là một phần con người tôi rồi.{TAG:0e000a0002000000}\n"
        "Tôi mặc nó vào như một thói quen tự nhiên.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Dù vậy nó cũng cho tôi cơ hội để nói về\n"
        "công việc của mình.{TAG:0e000a00000002002800}{TAG:0e0028002900040000cd0000} Và tôi KHÔNG thể nào làm mất chiếc\n"
        "túi đưa thư quý giá này được.{TAG:0e00000004000000}{TAG:0e0028002400040000cd0000}Có vẻ việc luôn mặc bộ đồ nghề này\n"
        "là một ý tưởng khá đúng đắn đấy."
    ),

    # 14: CHY Wherearen Garden
    ("TalkSNpc_USen/chy/SP_chy_Spot_WherearenGarden.msbt.json", "119_03"): (
        "Tôi không thể ngừng ngắm nhìn nơi này được{TAG:0e006e0000000000}\n"
        "{TAG:0e000a0002000000}{TAG:0e0028000700040000cd0000}Nơi đây thực sự là thiên đường cho tôi và,{TAG:0e000a0001000000}\n"
        "tôi hy vọng,{TAG:0e000a0002000000} cho toàn bộ loài bọ.{TAG:0e00000004000000}{TAG:0e0028003200040000cd0000}Một ngày nào đó tôi sẽ gặp tri kỷ loài bọ của mình tại đây.\n"
        "Tôi tin chắc là vậy. {TAG:0e000a0002000000}{TAG:0e0028003900040000cd0000}Cảm giác rạo rực nôn nao\n"
        "ngay trong sâu thẳm tâm can tôi!"
    ),

    # 15 & 16: SLO Leif
    ("TalkSNpc_USen/slo/SP_slo.msbt.json", "050"): (
        "{TAG:0e0028002400040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0001000000},{TAG:0e000a0002000000}{TAG:0e0028000300040000cd0000} tớ đã từng nói với\n"
        "cậu chưa{TAG:0e000a0001000000} rằng cậu làm tớ nhớ đến một đóa\n"
        "{TAG:0e0087000200020000cd} rạng rỡ?\n"
        "{TAG:0e0028003100040000cd0000}Hmm{TAG:0e006e0000000000}{TAG:0e000a0002000000} Mặc dù ngay lúc này,\n"
        "tớ lại cảm thấy rung cảm kiểu {TAG:0e00320002000000}{TAG:0e0087000200020001cd}.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Điều quan trọng là,{TAG:0e000a0002000000} cậu là một trong những\n"
        "khách hàng thân thiết nhất của tớ,{TAG:0e000a0002000000} và tớ có một món\n"
        "quà nhỏ cảm ơn dành cho cậu.\n"
        "{TAG:0e0028000700040000cd0000}Đó là công thức chế tạo {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}hàng rào bụi cây{TAG:0e00000003000200ffff}."
    ),
    ("TalkSNpc_USen/slo/SP_slo_02_Commune.msbt.json", "040"): (
        "{TAG:0e0028002400040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0001000000},{TAG:0e000a0002000000}{TAG:0e0028000300040000cd0000} tớ đã từng nói với\n"
        "cậu chưa{TAG:0e000a0001000000} rằng cậu làm tớ nhớ đến một đóa\n"
        "{TAG:0e0087000200020000cd} rạng rỡ?\n"
        "{TAG:0e0028003100040000cd0000}Hmm{TAG:0e006e0000000000}{TAG:0e000a0002000000} Mặc dù ngay lúc này,\n"
        "tớ lại cảm thấy rung cảm kiểu {TAG:0e00320002000000}{TAG:0e0087000200020001cd}.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Điều quan trọng là,{TAG:0e000a0002000000} cậu là một trong những\n"
        "khách hàng thân thiết nhất của tớ,{TAG:0e000a0002000000} và tớ có một món\n"
        "quà nhỏ cảm ơn dành cho cậu.\n"
        "{TAG:0e0028000700040000cd0000}Đó là công thức chế tạo {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}hàng rào bụi cây{TAG:0e00000003000200ffff}."
    ),

    # 17: BO FreeA_First01 021
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeA_First01.msbt.json", "021"): (
        "{TAG:0e0028002200040000cd0000}Hôm nay cậu trông thật tuyệt. {TAG:0e000a0002000000}Tớ cũng cảm thấy\n"
        "mình khá là sành điệu đấy. {TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000}Tớ vừa đi ngang qua\n"
        "một cái gương và tự nhủ, {TAG:0e000a0002000000}{TAG:0e0028000700040000cd0000}\"Ồ,\n"
        "chàng trai này ngầu phết!\"{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Sau đó tớ nhận ra chàng trai đó\n"
        "chính là tớ, {TAG:0e006e0005000000}!"
    ),

    # 18: BO FreeA_AlwaysB 001
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeA_AlwaysB.msbt.json", "001"): (
        "{TAG:0e0028000b00040000cd0000}Tớ đoán là tớ chưa trưởng thành lắm,\n"
        "bởi vì mọi người cứ bảo,{TAG:0e000a0002000000}\n"
        "\"Cậu chưa trưởng thành lắm đâu,\n"
        "{TAG:0e006e000a000000}!\"{TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}Trưởng thành có nghĩa là gì nhỉ?{TAG:0e000a0002000000}\n"
        "{TAG:0e0028002500040000cd0000}Giống như quả chuối chín rục ấy hả?"
    ),

    # 19: BO FreeB_Seasons 103_04
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeB_Seasons.msbt.json", "103_04"): (
        "{TAG:0e0028002500040000cd0000}Ừ{TAG:0e006e0000000000} {TAG:0e000a0001000000}Tớ sẽ kiếm cho mình một chiếc áo len\n"
        "và một tách cà phê, {TAG:0e000a0002000000}rồi tớ sẽ quấn chăn\n"
        "nằm lăn ra sàn nhà.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Đó là cách tớ hòa mình vào mùa thu đấy,\n"
        "{TAG:0e006e0005000000}!"
    ),

    # 20: BO FreeA_ClothesP 204
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeA_ClothesP.msbt.json", "204"): (
        "{TAG:0e0028002000040000cd0000}Bộ trang phục cậu đang mặc{TAG:0e006e0000000000}{TAG:0e000a0002000000} {TAG:0e0028001600040000cd0000}nó làm\n"
        "tớ nhớ đến bộ {TAG:0e00320002000000}{TAG:0e007d00000002000000} của tớ!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Ý tớ là, chúng không giống nhau lắm,{TAG:0e000a0001000000}\n"
        "nhưng cả hai đều là quần áo, đúng không?\n"
        "{TAG:0e0028000700040000cd0000}Cứ như là sinh đôi ấy, {TAG:0e006e0005000000}!"
    ),

    # 21: BO FreeC_FurnitureP_Genre 999_01
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeC_FurnitureP_Genre.msbt.json", "999_01"): (
        "{TAG:0e0028000d00040000cd0000}Nhà người khác trông sang trọng ghê.{TAG:0e000a0003000000}\n"
        "{TAG:0e0028002500040000cd0000}Nhà của cậu cũng không ngoại lệ đâu, {TAG:0e006e0003000000}!{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Nhà tớ thì hơi luộm thuộm,\n"
        "nhưng tớ thích thế. Thoải mái cực kỳ!"
    ),

    # 22: BO FreeD_RumorN2 003_01
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeD_RumorN2.msbt.json", "003_01"): (
        "Tớ ra ngoài đi dạo và thấy có khu đất\n"
        "đang rao bán. Tớ đã có một mảnh đất rồi,\n"
        "nhưng có vẻ giờ có thêm mảnh nữa.{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Ai đó sẽ chuyển đến đây sao?\n"
        "Hy vọng là một người biết làm bánh quy!"
    ),

    # 23: BO FreeA_First02 021
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeA_First02.msbt.json", "021"): (
        "{TAG:0e0028002200040000cd0000}Hôm nay cậu trông thật tuyệt. {TAG:0e000a0002000000}Tớ cũng cảm thấy\n"
        "mình khá là sành điệu đấy. {TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000}Tớ vừa đi ngang qua\n"
        "một cái gương và tự nhủ, {TAG:0e000a0002000000}{TAG:0e0028000700040000cd0000}\"Ồ,\n"
        "chàng trai này ngầu phết!\"{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Sau đó tớ nhận ra chàng trai đó\n"
        "chính là tớ, {TAG:0e006e0005000000}!"
    ),

    # 24: BO FreeC_FurnitureN_Genre 021
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeC_FurnitureN_Genre.msbt.json", "021"): (
        "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}Thực ra tớ có nhiều điểm chung với\n"
        "món {TAG:0e007d00000002000000} của tớ lắm.{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028002900040000cd0000}Cả hai đứa đều có mắt. {TAG:0e000a0001000000}Cả hai đứa đều sống trong\n"
        "ngôi nhà này. {TAG:0e000a0001000000}{TAG:0e0028000700040000cd0000}Và nghe này! {TAG:0e000a0001000000}Cả hai đứa đều\n"
        "đòi ăn khi bị đói.\n"
        "{TAG:0e0028000400040000cd0000}Tớ thấy mình thật may mắn! Cứ như tớ vừa tìm lại được người anh em\n"
        "thất lạc từ lâu của mình vậy, {TAG:0e006e0005000000}!"
    ),

    # 25: BO GEvent_Harvest 002_02
    ("TalkNNpc_USen/B1_Bo/GEvent/BO_GEvent_Harvest.msbt.json", "002_02"): (
        "{TAG:0e0028001a00040000cd0000}{TAG:0e000a0002000000}Tình huống khẩn cấp về đồ ăn! {TAG:0e000a0002000000}{TAG:0e0028000f00040000cd0000}{TAG:0e000000030002000300}Franklin{TAG:0e00000003000200ffff} đang cần\n"
        "nguyên liệu xịn cho bữa tiệc, nhưng\n"
        "tớ chẳng biết ai có chúng cả{TAG:0e006e0000000000}\n"
        "{TAG:0e0028001e00040000cd0000}{TAG:0e000a0002000000}A, nghĩ ra rồi! {TAG:0e000a0002000000}Cậu đi nhờ mọi người đang nấu nướng\n"
        "ở nhà giúp đỡ đi,{TAG:0e000a0001000000} {TAG:0e0028003500040000cd0000}còn tớ sẽ ở lại đây phòng\n"
        "khi {TAG:0e000000030002000300}Franklin{TAG:0e00000003000200ffff} nghĩ ra điều gì đó đột phá!"
    ),

    # 26: BO ApproachA_Emoticons Blushing
    ("TalkNNpc_USen/B1_Bo/Approach/BO_ApproachA_Emoticons.msbt.json", "Blushing"): (
        "Cậu đã sử dụng {TAG:0e000000030002000100}Biểu Cảm{TAG:0e00000003000200ffff} chưa?{TAG:0e000a00000002002800}\n"
        "{TAG:0e0028000600040000cd0000}Hôm nay tớ sẽ dạy cậu một biểu cảm\n"
        "cực hay ho luôn!{TAG:0e00000004000000}Đã bao giờ có ai bảo: \"Hôm nay trên người\n"
        "cậu ít dính vụn thức ăn hơn hẳn đấy!\" nhưng\n"
        "cậu lại quá ngượng ngùng để nói: \"Cảm ơn!\" chưa?{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Đừng lo!{TAG:0e000a00000002002800} {TAG:0e0028000600040000cd0000}Cứ làm thế này này{TAG:0e006e0000000000}{TAG:0e000a0004000000}\n"
        "{TAG:0e0028003200040000cd0000}{TAG:0e000a00000002007800}{TAG:0e000a0004000000}Thấy chưa? Cậu có thể nhận ra tớ {TAG:0e0028002200040000cd0000}rất vui sướng và ngượng ngùng\n"
        "dù tớ chẳng cần nói nửa lời!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Thế nên giờ khi cần, cậu chỉ việc dùng\n"
        "{TAG:0e000000030002000100}Bẽ Lẽn{TAG:0e00000003000200ffff} {TAG:0e0028003200040000cd0000}là mọi người sẽ hiểu ngay\n"
        "cảm xúc của cậu thôi!"
    ),

    # 27: BO ApproachB_NickName 006
    ("TalkNNpc_USen/B1_Bo/Approach/BO_ApproachB_NickName.msbt.json", "006"): (
        "{TAG:0e0028002200040000cd0000}Ồ, này, {TAG:0e006e0003000000}!{TAG:0e00000004000000}Này,{TAG:0e000a0001000000} dạo này tớ nghe mọi người\n"
        "hay gọi cậu là {TAG:0e0028000600040000cd0000}{TAG:0e006e0000000000}{TAG:0e0073000000020000cd} phải không?{TAG:0e00000004000000}{TAG:0e0028000300040000cd0000}Biệt danh đó tuyệt vời thật đấy!{TAG:0e000a0002000000}\n"
        "Tớ cũng gọi cậu như thế có được không?"
    ),

    # 28: BO Conv_FU 005
    ("TalkNNpc_USen/B1_Bo/Conv/BO_Conv_FU.msbt.json", "005"): (
        "{TAG:0e0028002600040000cd0000}Đó là lý do tại sao người ta bảo là món ăn nhìn\n"
        "ngon mắt hả?{TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000} Đẹp thì tốt thật, nhưng tất cả\n"
        "những gì tớ cần là vị phải ngon!{TAG:0e0028000100040002cd0000}"
    ),

    # 29: BO Quest TreasureHunt Begin 104
    ("TalkNNpc_USen/B1_Bo/Quest/BO_Quest_TreasureHunt_Begin.msbt.json", "104"): (
        "{TAG:0e0028000700040000cd0000}Tuyệt quá! Tớ đã mong là cậu sẽ đồng ý!{TAG:0e0028000600040000cd0000}{TAG:0e000a00000002002800}\n"
        "Được rồi, {TAG:0e000a0001000000}chờ tớ một giây nhé.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Tớ sẽ đi giấu món kho báu\n"
        "{TAG:0e000a0002000000}tớ yêu thích nhất ở đâu đó trên đảo!{TAG:0e000a0004000000}\n"
        "{TAG:0e0028000000040000cd0000}{TAG:0e000a0002000000}{TAG:0e0028003600040000cd0000}Cứ đứng ở đây nhé{TAG:0e006e0000000000} Và cấm nhìn trộm đấy!"
    ),

    # 30: BO Facility Cafe 102_05
    ("TalkNNpc_USen/B1_Bo/OneRoom/BO_Facility_Cafe.msbt.json", "102_05"): (
        "{TAG:0e0028002900040000cd0000}Có một người tớ quen rất nghiện\n"
        "cà phê, và họ thấy khó chịu vô cùng\n"
        "mỗi khi tớ nói rằng tớ không thích nó.{TAG:0e00000004000000}Nên khi có họ ở gần, tớ cứ giữ kín trong lòng,\n"
        "chứ ai lại muốn làm kẻ bất lịch sự\n"
        "chê bai thứ mà người khác yêu thích cơ chứ?"
    ),

    # 31: BO Facility Hospital 056_02
    ("TalkNNpc_USen/B1_Bo/OneRoom/BO_FacilityEvent_Hospital.msbt.json", "056_02"): (
        "{TAG:0e0028000700040000cd0000}Tớ vừa nhét một bộ {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}trang phục xác ướp{TAG:0e00000003000200ffff} vào\n"
        "túi của cậu đấy! Giờ cậu có thể dậm chân chạy vòng quanh\n"
        "và gầm lên: \"Grào, ta là xác ướp đây!\"{TAG:0e00000004000000}{TAG:0e0028002400040000cd0000}Nó cũng sẽ giúp cậu cảm thấy khỏe khoắn hơn nữa đấy!"
    ),

    # 32: BO React MoveOut 107
    ("TalkNNpc_USen/B1_Bo/React/BO_React_MoveOut.msbt.json", "107"): (
        "{TAG:0e0028002000040000cd0000}Đồ ăn vặt của tớ đâu?! {TAG:0e000a0002000000}Tớ để đồ ăn vặt ở đâu rồi?!{TAG:0e000a00000002002800}\n"
        "Đó là câu tớ sẽ hét tướng lên nếu như trên người tớ\n"
        "không có sẵn 32 túi snack {TAG:0e000a0002000000}ngay {TAG:0e000a0002000000}lúc này."
    ),

    # 33: BO React First Acquaintance 312_02
    ("TalkNNpc_USen/B1_Bo/React/BO_React_First_Acquaintance.msbt.json", "312_02"): (
        "{TAG:0e0028001b00040000cd0000}Chào bạn, {TAG:0e006e0003000000}!{TAG:0e000a00000002002800}\n"
        "{TAG:0e0028000600040000cd0000}Hôm nọ tớ có ghé chơi {TAG:0e000000030002000100}khu cắm trại{TAG:0e00000003000200ffff}.\n"
        "Tớ là {TAG:0e006e000a000000} đây!{TAG:0e00000004000000}{TAG:0e0028003700040000cd0000}Có người tớ gặp ở đó đã mời tớ chuyển\n"
        "đến đây, thế là{TAG:0e006e0000000000} tớ chuyển luôn!{TAG:0e000a00000002003c00} {TAG:0e0028000600040000cd0000}A ha ha,{TAG:0e000a0002000000}{TAG:0e0028003b00040000cd0000}\n"
        "cậu biết là ai không?{TAG:0e00000004000000}Chính là {TAG:0e0028000700040000cd0000}{TAG:0e000a0001000000}{TAG:0e0073000000020000cd} đấy!{TAG:0e000a00000002002800}\n"
        "{TAG:0e0028001400040000cd0000}Hoàn toàn là tại bạn ấy mà giờ tớ\n"
        "lại ở đây đấy, {TAG:0e006e0006000000}!"
    ),

    # 34: BO React Receive Fireworks 001
    ("TalkNNpc_USen/B1_Bo/React/BO_React_Receive_Fireworks.msbt.json", "001"): (
        "{TAG:0e0028000700040000cd0000}Pháo hoa bắt đầu rồi kìa! {TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000}Cái này\n"
        "rơi ra từ người tớ trước đó, nhưng\n"
        "cậu có thể lấy nó nếu muốn!{TAG:0e00000004000000}{TAG:0e0028001500040000cd0000}Chúc vui vẻ với món quà này nhé, {TAG:0e006e0006000000}!"
    ),

    # 35: BO Force Flea 002
    ("TalkNNpc_USen/B1_Bo/Force/BO_Force_Flea.msbt.json", "002"): (
        "{TAG:0e0028001c00040000cd0000}Ủa?! {TAG:0e000a0002000000}Vừa có một con bọ chét trên người tớ hả?{TAG:0e000a00000002002800}\n"
        "{TAG:0e0028000700040000cd0000}Tuyệt thật! Tớ cứ tưởng ngứa ngáy\n"
        "là do cơ thể tớ đang phát triển chứ!{TAG:0e00000004000000}{TAG:0e0028001500040000cd0000}Cảm ơn cậu đã bắt nó giúp tớ nhé,\n"
        "{TAG:0e006e0006000000}!"
    ),

    # 36: BO Force Flea 003
    ("TalkNNpc_USen/B1_Bo/Force/BO_Force_Flea.msbt.json", "003"): (
        "{TAG:0e0028001c00040000cd0000}Ối! {TAG:0e000a0002000000}Có một con bọ chét nhảy nhót trên người tớ hả?!{TAG:0e000a00000002002800}\n"
        "{TAG:0e0028000600040000cd0000}Cảm ơn cậu đã bắt nó giùm tớ nhé!{TAG:0e00000004000000}{TAG:0e0028001300040000cd0000}Tớ đã tự hỏi sao dạo này mình cứ cảm thấy\n"
        "ngứa ngáy khắp người như thế.{TAG:0e000a0002000000} Giờ thì tớ\n"
        "nhẹ cả người rồi, {TAG:0e006e0006000000}!"
    ),

    # 37: BO Force Flea 004
    ("TalkNNpc_USen/B1_Bo/Force/BO_Force_Flea.msbt.json", "004"): (
        "{TAG:0e0028001c00040000cd0000}Gì cơ?! {TAG:0e000a0002000000}Có bọ chét trên người tớ sao?!{TAG:0e000a00000002002800}\n"
        "{TAG:0e0028002700040000cd0000}Hèn chi dạo này tớ cứ bị ngứa ngáy thế không biết.{TAG:0e00000004000000}{TAG:0e0028000400040000cd0000}Cảm ơn cậu đã bắt nó cho tớ nhé, {TAG:0e006e0003000000}!\n"
        "{TAG:0e0028000700040000cd0000}Cậu đỉnh thật đấy, {TAG:0e006e0006000000}!"
    ),

    # 38: BO Force Flea 005
    ("TalkNNpc_USen/B1_Bo/Force/BO_Force_Flea.msbt.json", "005"): (
        "{TAG:0e0028001c00040000cd0000}Bọ chét á?! {TAG:0e000a0002000000}Trên người tớ có bọ chét sao?!{TAG:0e000a00000002002800}\n"
        "{TAG:0e0028000b00040000cd0000}Hèn gì tớ cứ nhảy tưng tưng cả ngày!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Cảm ơn cậu đã bắt nó giúp tớ nhé,\n"
        "{TAG:0e006e0006000000}!"
    ),

    # 39: BO Spot Camp 501_02
    ("TalkNNpc_USen/B1_Bo/Spot/BO_Spot_Camp.msbt.json", "501_02"): (
        "{TAG:0e0028000e00040000cd0000}Oa oa oa{TAG:0e006e0000000000}{TAG:0e000a0003000000} Cắm trại ở đây vui quá xá,\n"
        "tớ chẳng muốn về nhà tẹo nào!{TAG:0e00000004000000}Nhưng như người ta vẫn bảo, \"Nhà là nơi\n"
        "có đồ ăn của mình.\"{TAG:0e000a0002000000} Tiếc là đồ ăn của tớ\n"
        "lại không ở đây, {TAG:0e006e0006000000}.{TAG:0e0028000100040000cd0000}"
    ),

    # 40: G4_An FreeA_First02 001
    ("TalkNNpc_USen/G4_An/Free/AN_FreeA_First02.msbt.json", "001"): (
        "{TAG:0e0028002200040000cd0000}Chào nhóc, {TAG:0e006e0003000000}.{TAG:0e000a0002000000} Đúng là người chị đang cần tìm\n"
        "đây rồi! {TAG:0e000a0002000000}Hôm nay chị gặp may thật đấy{TAG:0e006e0000000000}{TAG:0e000a0002000000}Ý chị là,\n"
        "hôm nay đúng là ngày may mắn của chị{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028003700040000cd0000} Chị thấy đỏ ghê.{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Vấn đề là, {TAG:0e000a0002000000}nếu cậu đang cảm thấy\n"
        "thiếu vắng món đồ {TAG:0e00320002000000}{TAG:0e007d00000002000000}\n"
        "trong đời mình{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028003600040000cd0000}thì chị có thể giúp đấy!"
    ),

    # 41: G4_An Conv_KO 022
    ("TalkNNpc_USen/G4_An/Conv/AN_Conv_KO.msbt.json", "022"): (
        "{TAG:0e0014000300020000cd}{TAG:0e0028002900040000cd0000}Được rồi, chuyện là thế này.{TAG:0e0028000100040000cd0000}{TAG:0e00000004000000}Hôm nọ tụi này ra khỏi đảo.{TAG:0e000a0002000000}\n"
        "Có đứa nhóc nghe tụi này nói chuyện,{TAG:0e000a0002000000} òa khóc nức nở,{TAG:0e000a0002000000}\n"
        "rồi cắm đầu bỏ chạy.{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Giờ chị bảo chính cái giọng khàn khàn như\n"
        "ông trùm xã hội đen của lão này đã dọa đứa nhóc\n"
        "chạy mất dép,{TAG:0e000a0002000000} nhưng cậu nghĩ sao?{TAG:0e0028000100040000cd0000}"
    ),

    # 42: G4_An Conv_KO 108
    ("TalkNNpc_USen/G4_An/Conv/AN_Conv_KO.msbt.json", "108"): (
        "{TAG:0e0028001c00040000cd0000}{TAG:0e000a0002000000}Tin tức á?!{TAG:0e000a00000002002800} Lạy trời,{TAG:0e000a0002000000} việc quái gì chị\n"
        "phải tự làm khổ mình như thế?{TAG:0e00000004000000}{TAG:0e0028000800040000cd0000}Còn bạn bè á?{TAG:0e000a0002000000} Chị chẳng cần giao du với\n"
        "những kẻ mà chị không buồn nói chuyện nữa.{TAG:0e000a0002000000} Chị bỏ lại họ\n"
        "sau lưng là có lý do cả đấy!{TAG:0e0028000100040000cd0000}"
    ),

    # 43: G4_An Conv_AN 108
    ("TalkNNpc_USen/G4_An/Conv/AN_Conv_AN.msbt.json", "108"): (
        "{TAG:0e0028002900040000cd0000}Chà, như người ta vẫn bảo đấy,{TAG:0e000a0002000000} \"Nếu cậu tìm thấy\n"
        "viên kim cương trong đống rơm đầy kim,\n"
        "ừm{TAG:0e006e0000000000}{TAG:0e000a00000002002800}{TAG:0e0028000700040000cd0000}thì cứ giữ lấy nó!\""
    ),

    # 44: G4_An Quest LostProperty Begin 205
    ("TalkNNpc_USen/G4_An/Quest/AN_Quest_LostProperty_Begin.msbt.json", "205"): (
        "{TAG:0e0028001c00040000cd0000}Này, cậu tốt bụng thật đấy! {TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000}Nhưng đúng thế, như\n"
        "người ta thường nói: một mũi tên trúng hai đích,\n"
        "{TAG:0e000a0002000000}hay đại loại thế."
    ),

    # 45: G4_An Quest Delivery Begin 201
    ("TalkNNpc_USen/G4_An/Quest/AN_Quest_Delivery_Begin.msbt.json", "201"): (
        "{TAG:0e0028003600040000cd0000}{TAG:0e0073000100020000cd} cho chị mượn món này, nên\n"
        "chị cần gửi trả lại cho người ta.\n"
        "{TAG:0e000a00000002002800}{TAG:0e0028000600040000cd0000}Cảm ơn cậu đã nhận giúp chị nhé!"
    ),

    # 46: G4_An WherearenGarden 111_03
    ("TalkNNpc_USen/G4_An/OneRoom/AN_Spot_WherearenGarden.msbt.json", "111_03"): (
        "{TAG:0e0028003700040000cd0000}Chị không biết cậu có để ý không,{TAG:0e000a0002000000} nhưng\n"
        "cậu đã tạo nên một nơi TUYỆT VỜI cho các vị\n"
        "khách đấy, {TAG:0e006e0005000000}.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Những vị khách chị từng đón tiếp đều cực kỳ\n"
        "mê mẩn nơi này!{TAG:0e000a00000002002800} Cậu có thể ghé chơi ở đây\n"
        "bất cứ lúc nào cậu thích.{TAG:0e000a0002000000} {TAG:0e0028002400040000cd0000}Cậu hoàn toàn xứng đáng với điều đó!"
    ),

    # 47: G4_An Restaurant 002_04
    ("TalkNNpc_USen/G4_An/OneRoom/AN_Facility_Restaurant.msbt.json", "002_04"): (
        "{TAG:0e0014000200020006cd}Thật vui khi nghe khách bảo\n"
        "họ sẽ quay lại.{TAG:0e000a00000002002800} Trừ khi mấy người thô lỗ\n"
        "nói câu đó ra.{TAG:0e000a0002000000} Khi đó thì cứ như là{TAG:0e006e0000000000} {TAG:0e0028000f00040000cd0000}Thôi tiêu rồi!"
    ),

    # 48: G4_An WherearenMainField 305_04
    ("TalkNNpc_USen/G4_An/OneRoom/AN_Spot_WherearenMainField.msbt.json", "305_04"): (
        "{TAG:0e0028000d00040000cd0000}{TAG:0e000000030002000400}Không biết trên người mình còn bao nhiêu tiền nhỉ{TAG:0e006e0000000000}{TAG:0e000a0001000000} Chị thực sự\n"
        "muốn mua thật nhiều quà lưu niệm đem về.{TAG:0e00000003000200ffff}"
    ),

    # 49: G4_An React First Stranger 311
    ("TalkNNpc_USen/G4_An/React/AN_React_First_Stranger.msbt.json", "311"): (
        "{TAG:0e0028002500040000cd0000}Chào dân đảo {TAG:0e006e0008000000}.{TAG:0e000a0002000000} Hay là người đảo\n"
        "{TAG:0e006e0008000000} nhỉ?{TAG:0e000a0002000000} Sao cũng được.{TAG:0e000a00000002002800}\n"
        "{TAG:0e0028002400040000cd0000}Xin chào, chị là {TAG:0e006e000a000000}!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Chuyện là thế này: {TAG:0e000a0002000000}Hôm nọ chị có ghé {TAG:0e000000030002000100}khu cắm trại{TAG:0e00000003000200ffff} bên cậu,\n"
        "{TAG:0e000a0002000000}chị nói chuyện với một người, {TAG:0e000a0002000000}họ mời chị chuyển đến,\n"
        "{TAG:0e000a0002000000}thế là chị có mặt ở đây!{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}Nhưng{TAG:0e006e0000000000}{TAG:0e000a0002000000} ai nấy đều ngơ ngác khi chị cố\n"
        "mô tả người mà chị đã nói chuyện cùng.{TAG:0e000a00000002002800} Người đó có một{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028001200040000cd0000} khuôn mặt.\n"
        "{TAG:0e000a0002000000}Ừm, đại khái thế{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Thôi thì,{TAG:0e000a0002000000} hoặc là do chị tự tưởng tượng ra\n"
        "mọi chuyện,{TAG:0e000a0002000000} hoặc họ là một vị ẩn sĩ thú vị nào đó\n"
        "đã chuyển đi mất rồi, {TAG:0e006e0005000000}.{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Dù thế nào thì,{TAG:0e000a0002000000} giờ chị cũng đã ở đây,{TAG:0e000a0002000000} cậu cũng\n"
        "ở đây,{TAG:0e000a0002000000} trông cậu cũng hay ho đấy.{TAG:0e000a00000002002800} {TAG:0e0028000200040000cd0000}Dỡ đồ xong xuôi,\n"
        "tụi mình đi chơi nhé. {TAG:0e000a0002000000}Nghe vui chứ?"
    ),

    # 50: G4_An React First Acquaintance 003
    ("TalkNNpc_USen/G4_An/React/AN_React_First_Acquaintance.msbt.json", "003"): (
        "{TAG:0e0028002200040000cd0000}Này, {TAG:0e006e0003000000}! Lâu lắm không gặp!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Còn nhớ {TAG:0e0028001300040000cd0000}chị không?\n"
        "{TAG:0e006e000a000000} đây mà!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Chị chuyển đến đây ngay sau khi cậu rủ,\n"
        "nhưng chắc hai đứa mình cứ bị lệch giờ nhau hoài nhỉ?{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Chị hỏi thăm quanh đây thì mọi người bảo\n"
        "cậu: \"Ai biết được, đang bận làm gì đó thì phải?\"{TAG:0e000a00000002002800}\n"
        "{TAG:0e0028001400040000cd0000}Thế nên chị đoán thế nào cậu cũng sẽ xuất hiện thôi.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Và đúng thật! Xin chào! {TAG:0e0028000600040000cd0000}Giờ cả hai đứa\n"
        "đều biết nhau ở đâu rồi, rảnh rỗi\n"
        "phải tụ tập đi chơi đấy nhé."
    ),

    # 51: G4_An React First Acquaintance 021
    ("TalkNNpc_USen/G4_An/React/AN_React_First_Acquaintance.msbt.json", "021"): (
        "{TAG:0e0028002200040000cd0000}Này, {TAG:0e006e0003000000}! {TAG:0e0028000200040000cd0000}Chị đây rồi!\n"
        "Vừa chân ướt chân ráo từ đảo {TAG:0e0028001800040000cd0000}{TAG:0e0073000500020000cd} đến!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Chị chuyển tới đây vì có người quen\n"
        "rủ rê nhiệt tình{TAG:0e006e0000000000}{TAG:0e0028001f00040000cd0000}{TAG:0e000a0002000000}nhưng hình như người đó\n"
        "lặn mất tăm rồi.\n"
        "{TAG:0e0028002700040000cd0000}Mà không sao cả. {TAG:0e0028000400040000cd0000}Dù sao thì\n"
        "cậu cũng đang ở đây rồi, {TAG:0e006e0003000000}!"
    ),

    # 52: G4_An Force Flea 002
    ("TalkNNpc_USen/G4_An/Force/AN_Force_Flea.msbt.json", "002"): (
        "{TAG:0e0028001c00040000cd0000}Ối trời, có bọ chét trên người chị à?!{TAG:0e000a00000002002800}{TAG:0e0028001000040000cd0000}\n"
        "Thảo nào cả ngày hôm nay chị cứ thấy\n"
        "ngứa ngáy khó chịu thế không biết!\n"
        "{TAG:0e0028002500040000cd0000}Cảm ơn vì đã bắt nó giúp chị nhé, {TAG:0e006e0003000000}!{TAG:0e000a00000002002800}\n"
        "{TAG:0e0028000200040000cd0000}Chị nợ cậu một lần đấy, {TAG:0e006e0006000000}."
    ),

    # 53: G4_An Force Flea 003
    ("TalkNNpc_USen/G4_An/Force/AN_Force_Flea.msbt.json", "003"): (
        "{TAG:0e0028002000040000cd0000}Hả? {TAG:0e000a0001000000}Có bọ chét trên người chị thật à?{TAG:0e000a00000002002800}{TAG:0e0028000b00040000cd0000}\n"
        "Gớm ghiếc thật đấy! Chị ghét cay ghét đắng\n"
        "mấy cái thứ bám víu ăn bám này.{TAG:0e00000004000000}{TAG:0e0028000400040000cd0000}May mà có cậu bắt nó ra giúp chị, {TAG:0e006e0003000000}!{TAG:0e000a00000002002800}\n"
        "{TAG:0e0028001500040000cd0000}Cảm ơn cậu nhiều nhé, {TAG:0e006e0006000000}!"
    ),

    # 54: G4_An Force Flea 004
    ("TalkNNpc_USen/G4_An/Force/AN_Force_Flea.msbt.json", "004"): (
        "{TAG:0e0028001c00040000cd0000}Gì cơ?! {TAG:0e000a0002000000}Có bọ chét bò trên người chị á?!{TAG:0e000a00000002002800}\n"
        "{TAG:0e0028001300040000cd0000}Trời ơi, kinh khủng quá đi mất!{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Cảm ơn cậu đã tóm gọn nó giùm chị nhé,\n"
        "{TAG:0e006e0003000000}! {TAG:0e0028000200040000cd0000}Cậu vừa cứu vãn một ngày của chị đấy,\n"
        "{TAG:0e006e0006000000}!"
    ),

    # 55: G4_An Force Flea 005
    ("TalkNNpc_USen/G4_An/Force/AN_Force_Flea.msbt.json", "005"): (
        "{TAG:0e0028001c00040000cd0000}Con bọ chét này dám nhảy lên người chị sao?!{TAG:0e000a00000002002800}\n"
        "{TAG:0e0028000c00040000cd0000}Đúng là to gan thật đấy!{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Cảm ơn nhóc đã tóm giúp chị nhé,\n"
        "{TAG:0e006e0003000000}! {TAG:0e0028001500040000cd0000}Cậu đúng là một người bạn tốt,\n"
        "{TAG:0e006e0006000000}!"
    ),

    # 56: G4_An Spot Camp 501_02
    ("TalkNNpc_USen/G4_An/Spot/AN_Spot_Camp.msbt.json", "501_02"): (
        "{TAG:0e0028000e00040000cd0000}Phùuuu{TAG:0e006e0000000000}{TAG:0e000a0003000000} Cắm trại ở đây vui thật đấy,\n"
        "chị chẳng muốn về nhà tẹo nào!{TAG:0e00000004000000}Nhưng đúng như người ta vẫn bảo: \"Nhà là nơi\n"
        "chứa đồ đạc của mình.\"{TAG:0e000a0002000000} Tiếc là đồ của chị\n"
        "không có ở đây, {TAG:0e006e0006000000}.{TAG:0e0028000100040000cd0000}"
    ),

    # 57: B2_Ha FreeA_First02 021
    ("TalkNNpc_USen/B2_Ha/Free/HA_FreeA_First02.msbt.json", "021"): (
        "{TAG:0e0028002200040000cd0000}Trông cậu hôm nay bảnh đấy! {TAG:0e000a0002000000}Tớ cũng cảm thấy\n"
        "thời trang cơ bắp của mình đang lên hương.{TAG:0e000a0002000000}\n"
        "{TAG:0e0028000200040000cd0000}Tớ vừa đi ngang qua cái gương và thốt lên,\n"
        "{TAG:0e000a0002000000}{TAG:0e0028000700040000cd0000}\"Ồ, chàng trai lực lưỡng này chất chơi thật!\"{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Rồi tớ mới nhận ra chàng trai đó\n"
        "chính là tớ, {TAG:0e006e0005000000}!"
    ),

    # 58: B2_Ha FreeA_First01 021
    ("TalkNNpc_USen/B2_Ha/Free/HA_FreeA_First01.msbt.json", "021"): (
        "{TAG:0e0028002200040000cd0000}Trông cậu hôm nay bảnh đấy! {TAG:0e000a0002000000}Tớ cũng cảm thấy\n"
        "thời trang cơ bắp của mình đang lên hương.{TAG:0e000a0002000000}\n"
        "{TAG:0e0028000200040000cd0000}Tớ vừa đi ngang qua cái gương và thốt lên,\n"
        "{TAG:0e000a0002000000}{TAG:0e0028000700040000cd0000}\"Ồ, chàng trai lực lưỡng này chất chơi thật!\"{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Rồi tớ mới nhận ra chàng trai đó\n"
        "chính là tớ, {TAG:0e006e0005000000}!"
    ),

    # 59: B2_Ha FreeA_AlwaysB 001
    ("TalkNNpc_USen/B2_Ha/Free/HA_FreeA_AlwaysB.msbt.json", "001"): (
        "{TAG:0e0028000b00040000cd0000}Tớ đoán là tớ chưa chín chắn lắm đâu,\n"
        "vì mọi người cứ bảo,{TAG:0e000a0002000000}\n"
        "\"Cậu vẫn chưa trưởng thành đâu,\n"
        "{TAG:0e006e000a000000}!\"{TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}Trưởng thành thì có gì hay ho chứ?{TAG:0e000a0002000000}\n"
        "{TAG:0e0028002500040000cd0000}Cứ tập tạ và chạy bộ vui hơn nhiều!"
    ),

    # 60: B2_Ha FreeC_FurnitureP_Genre 999_01
    ("TalkNNpc_USen/B2_Ha/Free/HA_FreeC_FurnitureP_Genre.msbt.json", "999_01"): (
        "{TAG:0e0028000d00040000cd0000}Nhà người khác trông sang chảnh ghê.{TAG:0e000a0003000000}\n"
        "{TAG:0e0028002500040000cd0000}Nhà của cậu cũng thế đấy, {TAG:0e006e0003000000}!{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Nhà tớ thì toàn dụng cụ tập gym thôi,\n"
        "nhưng tớ cực mê không gian đó!"
    ),

    # 61: B2_Ha Force Flea 002
    ("TalkNNpc_USen/B2_Ha/Force/HA_Force_Flea.msbt.json", "002"): (
        "{TAG:0e0028001c00040000cd0000}Vừa có con bọ chét trên người tớ à?{TAG:0e000a00000002002800}{TAG:0e0028003700040000cd0000} Tớ mải mê\n"
        "rèn luyện thể lực quá nên thậm chí\n"
        "chẳng thèm để ý luôn.\n"
        "{TAG:0e0028000000040000cd0000}Hmm{TAG:0e006e0000000000}{TAG:0e0028002000040000cd0000} Có khi tớ nên chịu khó\n"
        "tắm rửa thường xuyên hơn một chút.{TAG:0e000a00000002002800}{TAG:0e0028000700040000cd0000}\n"
        "Cảm ơn cậu nhé, {TAG:0e006e0006000000}!"
    ),

    # 62: B2_Ha Force Flea 003
    ("TalkNNpc_USen/B2_Ha/Force/HA_Force_Flea.msbt.json", "003"): (
        "{TAG:0e0028002000040000cd0000}Có con bọ chét trên người tớ sao?{TAG:0e000a0002000000} Ừ,\n"
        "mùa này tụi nó hoành hành dữ quá.{TAG:0e000a00000002002800} {TAG:0e0028001500040000cd0000}Cảm ơn cậu nhé,\n"
        "{TAG:0e006e0003000000}! {TAG:0e00320003000000}{TAG:0e006e0005000000}!"
    ),

    # 63: B2_Ha Force Flea 004
    ("TalkNNpc_USen/B2_Ha/Force/HA_Force_Flea.msbt.json", "004"): (
        "{TAG:0e0028002000040000cd0000}Ồ, có bọ chét trên người tớ à?{TAG:0e000a0003000000}{TAG:0e0028002700040000cd0000} Mấy nhóc tí hon\n"
        "đó kiên trì thật đấy, ngay cả vào\n"
        "thời điểm này trong năm.{TAG:0e00000004000000}{TAG:0e0028001500040000cd0000}Nó truyền cảm hứng ghê luôn, {TAG:0e006e0005000000}!{TAG:0e000a0002000000}\n"
        "Tớ sẽ phải tập luyện chăm chỉ hơn nữa!"
    ),

    # 64: B2_Ha Force Flea 005
    ("TalkNNpc_USen/B2_Ha/Force/HA_Force_Flea.msbt.json", "005"): (
        "{TAG:0e0028001d00040000cd0000}Ồ{TAG:0e006e0000000000} Vừa có con bọ chét trên người tớ à?{TAG:0e00000004000000}{TAG:0e0028000800040000cd0000}Này!{TAG:0e000a0002000000} Nó định đi quá giang miễn phí sao!{TAG:0e000a0002000000}\n"
        "Không hay ho chút nào, {TAG:0e006e0005000000}!{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Thôi thì, cảm ơn cậu đã giúp tớ tống khứ\n"
        "kẻ ăn bám{TAG:0e006e0000000000} ý tớ là{TAG:0e006e0000000000} con bọ chét ăn bám đó nhé."
    ),

    # 65: B2_Ha HotelGuest 2101_01
    ("TalkNNpc_USen/B2_Ha/HotelGuest/HA_HotelGuest.msbt.json", "2101_01"): (
        "{TAG:0e0028002600040000cd0000}Cậu biết người ta hay bảo câu gì rồi đấy:\n"
        "\"Nhập gia tùy tục\"{TAG:0e006e0000000000}?{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Tớ nghĩ tớ nên ghi nhớ điều đó\n"
        "và nâng cấp gu thời trang thể thao của mình trong lúc\n"
        "ở đây, {TAG:0e006e0006000000}!"
    ),

    # 66: B2_Ha React LookingUp 001_02
    ("TalkNNpc_USen/B2_Ha/React/HA_React_LookingUp.msbt.json", "001_02"): (
        "{TAG:0e0028003a00040000cd0000}Tớ ước có cơ bụng 18 múi!{TAG:0e000a0002000000}\n"
        "Tớ ước có cơ bụng 18 múi!{TAG:0e000a0002000000}\n"
        "Tớ ước có cơ bụng 18 múi!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Tớ nghĩ nếu mình ước đủ nhiều với\n"
        "các ngôi sao băng, sớm muộn gì cũng có\n"
        "một ngôi sao ban cho tớ điều ước đó!"
    ),

    # 67: B2_Ha Spot Gstore 201
    ("TalkNNpc_USen/B2_Ha/Spot/HA_Spot_Gstore.msbt.json", "201"): (
        "{TAG:0e0028000700040000cd0000}Thấy món đồ ưng ý rồi à? Phải rèn sắt\n"
        "khi còn nóng chứ!{TAG:0e000a00000002002800}\n"
        "{TAG:0e0028003200040000cd0000}Tớ{TAG:0e006e0000000000} nghĩ câu thành ngữ người ta hay nói là thế."
    ),

    # 68: B3_Ko FreeC FurnitureN Genre 012
    ("TalkNNpc_USen/B3_Ko/Free/KO_FreeC_FurnitureN_Genre.msbt.json", "012"): (
        "{TAG:0e0014000200020009cd}{TAG:0e001400020002000acd}{TAG:0e0028001f00040000cd0000}Khụ{TAG:0e006e0000000000}{TAG:0e000a0002000000} Chắc cháu sẽ nhận thấy một lớp\n"
        "bụi dày cộp phủ đầy trên món đồ\n"
        "{TAG:0e007d00000002000000} của bác{TAG:0e006e0000000000}\n"
        "{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028003800040000cd0000}Bác cứ lên kế hoạch tập thể dục miết mà chẳng\n"
        "bao giờ tìm ra thời gian cả, {TAG:0e006e0006000000}."
    ),

    # 69: B3_Ko FreeA AlwaysB 015
    ("TalkNNpc_USen/B3_Ko/Free/KO_FreeA_AlwaysB.msbt.json", "015"): (
        "{TAG:0e0028003500040000cd0000}Bác sẽ kể cho cháu nghe về\n"
        "kho báu riêng của BÁC. {TAG:0e000a0002000000}Đó là\n"
        "bộ sưu tập những lá thư!\n"
        "{TAG:0e0028002700040000cd0000}Thời nay người ta chẳng buồn viết thư nữa,\n"
        "điều đó càng làm những bức thư bác giữ trở nên\n"
        "quý giá hơn bao giờ hết.\n"
        "{TAG:0e0028003100040000cd0000}Vài bức đã phai màu và sờn rách cả rồi{TAG:0e006e0000000000}\n"
        "nhưng mà nghĩ lại thì, vài người bạn già thân thiết của bác\n"
        "cũng như vậy cả. {TAG:0e000a0002000000}{TAG:0e0028001400040000cd0000}Khà khà khà!"
    ),

    # 70: B3_Ko FreeD RumorP Favorite 031_101
    ("TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Favorite.msbt.json", "031_101"): (
        "{TAG:0e0028000d00040000cd0000}Nếu bác mà lập danh sách top 10 món\n"
        "{TAG:0e008c000b00020000cd},{TAG:0e000a0002000000} thì phần lớn {TAG:0e0028002500040000cd0000}những thứ bác thích nhất\n"
        "sẽ là {TAG:0e008c000d00020000cd}{TAG:0e000a0001000000}{TAG:0e006e0000000000}\n"
        "{TAG:0e0028003600040000cd0000}Cháu với bác hợp ý nhau thật đấy,{TAG:0e000a0002000000} {TAG:0e006e0005000000}!"
    ),

    # 71: B3_Ko FreeB ItemP 014
    ("TalkNNpc_USen/B3_Ko/Free/KO_FreeB_ItemP.msbt.json", "014"): (
        "{TAG:0e0028002700040000cd0000}Đừng hòng qua mắt được bác đấy nhé,\n"
        "nhóc con.{TAG:0e000a00000002002800} {TAG:0e0028000600040000cd0000}Cái ống pháo giấy tiệc tùng cháu đang cầm\n"
        "chỉ có thể nói lên một điều{TAG:0e000a0001000000}{TAG:0e006e0000000000}\n"
        "{TAG:0e0028000200040000cd0000}Đang có ai đó tổ chức tiệc tùng\n"
        "ở đâu đó trên đảo!{TAG:0e000a00000002002800} {TAG:0e0028001400040000cd0000}Khà khà khà!{TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}Mau khai ra,{TAG:0e000a0001000000} là ai thế?{TAG:0e000a0002000000} Và chuyện vui\n"
        "đang diễn ra ở đâu hở?{TAG:0e000a00000002002800} {TAG:0e0028003600040000cd0000}Nói đi nào.{TAG:0e000a0002000000} Cháu có thể chia sẻ\n"
        "với người bạn già này mà,{TAG:0e000a0001000000} {TAG:0e006e000a000000}!"
    ),

    # 72: B3_Ko Quest Delivery Begin 001
    ("TalkNNpc_USen/B3_Ko/Quest/KO_Quest_Delivery_Begin.msbt.json", "001"): (
        "{TAG:0e0028000b00040000cd0000}Bác có một thứ cần gửi trả lại cho\n"
        "{TAG:0e0073000100020000cd}.{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Người ta cho bác mượn món đồ này từ đời nào rồi,{TAG:0e000a0001000000}\n"
        "mà bác cứ quên bẵng đi mất.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Cháu có thể giúp một ông lão chuyển món này\n"
        "đến tận tay người ta được không?"
    ),

    # 73: B3_Ko Force Flea 002
    ("TalkNNpc_USen/B3_Ko/Force/KO_Force_Flea.msbt.json", "002"): (
        "{TAG:0e0028001c00040000cd0000}Gì cơ?! {TAG:0e000a0002000000}Có con bọ chét trên người bác sao?!{TAG:0e000a00000002002800}\n"
        "{TAG:0e0028000b00040000cd0000}Lũ nhóc ranh mãnh không biết kính lão đắc thọ!{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Cảm ơn cháu đã tóm nó ra giúp bác nhé,\n"
        "{TAG:0e006e0003000000}! {TAG:0e0028000200040000cd0000}Bác nợ cháu một lần đấy,\n"
        "{TAG:0e006e0006000000}!"
    ),

    # 74: B4_Zk Force Flea 002
    ("TalkNNpc_USen/B4_Zk/Force/ZK_Force_Flea.msbt.json", "002"): (
        "{TAG:0e0028001c00040000cd0000}Hả?! {TAG:0e000a0002000000}Có bọ chét trên người tôi sao?!{TAG:0e000a00000002002800}\n"
        "{TAG:0e0028001100040000cd0000}Ôi không thể nào! Thật là tổn hại hình tượng quý ông phong nhã!{TAG:0e00000004000000}{TAG:0e0028000400040000cd0000}Cảm ơn cậu đã cứu nguy cho tôi kịp thời nhé,\n"
        "{TAG:0e006e0003000000}! {TAG:0e0028001500040000cd0000}Cậu tuyệt vời lắm, {TAG:0e006e0006000000}!"
    ),

    # 75: G3_Ot Conv OT 108
    ("TalkNNpc_USen/G3_Ot/Conv/OT_Conv_OT.msbt.json", "108"): (
        "{TAG:0e0028002900040000cd0000}Chà, như người ta vẫn thường nói đấy, {TAG:0e000a0002000000}\"Nếu bạn tình cờ tìm thấy một\n"
        "viên kim cương lấp lánh trong đống rơm khô,\n"
        "thì ừm{TAG:0e006e0000000000}{TAG:0e000a00000002002800}{TAG:0e0028000700040000cd0000}hãy giữ chặt lấy nó!\""
    ),

    # 76: G3_Ot Spot Camp 501_02
    ("TalkNNpc_USen/G3_Ot/Spot/OT_Spot_Camp.msbt.json", "501_02"): (
        "{TAG:0e0028000e00040000cd0000}Ôi trời{TAG:0e006e0000000000}{TAG:0e000a0003000000} Cắm trại ở đây thật sự quá thú vị,\n"
        "tôi chẳng muốn quay về nhà chút nào!{TAG:0e00000004000000}Nhưng đúng như người ta vẫn bảo, \"Nhà là nơi\n"
        "chứa những món đồ quý giá của mình.\"{TAG:0e000a0002000000} Thật tiếc là đồ của tôi\n"
        "lại không có ở đây, {TAG:0e006e0006000000}.{TAG:0e0028000100040000cd0000}"
    ),

    # 77: G2_Ge FreeA First01 021
    ("TalkNNpc_USen/G2_Ge/Free/GE_FreeA_First01.msbt.json", "021"): (
        "{TAG:0e0028002200040000cd0000}Cậu trông tuyệt cú mèo luôn! {TAG:0e000a0002000000}Hôm nay tớ cũng cảm thấy\n"
        "mình cực kỳ sành điệu và tỏa sáng! {TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000}Tớ vừa đi lướt qua\n"
        "tấm gương và phải hét lên, {TAG:0e000a0002000000}{TAG:0e0028000700040000cd0000}\"Ôi chao,\n"
        "cô nàng ngôi sao này đỉnh của chóp!\"{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Xong rồi tớ mới chợt nhận ra cô nàng đó\n"
        "chính là tớ, {TAG:0e006e0005000000}!"
    ),

    # 78: G2_Ge FreeA First02 021
    ("TalkNNpc_USen/G2_Ge/Free/GE_FreeA_First02.msbt.json", "021"): (
        "{TAG:0e0028002200040000cd0000}Cậu trông tuyệt cú mèo luôn! {TAG:0e000a0002000000}Hôm nay tớ cũng cảm thấy\n"
        "mình cực kỳ sành điệu và tỏa sáng! {TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000}Tớ vừa đi lướt qua\n"
        "tấm gương và phải hét lên, {TAG:0e000a0002000000}{TAG:0e0028000700040000cd0000}\"Ồ,\n"
        "cô nàng ngôi sao này đỉnh của chóp!\"{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Xong rồi tớ mới chợt nhận ra cô nàng đó\n"
        "chính là tớ, {TAG:0e006e0005000000}!"
    ),

    # 79: G2_Ge FreeA AlwaysB 001
    ("TalkNNpc_USen/G2_Ge/Free/GE_FreeA_AlwaysB.msbt.json", "001"): (
        "{TAG:0e0028000b00040000cd0000}Tớ đoán là tớ chưa chín chắn lắm đâu,\n"
        "vì mọi người cứ hay bảo tớ,{TAG:0e000a0002000000}\n"
        "\"Cậu vẫn trẻ con lắm đấy,\n"
        "{TAG:0e006e000a000000}!\"{TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}Chín chắn để làm gì cơ chứ?{TAG:0e000a0002000000}\n"
        "{TAG:0e0028002500040000cd0000}Trẻ trung, năng động và tỏa sáng như idol mới vui chứ bộ!"
    ),

    # 80: G2_Ge FreeC FurnitureP Genre 999_01
    ("TalkNNpc_USen/G2_Ge/Free/GE_FreeC_FurnitureP_Genre.msbt.json", "999_01"): (
        "{TAG:0e0028000d00040000cd0000}Nhà người khác trông lung linh sang trọng ghê.{TAG:0e000a0003000000}\n"
        "{TAG:0e0028002500040000cd0000}Nhà của cậu cũng lộng lẫy hệt như vậy đấy, {TAG:0e006e0003000000}!{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Nhà tớ thì có hơi bừa bộn một tẹo,\n"
        "nhưng tớ thích thế. Không gian của riêng idol mà lị!"
    ),

    # 81: G2_Ge FreeD RumorN2 003_01
    ("TalkNNpc_USen/G2_Ge/Free/GE_FreeD_RumorN2.msbt.json", "003_01"): (
        "Tớ vừa đi dạo quanh thì thấy có khu đất\n"
        "đang rao bán. Tớ đã có mảnh đất của riêng mình rồi,\n"
        "nhưng hình như giờ có thêm mảnh đất mới nữa.{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Liệu có ai đó sắp dọn đến đây không ta?\n"
        "Mong là một người hâm mộ cuồng nhiệt của tớ!"
    ),

    # 82: G2_Ge FreeA ClothesP 204
    ("TalkNNpc_USen/G2_Ge/Free/GE_FreeA_ClothesP.msbt.json", "204"): (
        "{TAG:0e0028002000040000cd0000}Bộ trang phục cậu đang diện{TAG:0e006e0000000000}{TAG:0e000a0002000000} {TAG:0e0028001600040000cd0000}làm tớ\n"
        "nhớ đến bộ {TAG:0e00320002000000}{TAG:0e007d00000002000000} của tớ ghê!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Ý tớ là, chúng không giống hệt nhau đâu,{TAG:0e000a0001000000}\n"
        "nhưng đều mang phong cách cực thời thượng, đúng không?\n"
        "{TAG:0e0028000700040000cd0000}Cứ như chị em sinh đôi về gu thời trang ấy, {TAG:0e006e0005000000}!"
    ),

    # 83: G2_Ge FreeB ItemP 014
    ("TalkNNpc_USen/G2_Ge/Free/GE_FreeB_ItemP.msbt.json", "014"): (
        "{TAG:0e0028002000040000cd0000}Oa, cái ống pháo giấy tiệc tùng của cậu xịn xò ghê!{TAG:0e000a00000002002800}\n"
        "{TAG:0e0028000200040000cd0000}Chắc chắn là đang có một bữa tiệc bùng nổ\n"
        "ở đâu đó trên hòn đảo này rồi!{TAG:0e000a00000002002800} {TAG:0e0028000700040000cd0000}Mau nói cho tớ biết đi,{TAG:0e000a0001000000}\n"
        "ai đang tổ chức tiệc thế?{TAG:0e000a0002000000} Và diễn ra ở đâu vậy?{TAG:0e000a00000002002800}\n"
        "{TAG:0e0028001500040000cd0000}Nói cho tớ biết với nào, {TAG:0e006e000a000000} sẵn sàng quẩy hết mình rồi đây!"
    ),

    # 84: G2_Ge FreeC FurnitureN Genre 021
    ("TalkNNpc_USen/G2_Ge/Free/GE_FreeC_FurnitureN_Genre.msbt.json", "021"): (
        "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}Thực ra tớ có siêu nhiều điểm chung với\n"
        "món {TAG:0e007d00000002000000} của tớ đấy.{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028002900040000cd0000}Cả hai đứa đều tỏa sáng. {TAG:0e000a0001000000}Cả hai đứa đều ngụ tại\n"
        "căn nhà lung linh này. {TAG:0e000a0001000000}{TAG:0e0028000700040000cd0000}Và nghe này! {TAG:0e000a0001000000}Cả hai đứa đều\n"
        "thích được chú ý và khen ngợi nữa chứ.\n"
        "{TAG:0e0028000400040000cd0000}Tớ thấy mình may mắn ghê! Cứ như tớ vừa tìm lại được người chị em\n"
        "thất lạc từ lâu vậy, {TAG:0e006e0005000000}!"
    ),

    # 85: G2_Ge Conv KO 022
    ("TalkNNpc_USen/G2_Ge/Conv/GE_Conv_KO.msbt.json", "022"): (
        "{TAG:0e0014000300020000cd}{TAG:0e0028002900040000cd0000}Được rồi, chuyện là thế này nè.{TAG:0e0028000100040000cd0000}{TAG:0e00000004000000}Hôm nọ tụi này có đi ra khỏi đảo.{TAG:0e000a0002000000}\n"
        "Có một em bé nghe thấy tụi này nói chuyện,{TAG:0e000a0002000000} tự nhiên òa khóc nức nở,{TAG:0e000a0002000000}\n"
        "rồi cắm đầu chạy mất tiêu.{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Tớ nghĩ chắc chắn là tại cái giọng gắt gỏng như\n"
        "ông trùm của bác này đã dọa đứa nhỏ\n"
        "sợ chết khiếp,{TAG:0e000a0002000000} cậu thấy đúng không nè?{TAG:0e0028000100040000cd0000}"
    ),

    # 86: G2_Ge Conv GE 108
    ("TalkNNpc_USen/G2_Ge/Conv/GE_Conv_GE.msbt.json", "108"): (
        "{TAG:0e0028002900040000cd0000}Đúng rồi, như người ta vẫn bảo đấy,{TAG:0e000a0002000000} \"Nếu cậu tìm thấy một\n"
        "viên kim cương lấp lánh trong đống rơm khô,\n"
        "thì ừm{TAG:0e006e0000000000}{TAG:0e000a00000002002800}{TAG:0e0028000700040000cd0000}nhớ giữ chặt lấy nó nhé!\""
    ),

    # 87: G2_Ge Conv AN 008
    ("TalkNNpc_USen/G2_Ge/Conv/GE_Conv_AN.msbt.json", "008"): (
        "{TAG:0e0028000b00040000cd0000}Đúng thế thật! {TAG:0e000a0002000000}Tớ cá là mọi người xung quanh\n"
        "cũng thích ngắm những bộ đồ thời trang sành điệu này\n"
        "y như chúng mình vậy!{TAG:0e0028000100040000cd0000}"
    ),

    # 88: G2_Ge Conv AN 119
    ("TalkNNpc_USen/G2_Ge/Conv/GE_Conv_AN.msbt.json", "119"): (
        "{TAG:0e0028002600040000cd0000}Ủa, không phải người ta vẫn bảo,\n"
        "\"Vắng mặt làm cho trái tim thêm nhớ nhung\" sao?{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Nếu ai đó không có mặt ở đây,{TAG:0e000a0001000000} chắc chắn họ\n"
        "sẽ nhớ mình nhiều lắm đó!{TAG:0e0028000100040000cd0000}"
    ),

    # 89: G2_Ge Quest CatchFishInsect Begin 105
    ("TalkNNpc_USen/G2_Ge/Quest/GE_Quest_CatchFishInsect_Begin.msbt.json", "105"): (
        "{TAG:0e0028002000040000cd0000}Thật á?! {TAG:0e0028001500040000cd0000}Cậu đúng là tay săn bọ cừ khôi nhất của tớ rồi!"
    ),

    # 90: G2_Ge Select General 100
    ("TalkNNpc_USen/G2_Ge/Select/GE_Select_General.msbt.json", "100"): (
        "{TAG:0e0028001c00040000cd0000}{TAG:0e00320003000000}{TAG:0e00320002000000}{TAG:0e007d00000002000000} á?! {TAG:0e000a0003000000}{TAG:0e0028000700040000cd0000}Cái đó y chang như món tớ đang mặc trên người ngay BÂY GIỜ luôn!"
    ),

    # 91: G2_Ge Force Flea 002
    ("TalkNNpc_USen/G2_Ge/Force/GE_Force_Flea.msbt.json", "002"): (
        "{TAG:0e0028001d00040000cd0000}Cậu nói thật đấy hả?! {TAG:0e000a0003000000}Tớ vừa bị dính bọ chét á?! {TAG:0e00000004000000}{TAG:0e0028000f00040000cd0000}KINH KHỦNG QUÁ ĐI MẤT! {TAG:0e00000004000000}{TAG:0e0028001300040000cd0000}Nếu cậu không bắt nó ra khỏi người tớ, {TAG:0e000a0002000000}thì sự nghiệp ngôi sao nhạc pop tương lai của tớ đã tiêu tùng trước khi tớ kịp bắt đầu luyện tập rồi! {TAG:0e00000004000000}{TAG:0e0028000400040000cd0000}{TAG:0e000a0002000000}Cậu đã cứu nguy ngoạn mục cho ngày hôm nay—VÀ cho cả địa vị ngôi sao của tớ nữa—{TAG:0e006e0003000000}! {TAG:0e000a0002000000}{TAG:0e0028001500040000cd0000}{TAG:0e000a0002000000}Cảm ơn cậu RẤT NHIỀU {TAG:0e000a0002000000}!"
    ),

    # 92: G2_Ge Force Flea 003
    ("TalkNNpc_USen/G2_Ge/Force/GE_Force_Flea.msbt.json", "003"): (
        "{TAG:0e0028001d00040000cd0000}CÁI GÌ CƠ? {TAG:0e000a0003000000}Có bọ chét trên người tớ sao?! {TAG:0e0028001100040000cd0000}{TAG:0e000a0002000000}Chẳng có nữ ca sĩ sắp thành danh nào lại muốn bị mang tiếng là có bọ chét cả! {TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Nhưng việc cậu bắt nó giúp tớ thật là ngầu hết nấc luôn đó, {TAG:0e006e0003000000}! {TAG:0e000a00000002002800}{TAG:0e0028000700040000cd0000}Cảm ơn nhiều nghen, {TAG:0e006e0006000000}!"
    ),

    # 93: G2_Ge HotelGuest 551_03
    ("TalkNNpc_USen/G2_Ge/HotelGuest/GE_HotelGuest.msbt.json", "551_03"): (
        "{TAG:0e00000004000000}{TAG:0e0028001e00040000cd0000}Ôi! {TAG:0e000a0002000000}Trên người tớ không có lấy một viên kẹo {TAG:0e00320000000400000403cd}nào cả, {TAG:0e000a0001000000}nên tớ HOÀN TOÀN CÓ THỂ đi nói chuyện với các cư dân trên đảo và để họ chơi khăm một vố cho vui, {TAG:0e000a0001000000}nhưng {TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000f00040000cd0000}KHÔNG! {TAG:0e000a0002000000}Tớ không muốn đâu!"
    ),

    # 94: G2_Ge HotelGuest 581_01
    ("TalkNNpc_USen/G2_Ge/HotelGuest/GE_HotelGuest.msbt.json", "581_01"): (
        "Được đón năm mới ở một nơi xa xôi thế này đúng là một trải nghiệm hiếm có đối với tớ. {TAG:0e000a0002000000}Tim tớ đang đập rộn ràng nè! {TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Qua giao thừa, {TAG:0e000a0001000000}cậu có nghĩ tớ nên chạy lăng xăng quanh đây rồi hét tướng lên: \"CHÚC MỪNG NĂM MỚI!\" với tất cả mọi người mà tớ nhìn thấy không?{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Sao cơ? {TAG:0e000a0002000000}Đó {TAG:0e000a0001000000}giống như {TAG:0e000a0001000000}truyền thống mà. {TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000}Dù sao thì năm mới cũng phải lan tỏa nguồn năng lượng tích cực này chứ!"
    ),

    # 95: G2_Ge React Watching Fish 012
    ("TalkNNpc_USen/G2_Ge/React/GE_React_Watching_Fish.msbt.json", "012"): (
        "{TAG:0e0028000200040000cd0000}Mấy cái chấm bi trên mình {TAG:0e00320000000400000103cd}cá mập voi trông \"hip\" dã man luôn! {TAG:0e000a00000002002800}{TAG:0e0028002900040000cd0000}\"Hip\" là từ thời xưa người ta hay dùng trước khi có chữ \"cháy hết mình\" đấy nhé!{TAG:0e00000004000000}BÙM! {TAG:0e0028001800040000cd0000}Một bài học lịch sử xịn xò chưa!"
    ),

    # 96: G2_Ge React First Acquaintance 003
    ("TalkNNpc_USen/G2_Ge/React/GE_React_First_Acquaintance.msbt.json", "003"): (
        "{TAG:0e0028002200040000cd0000}Này, {TAG:0e006e0003000000}! Lâu lắm không gặp! {TAG:0e0028000000040000cd0000}Còn nhớ {TAG:0e0028001300040000cd0000}tớ không?\n"
        "Là {TAG:0e006e000a000000} đây mà!\n"
        "{TAG:0e0028000d00040000cd0000}Tớ chuyển đến đây ngay sau khi cậu mời tớ, nhưng chắc hai đứa mình cứ bị trượt mất nhau nhỉ?{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Tớ hỏi thăm quanh đây thì mọi người bảo cậu: \"Chịu, đang bận làm gì đó thì phải?\" {TAG:0e000a0002000000}{TAG:0e0028001400040000cd0000}Nên tớ đoán thế nào cậu cũng sẽ xuất hiện thôi.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Và tớ đoán đúng phóc luôn! Xin chào! {TAG:0e0028001500040000cd0000}Giờ cả hai đứa đều biết đối phương ở đâu rồi, tụi mình phải đi chơi cùng nhau nhiều hơn nhé."
    ),

    # 97: G2_Ge React First Acquaintance 021
    ("TalkNNpc_USen/G2_Ge/React/GE_React_First_Acquaintance.msbt.json", "021"): (
        "{TAG:0e0028002200040000cd0000}Này, {TAG:0e006e0003000000}! {TAG:0e0028000200040000cd0000}Tớ có mặt rồi đây!\n"
        "Vừa từ đảo {TAG:0e0028001800040000cd0000}{TAG:0e0073000500020000cd} tới luôn!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Tớ chuyển đến đây vì có người quen rủ rê nhiệt tình{TAG:0e006e0000000000}{TAG:0e0028001f00040000cd0000}{TAG:0e000a0002000000}nhưng hình như người đó lại cho tớ leo cây rồi.\n"
        "{TAG:0e0028002700040000cd0000}Nhưng mà chẳng hề gì đâu. {TAG:0e0028000400040000cd0000}Dù sao thì cậu cũng đang ở đây rồi, {TAG:0e006e0003000000}!"
    ),

    # 98: G2_Ge Spot Camp 501_02
    ("TalkNNpc_USen/G2_Ge/Spot/GE_Spot_Camp.msbt.json", "501_02"): (
        "{TAG:0e0028000e00040000cd0000}Oa oa oa{TAG:0e006e0000000000}{TAG:0e000a0003000000} Cắm trại ở đây vui ngất ngây,\n"
        "tớ chẳng muốn về nhà chút nào đâu!{TAG:0e00000004000000}Nhưng như người ta vẫn bảo đấy: \"Nhà là nơi\n"
        "chứa đồ đạc của mình.\"{TAG:0e000a0002000000} Tiếc là đồ của tớ\n"
        "lại chẳng có ở đây, {TAG:0e006e0006000000}.{TAG:0e0028000100040000cd0000}"
    ),

    # Dodo Airlines Wherearen Garden
    ("TalkSNpc_USen/dod/SP_dod_Spot_WherearenGarden.msbt.json", "003_03"): (
        "{TAG:0e0028000d00040000cd0000}Ừm{TAG:0e006e0000000000} không phải tôi muốn xen vào chuyện của cậu đâu,\n"
        "nhưng{TAG:0e006e0000000000} cậu có thấy trong đó\n"
        "hơi nhiều đồ quá không?{TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}Cậu có thể giảm bớt những thứ mà bên pháp chế\n"
        "gọi là \"chướng ngại vật bề mặt di chuyển\" được không?{TAG:0e0028002900040000cd0000}\n"
        "Nói nôm na thì đó là đống bừa bộn đối với cả tôi và cậu đấy."
    ),

    # Mol Cafe Amiibo
    ("TalkSNpc_USen/ForCafe/Amiibo/SP_CafeAmiibo_mol.msbt.json", "101_03"): (
        "{TAG:0e0028001200040000cd0000}Tôi có một người anh trai làm việc\n"
        "cùng tôi.{TAG:0e000a0002000000} Tôi rất quý anh ấy,{TAG:0e000a0001000000} nhưng anh ấy cứ lải nhải\n"
        "và lải nhải suốt cả ngày trời{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Tôi thích lẻn ra ngoài những lúc anh ấy không\n"
        "để ý để đi kiếm chút đồ ăn vặt.{TAG:0e000a0002000000}\n"
        "{TAG:0e0028002500040000cd0000}Phải nói thật với cậu, không gian yên tĩnh này dễ chịu vô cùng!"
    ),
}

def apply_fixes():
    total_applied = 0
    errors = []

    for (rel_path, label), new_dst in FIXES.items():
        full_path = os.path.join(BASE_DIR, rel_path)
        if not os.path.exists(full_path):
            errors.append(f"File not found: {rel_path}")
            continue

        with open(full_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        found = False
        for entry in data.get("entries", []):
            if entry["label"] == label:
                found = True
                src = entry.get("src", "")
                old_dst = entry.get("dst", "")

                # Verify tag identity
                src_tags = re.findall(r'\{TAG:[^}]+\}', src)
                new_tags = re.findall(r'\{TAG:[^}]+\}', new_dst)

                if src_tags != new_tags:
                    errors.append(f"Tag mismatch in {rel_path} [{label}]:\n  SRC: {src_tags}\n  NEW: {new_tags}")
                    break

                entry["dst"] = new_dst
                total_applied += 1
                break

        if not found:
            errors.append(f"Label {label} not found in {rel_path}")
        else:
            with open(full_path, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"Purge completed: {total_applied} strings updated.")
    if errors:
        print(f"ERRORS ({len(errors)}):")
        for err in errors:
            print("  ", err)
    else:
        print("ALL TAGS VERIFIED 100% IDENTICAL.")

if __name__ == "__main__":
    apply_fixes()
