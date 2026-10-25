#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
clean_tom_nook_master.py
Systematically rewrites inverted/mangled dialogue entries in TalkSNpc_USen/rco
and PublicAnnouncement/SP_PublicAnnouncement_00_Rco.
Preserves all {TAG:...} tokens exactly and ensures authentic Tom Nook persona:
- Self: 'tôi' / 'chúng tôi' (Nook Inc.)
- Player: 'cậu'
- Clean idioms, no MT artifacts, no inverted pronouns.
"""

import os
import json
import re

BASE_DIR = '/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/translated'

def extract_tags(text):
    return re.findall(r'\{TAG:[^}]+\}', text)

# Dict of (file, label) -> replacement dst string
REWRITES = {
    # SP_rco_00_Common
    ('SP_rco_00_Common.msbt.json', '005'): (
        "{TAG:0e0028003700040000cd0000}À{TAG:0e006e0000000000} Quy định của Nook Inc. là thu phí tùy biến "
        "ngay từ đầu giao dịch.{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}Có vẻ như cậu không mang "
        "đủ Bells trong người rồi, nên{TAG:0e000a00000002002800}{TAG:0e0028000200040000cd0000} khi nào có đủ "
        "thì hãy quay lại nhé!"
    ),
    ('SP_rco_00_Common.msbt.json', '013'): (
        "{TAG:0e0028000700040000cd0000}À, cậu muốn dời nhà đi nơi khác à?{TAG:0e00000004000000}"
        "{TAG:0e0028000000040000cd0000}Khi cậu chọn được vị trí mới, {TAG:0e000a0001000000}"
        "{TAG:0e0028000200040000cd0000}tôi sẽ cho chuyển nhà đến đó vào sáng hôm sau.{TAG:0e00000004000000}"
        "{TAG:0e0028000000040000cd0000}Chi phí trọn gói là {TAG:0e000000030002000100}8.000 Bells{TAG:0e00000003000200ffff}."
        "{TAG:0e000a0002000000}\n{TAG:0e0028002600040000cd0000}Cậu đã sẵn sàng bắt đầu chưa?"
    ),
    ('SP_rco_00_Common.msbt.json', '209_02'): (
        "{TAG:0e0028000000040000cd0000}Chờ tôi một chút nhé, hm...{TAG:0e006e0000000000}"
    ),
    ('SP_rco_00_Common.msbt.json', '216'): (
        "{TAG:0e0028001a00040000cd0000}Ồ! Cậu có hứng thú{TAG:0e0028002600040000cd0000} sở hữu một "
        "tầng hầm cho riêng mình không?{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Cậu từng trải qua cảm giác "
        "choáng váng vì giá cả rồi nên tôi tin cậu sẽ chuẩn bị tâm lý được,{TAG:0e000a0002000000}"
        "{TAG:0e0028000500040000cd0000} nhưng lần này tốn kém lắm đấy.{TAG:0e00000004000000}"
        "{TAG:0e0028000000040000cd0000}Tính tổng cộng tất cả, chúng ta sẽ cần khoản tiền là "
        "{TAG:0e000000030002000100}2.498.000 Bells{TAG:0e00000003000200ffff}.{TAG:0e000a0002000000}"
        "{TAG:0e0028002600040000cd0000} Cậu vẫn muốn làm chứ?"
    ),
    ('SP_rco_00_Common.msbt.json', '261'): (
        "{TAG:0e0028000200040000cd0000}Hm, tôi nghĩ công trình mà cậu yêu cầu{TAG:0e000a0002000000} "
        "sắp hoàn thành rồi đấy.{TAG:0e000a0004000000}\n{TAG:0e0028002200040000cd0000}Vâng, vâng! "
        "{TAG:0e000a0002000000}Tôi biết là cậu đang rất hào hứng mà!"
    ),
    ('SP_rco_00_Common.msbt.json', '1101_03'): (
        "{TAG:0e0028003600040000cd0000}Bây giờ, tôi hình dung là{TAG:0e000a0001000000} khi nhà rộng hơn,"
        "{TAG:0e000a0001000000} cậu đã cất kha khá đồ vào kho chứa rồi, đúng không?{TAG:0e00000004000000}"
        "{TAG:0e0028003700040000cd0000}Thế nhưng, thoắt một cái,{TAG:0e000a0002000000} kho của cậu lại đầy ắp!"
        "{TAG:0e000a0001000000} Lúc đó chiếc ghế sofa cũ biết để vào đâu đây?{TAG:0e000a0002000000} "
        "{TAG:0e0028000d00040000cd0000}Biết để đâu bây giờ...{TAG:0e006e0000000000}{TAG:0e00000004000000}"
        "{TAG:0e0028000000040000cd0000}Đó chính là vấn đề mà việc nâng cấp mở rộng kho chứa hướng tới."
        "{TAG:0e000a0002000000} Vì vậy,{TAG:0e000a0001000000} {TAG:0e0028002200040000cd0000}cứ suy nghĩ kỹ nhé, "
        "rồi cho tôi biết nếu cậu muốn tìm hiểu thêm!"
    ),
    ('SP_rco_00_Common.msbt.json', '1313'): (
        "{TAG:0e0028000600040000cd0000}Cậu đã sẵn sàng mở rộng kho chứa tại nhà thêm một lần nữa chưa?{TAG:0e000a0002000000} "
        "Vâng, vâng!{TAG:0e000a0001000000} Dĩ nhiên rồi.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}"
        "Vẫn phải nhắc lại điều này:{TAG:0e000a0002000000} kho càng rộng thì thi công càng phức tạp"
        "{TAG:0e006e0000000000}{TAG:0e0028002500040000cd0000} và chi phí cũng càng cao.{TAG:0e00000004000000}"
        "Giống như lần trước, {TAG:0e0028002900040000cd0000}cậu không thể vay nợ để trả khoản phí này,{TAG:0e000a0002000000} "
        "nên cậu sẽ cần thanh toán trước {TAG:0e000000030002000100}{TAG:0e005a00170002000000} {TAG:0e00000003000200ffff}."
        "{TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}Cậu có muốn thanh toán {TAG:0e000000030002000100}"
        "{TAG:0e005a00170002000000}\n{TAG:0e00000003000200ffff}ngay bây giờ và bắt đầu đợt nâng cấp kho mới nhất không?"
    ),

    # SP_rco_01_StartingMaingame
    ('SP_rco_01_StartingMaingame.msbt.json', '013'): (
        "{TAG:0e0028002500040000cd0000}Bây giờ, xin phép cậu, tôi phải quay lại xử lý một vài công việc khác."
        "{TAG:0e00000004000000}{TAG:0e0028000300040000cd0000}Nhưng cho tôi nhiệt liệt chúc mừng cậu một lần nữa "
        "khi vừa đặt chân tới đảo.{TAG:0e00000004000000}{TAG:0e0028002200040000cd0000}Tôi vô cùng vui mừng khi có cậu "
        "là cư dân của {TAG:0e006e0008000000} và là khách hàng của Nook Inc.!"
    ),
    ('SP_rco_01_StartingMaingame.msbt.json', '1003'): (
        "{TAG:0e0028003400040000cd0000}Tôi mong là cậu không phiền, {TAG:0e000a0001000000}nhưng tôi thấy có một "
        "chiếc thùng ghi 'Túi đồ'{TAG:0e000a0001000000} nên đã mạn phép mang nó theo.{TAG:0e00000004000000}"
        "{TAG:0e0028000600040000cd0000}Đây là {TAG:0e000000030002000100}toàn bộ những món đồ có trong túi của cậu"
        "{TAG:0e00000003000200ffff} trước khi chuyển đến đây.{TAG:0e000a0001000000} Tôi nghĩ cậu sẽ muốn nhận lại chúng trước."
    ),
    ('SP_rco_01_StartingMaingame.msbt.json', '1026'): (
        "{TAG:0e0028002200040000cd0000}Tôi thật sự rất vui mừng khi có cậu là cư dân của {TAG:0e006e0008000000} "
        "và là một khách hàng của Nook Inc.!"
    ),
    ('SP_rco_01_StartingMaingame.msbt.json', '1026_01'): (
        "{TAG:0e0028001500040000cd0000}Tôi thật sự rất vui mừng khi có cậu là cư dân của {TAG:0e006e0008000000} "
        "và là một khách hàng của Nook Inc.!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Ồ! {TAG:0e000a0001000000}"
        "Cậu nhớ ghé qua lều Văn phòng Dân cư{TAG:0e000a0001000000} để nhận lại đồ đạc nhé.{TAG:0e000a0002000000} "
        "{TAG:0e0028002200040000cd0000}Hẹn gặp lại cậu ở đó!"
    ),

    # SP_rco_02_Loan
    ('SP_rco_02_Loan.msbt.json', '008'): (
        "{TAG:0e0028000700040000cd0000}Xin hãy cho phép tôi gửi lời chúc mừng nồng nhiệt nhất!{TAG:0e00000004000000}"
        "{TAG:0e0028003500040000cd0000}Từ góc độ của một người làm kinh doanh, cậu quả thực có tài quản lý chi tiêu "
        "Bells rất cừ khôi. {TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000}Vâng, vâng!{TAG:0e00000004000000}"
        "{TAG:0e0028003100040000cd0000}Quả đúng vậy{TAG:0e006e0000000000} Hãy nhìn xem cậu đã tiến xa thế nào để sở hữu "
        "ngôi nhà hai tầng{TAG:0e006e0000000000}{TAG:0e000a0001000000} Thật đáng kinh ngạc!{TAG:0e00000004000000}"
        "{TAG:0e0028000d00040000cd0000}Bây giờ, chắc chắn cậu không có nhu cầu thêm không gian nữa. {TAG:0e000a0002000000}"
        "Nhưng mà{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}chúng ta sẽ ra sao nếu không "
        "dám ước mơ lớn? {TAG:0e000a00000002002800}{TAG:0e0028000800040000cd0000}Chắc chắn là không thể sống trên hòn đảo "
        "thiên đường này rồi!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Vì vậy, hoàn toàn không vì mục đích chèo kéo "
        "thêm hợp đồng nào đâu, tôi chỉ muốn nói rằng{TAG:0e006e0000000000}{TAG:0e000a00000002002800}\n"
        "{TAG:0e0028000500040000cd0000}tôi có thể xây cho cậu một {TAG:0e000000030002000100}tầng hầm{TAG:0e00000003000200ffff}."
        "{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Cậu cứ cân nhắc thông tin đó nhé, và một lần nữa{TAG:0e006e0000000000}"
        "{TAG:0e000a0002000000}\n{TAG:0e0028000300040000cd0000}chúc mừng cậu!"
    ),
    ('SP_rco_02_Loan.msbt.json', '009'): (
        "{TAG:0e0028001a00040000cd0000}Trời đất ơi, cậu đã làm được rồi.{TAG:0e000a0002000000} Cậu đã thanh toán hết "
        "khoản vay cải tạo nhà!{TAG:0e00000004000000}{TAG:0e0028003500040000cd0000}Xin chúc mừng! {TAG:0e000a0002000000}"
        "Cậu đã hoàn toàn sạch nợ và an cư lạc nghiệp trong căn nhà đảo rộng rãi tuyệt vời! {TAG:0e000a0002000000}Vâng, vâng!"
        "{TAG:0e00000004000000}{TAG:0e0028000800040000cd0000}{TAG:0e006e0000000000}Tôi biết cậu đang đợi tôi đề xuất "
        "mở rộng thêm nhà, nhưng căn nhà của cậu hiện đã đạt quy mô tối đa rồi.{TAG:0e00000004000000}"
        "{TAG:0e0028003300040000cd0000}Tuy nhiên, tôi có một ưu đãi khác dành cho cậu! {TAG:0e000a0002000000}"
        "Tất nhiên là hoàn toàn miễn phí.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Nook Inc. luôn bảo hành "
        "công trình trọn đời, và như một món quà tri ân nhỏ từ tôi{TAG:0e006e0000000000}{TAG:0e00000004000000}"
        "{TAG:0e0028000700040000cd0000}tôi rất vinh dự được tặng cậu dịch vụ cải tạo ngoại thất miễn phí trọn đời!"
        "{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Giới hạn một lần mỗi ngày, áp dụng theo điều khoản dịch vụ. "
        "{TAG:0e000a0002000000}Vâng, vâng{TAG:0e006e0000000000} Về mặt pháp lý thì tôi bắt buộc phải đọc câu đó mà"
        "{TAG:0e006e0000000000}\n{TAG:0e0028000300040000cd0000}Tôi hy vọng Nook Inc. có thể tiếp tục phục vụ cậu "
        "trong nhiều năm tới.{TAG:0e000a0002000000} Và một lần nữa, xin chúc mừng!"
    ),
    ('SP_rco_02_Loan.msbt.json', '061_01'): (
        "{TAG:0e0028000200040000cd0000}Nhà của cậu giờ có hai tầng khang trang rồi, hm?{TAG:0e00000004000000}"
        "{TAG:0e0028000500040000cd0000}Tôi hy vọng cậu sẽ tận dụng cơ hội này để thử nghiệm những phong cách thiết kế "
        "nội thất mới mẻ nhé!"
    ),
    ('SP_rco_02_Loan.msbt.json', '1201'): (
        "{TAG:0e0028001a00040000cd0000}Trời đất ơi, cậu đã làm được rồi.{TAG:0e000a0002000000} Cậu đã thanh toán hết "
        "khoản vay cải tạo nhà!{TAG:0e00000004000000}{TAG:0e0028003500040000cd0000}Xin chúc mừng! {TAG:0e000a0002000000}"
        "Cậu đã hoàn toàn sạch nợ và an cư lạc nghiệp trong căn nhà đảo rộng rãi tuyệt vời! {TAG:0e000a0002000000}Vâng, vâng!"
        "{TAG:0e00000004000000}{TAG:0e0028000800040000cd0000}{TAG:0e006e0000000000}Tôi biết cậu đang đợi tôi đề xuất "
        "mở rộng thêm nhà, nhưng căn nhà của cậu hiện đã đạt quy mô tối đa rồi.{TAG:0e00000004000000}"
        "{TAG:0e0028003300040000cd0000}Tuy nhiên, tôi có một ưu đãi khác dành cho cậu! {TAG:0e000a0002000000}"
        "Tất nhiên là hoàn toàn miễn phí.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Nook Inc. luôn bảo hành "
        "công trình trọn đời, và như một món quà tri ân nhỏ từ tôi{TAG:0e006e0000000000}{TAG:0e00000004000000}"
        "{TAG:0e0028000700040000cd0000}tôi rất vinh dự được tặng cậu dịch vụ cải tạo ngoại thất miễn phí trọn đời!"
        "{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Giới hạn một lần mỗi ngày, áp dụng theo điều khoản dịch vụ. "
        "{TAG:0e000a0002000000}Vâng, vâng{TAG:0e006e0000000000} Về mặt pháp lý thì tôi bắt buộc phải đọc câu đó mà"
        "{TAG:0e006e0000000000}"
    ),
    ('SP_rco_02_Loan.msbt.json', '1201_03'): (
        "{TAG:0e0028000300040000cd0000}Tôi hy vọng Nook Inc. có thể tiếp tục phục vụ cậu trong nhiều năm tới."
        "{TAG:0e000a0002000000} Và một lần nữa, xin chúc mừng!"
    ),

    # SP_rco_03_PcHouseTent
    ('SP_rco_03_PcHouseTent.msbt.json', '001_01'): (
        "{TAG:0e0028001e00040000cd0000}À! {TAG:0e000a0002000000}Tôi có thứ này dành cho cậu đây!{TAG:0e000a0002000000} "
        "Người bạn tốt của tôi, {TAG:0e000000030002000300}Blathers{TAG:0e00000003000200ffff}, sẽ đến đảo {TAG:0e006e0008000000} "
        "chúng ta.{TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}Cậu có thể vui lòng chọn giúp một mảnh đất nhỏ để "
        "ông ấy dựng lều được không?{TAG:0e000a0002000000} Khoảng bằng kích thước một chiếc lều thôi, nhé?"
    ),
    ('SP_rco_03_PcHouseTent.msbt.json', '104'): (
        "{TAG:0e0028000d00040000cd0000}À, đúng lúc lắm.{TAG:0e000a0002000000} Tôi đang định nói chuyện với cậu về "
        "cửa hàng của {TAG:0e000000030002000300}Timmy{TAG:0e00000003000200ffff}.{TAG:0e00000004000000}"
        "{TAG:0e0028000000040000cd0000}Hay nói đúng hơn là{TAG:0e006e0000000000} tôi muốn nhờ cậu ghé qua gặp "
        "{TAG:0e000000030002000300}Timmy{TAG:0e00000003000200ffff}.{TAG:0e000a0002000000}\n"
        "{TAG:0e0028002500040000cd0000}Cháu nó sẽ giải thích chi tiết cho cậu nhé!"
    ),
    ('SP_rco_03_PcHouseTent.msbt.json', '130'): (
        "{TAG:0e0028002000040000cd0000}À, thực ra đây là thời điểm rất thích hợp.{TAG:0e000a0002000000} Tôi đang định "
        "nói chuyện với cậu về cửa hàng của {TAG:0e000000030002000300}Timmy{TAG:0e00000003000200ffff}.\n"
        "{TAG:0e0028000d00040000cd0000}Hay nói đúng hơn là{TAG:0e006e0000000000} tôi muốn nhờ cậu ghé qua chỗ "
        "{TAG:0e000000030002000300}Timmy{TAG:0e00000003000200ffff}.{TAG:0e000a0002000000}\n"
        "{TAG:0e0028002500040000cd0000}Cháu nó sẽ có thông tin chi tiết cho cậu!"
    ),
    ('SP_rco_03_PcHouseTent.msbt.json', '160'): (
        "{TAG:0e0028000d00040000cd0000}Nhà của cậu đã xây xong rồi, nên hiện tại{TAG:0e006e0000000000}{TAG:0e000a00000002001e00}"
        "{TAG:0e0028000000040000cd0000}cậu thực sự không có{TAG:0e000a0001000000}{TAG:0e0028003700040000cd0000} việc gì cấp bách "
        "cần xử lý cả!\n{TAG:0e0028000000040000cd0000}Sao cậu không thử mua sắm qua Nook Shopping hoặc đổi vài phần thưởng "
        "bằng Nook Miles nhỉ?{TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000} Tôi muốn cậu cứ thoải mái tận hưởng thời gian theo ý mình!"
    ),
    ('SP_rco_03_PcHouseTent.msbt.json', '182'): (
        "{TAG:0e0028003700040000cd0000}Tôi thấy hiện tại cậu chẳng có việc gì cấp bách cần giải quyết cả!{TAG:0e00000004000000}"
        "{TAG:0e0028000000040000cd0000}Sao cậu không thư thả lướt {TAG:0e000000030002000100}Nook Shopping"
        "{TAG:0e00000003000200ffff} hoặc {TAG:0e000000030002000100}đổi điểm dặm thưởng{TAG:0e00000003000200ffff} nhỉ?{TAG:0e000a0002000000}"
        "{TAG:0e0028000200040000cd0000} Tôi muốn cậu cứ tự do tận hưởng cuộc sống theo ý mình!"
    ),
    ('SP_rco_03_PcHouseTent.msbt.json', '201'): (
        "{TAG:0e0028000700040000cd0000}Vâng, vâng! {TAG:0e000a0002000000}Khóa học thực hành tự làm DIY!{TAG:0e00000004000000}"
        "{TAG:0e0028002900040000cd0000}Mỗi người tham gia sẽ tự chế tạo và giữ lại công cụ của mình {TAG:0e000a0002000000}"
        "đồng thời nhận một bộ công thức DIY.{TAG:0e0028002500040000cd0000}\nTôi nghĩ khóa học sẽ rất hữu ích cho cuộc sống "
        "trên đảo, hm?{TAG:0e000a0002000000} {TAG:0e0028002600040000cd0000}Vậy tôi ghi tên cậu vào buổi học gần nhất nhé?"
    ),
    ('SP_rco_03_PcHouseTent.msbt.json', '401'): (
        "{TAG:0e0028001a00040000cd0000}Ồ! Cậu muốn thanh toán phí chuyển đến đảo à?{TAG:0e00000004000000}"
        "{TAG:0e0028002500040000cd0000}Khoản phí cậu còn nợ là {TAG:0e000000030002000100}{TAG:0e005a00030002000000}"
        "{TAG:0e0032001500020000cd}{TAG:0e00000003000200ffff}.{TAG:0e000a0003000000}{TAG:0e0028001200040000cd0000} "
        "Vậy chúng ta sẽ nói chuyện lại khi cậu kiếm thêm được vài dặm Miles nữa nhé, hm?\n"
        "{TAG:0e0028000700040000cd0000}Nhưng không cần phải vội đâu. Không hề, không hề!{TAG:0e000a0002000000}"
        "{TAG:0e0028000300040000cd0000}Cứ tận hưởng cuộc sống trên đảo và tích lũy số dặm đó nhé!"
    ),
    ('SP_rco_03_PcHouseTent.msbt.json', '406'): (
        "{TAG:0e0028000700040000cd0000}Thế là phí chuyển đến của cậu đã được thanh toán toàn bộ rồi. "
        "{TAG:0e000a0002000000}Đây quả là một ngày đáng mừng cho cả hai chúng ta, hm?\n"
        "{TAG:0e0028003100040000cd0000}Vâng, vâng!{TAG:0e006e0000000000} Cậu đã hoàn toàn sạch nợ, sống trên một "
        "hòn đảo thơ mộng tràn đầy sức sống{TAG:0e006e0000000000} {TAG:0e0028002600040000cd0000}Còn điều gì tuyệt vời hơn thế nữa?\n"
        "{TAG:0e0028001a00040000cd0000}Ồ!{TAG:0e000a00000002002800} Đó không phải là một câu hỏi tu từ đâu nhé. "
        "{TAG:0e000a0002000000}Để tôi hỏi cụ thể hơn nào.\n"
        "{TAG:0e0028003300040000cd0000}Cậu ở trong căn lều đó có thấy thoải mái không?"
    ),

    # SP_rco_04_DonationReward
    ('SP_rco_04_DonationReward.msbt.json', '005_01'): (
        "{TAG:0e0028000d00040000cd0000}Hmm...{TAG:0e006e0000000000} Nếu hòn đảo này có thể nuôi dưỡng "
        "{TAG:0e00320002000000}{TAG:0e007d00000002000000}{TAG:0e006e0000000000},{TAG:0e00000004000000}"
        "{TAG:0e0028001a00040000cd0000}ồ, ai biết được chúng ta còn có thể tìm thấy những sinh vật kỳ thú nào "
        "đang sinh sống ở đây nữa chứ!{TAG:0e00000004000000}{TAG:0e0028001e00040000cd0000}{TAG:0e00320003000000}"
        "{TAG:0e006e0001000000}, tôi có ý này.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Một người bạn cũ "
        "của tôi quản lý một viện bảo tàng, và tôi rất muốn gửi mẫu vật này cho ông ấy kiểm tra kỹ hơn.\n"
        "{TAG:0e0028002600040000cd0000}Cậu có đồng ý không?"
    ),
    ('SP_rco_04_DonationReward.msbt.json', '006_01'): (
        "{TAG:0e0028000300040000cd0000}Cảm ơn cậu! {TAG:0e000a0002000000}Tôi hứa là tôi sẽ chăm sóc "
        "{TAG:0e007d00000002000000} của cậu thật chu đáo."
    ),
    ('SP_rco_04_DonationReward.msbt.json', '013_02'): (
        "{TAG:0e0028000200040000cd0000}Tôi vừa gửi tặng cậu {TAG:0e00320002000000}"
        "{TAG:0e000000030002000100}{TAG:0e007d00000002000002}{TAG:0e00000003000200ffff}—{TAG:0e000a0004000000}"
        "chỉ là một chút mẫu thử từ sản phẩm của cửa hàng chúng tôi thôi.{TAG:0e00000004000000}"
        "{TAG:0e0028000300040000cd0000}Cậu hãy thử đem gieo trồng xem, chỉ sau vài ngày là cậu sẽ có "
        "những khóm hoa nở rộ tuyệt đẹp.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Dù sao thì, cứ thử xem sao. "
        "{TAG:0e000a0001000000}{TAG:0e0028000600040000cd0000}Và nếu thích làm vườn, hãy ghé cửa hàng để mua thêm nhé!"
    ),
    ('SP_rco_04_DonationReward.msbt.json', '013_03'): (
        "{TAG:0e0028000200040000cd0000}Tôi vừa gửi tặng cậu {TAG:0e00320002000000}"
        "{TAG:0e000000030002000100}{TAG:0e007d00000002000002}{TAG:0e00000003000200ffff}—{TAG:0e000a0004000000}"
        "chỉ là một chút mẫu thử từ sản phẩm của cửa hàng chúng tôi thôi.{TAG:0e00000004000000}"
        "{TAG:0e0028000300040000cd0000}Cậu hãy thử đem gieo trồng xem, chỉ sau vài ngày là cậu sẽ có "
        "những khóm hoa nở rộ tuyệt đẹp.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Dù sao thì, cứ thử xem sao. "
        "{TAG:0e000a0001000000}{TAG:0e0028000600040000cd0000}Và nếu thích làm vườn, hãy ghé cửa hàng để mua thêm nhé!"
    ),
    ('SP_rco_04_DonationReward.msbt.json', '014_01'): (
        "{TAG:0e0028001a00040000cd0000}Ồ!{TAG:0e000a0002000000} Cậu còn nhớ mẫu hạt giống hoa mà tôi tặng cậu không?"
        "{TAG:0e000a0002000000} {TAG:0e0028002500040000cd0000}Sau khi gieo hạt xuống đất, "
        "chúng sẽ cần được tưới nước để nở hoa đấy."
    ),
    ('SP_rco_04_DonationReward.msbt.json', '014_04'): (
        "{TAG:0e0028002600040000cd0000}Và cậu sẽ tưới nước cho hoa bằng cách nào ư?{TAG:0e000a0004000000} "
        "{TAG:0e0028003600040000cd0000}À, tôi vừa gửi cho cậu công thức DIY để làm một chiếc "
        "{TAG:0e000000030002000100}bình tưới nước{TAG:0e00000003000200ffff} rồi đấy!"
    ),
    ('SP_rco_04_DonationReward.msbt.json', '015_02'): (
        "{TAG:0e000000030002000300}{TAG:0e0028002600040000cd0000}Blathers{TAG:0e00000003000200ffff}, cậu đấy à?{TAG:0e000a0004000000}"
        "{TAG:0e0028000300040000cd0000} Cảm ơn cậu đã gọi lại nhé! {TAG:0e000a0002000000}Thế nào rồi, "
        "cậu có hài lòng với những mẫu vật tôi gửi không?"
    ),
    ('SP_rco_04_DonationReward.msbt.json', '015_06'): (
        "{TAG:0e0028001500040000cd0000}Tin được không, ông ấy sẽ đích thân đến đảo chúng ta để tiến hành "
        "nghiên cứu thực địa!{TAG:0e000a0001000000}{TAG:0e0028000300040000cd0000} Vâng, vâng!"
    ),
    ('SP_rco_04_DonationReward.msbt.json', '017'): (
        "{TAG:0e0028000300040000cd0000}Tôi biết mình luôn có thể tin cậy ở cậu mà!{TAG:0e000a0002000000} "
        "Cảm ơn cậu nhé!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Tôi sẽ chuyển mẫu vật này cho "
        "{TAG:0e000000030002000300}Blathers{TAG:0e00000003000200ffff} ngay."
    ),
    ('SP_rco_04_DonationReward.msbt.json', '122'): (
        "{TAG:0e0028000d00040000cd0000}Hmm...{TAG:0e006e0000000000} Tôi e là mình không có món quà nào "
        "để tặng cậu lúc này cả.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Nhưng sự đóng góp của cậu "
        "cho sự phát triển của hòn đảo là vô giá!{TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000} Vâng, vâng!"
    ),

    # SP_rco_05_MigrantsQuest
    ('SP_rco_05_MigrantsQuest.msbt.json', '005'): (
        "{TAG:0e0028000000040000cd0000}{TAG:0e000a0001000000}Tuy nhiên, {TAG:0e000a0002000000}"
        "{TAG:0e0028003800040000cd0000}{TAG:0e006e0000000000}chúng ta lại gặp phải một chút vấn đề nhỏ..."
    ),
    ('SP_rco_05_MigrantsQuest.msbt.json', '012_01'): (
        "{TAG:0e0028000d00040000cd0000}Tôi đang nghĩ thế này{TAG:0e006e0000000000}{TAG:0e000a0003000000}"
        "{TAG:0e0028000000040000cd0000} Chúng ta có thể bắc một cây cầu bắc qua sông để tiện đi lại!"
    ),
    ('SP_rco_05_MigrantsQuest.msbt.json', '018_01'): (
        "{TAG:0e0028001e00040000cd0000}Ồ! Còn một điều nữa...{TAG:0e006e0000000000}{TAG:0e000a0004000000}"
        "{TAG:0e0028001500040000cd0000}Tôi muốn nhờ cậu giúp dựng lều định cư cho những người mới đến!"
    ),
    ('SP_rco_05_MigrantsQuest.msbt.json', '034'): (
        "{TAG:0e0028002900040000cd0000}Với {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}bộ dụng cụ cắm cọc dựng nhà"
        "{TAG:0e00000003000200ffff} mà tôi vừa đưa cho cậu,{TAG:0e000a0002000000} cậu hãy chọn vị trí thích hợp nhất nhé!"
    ),
    ('SP_rco_05_MigrantsQuest.msbt.json', '041'): (
        "{TAG:0e0028000200040000cd0000}Xin đừng quên nhé: Tôi đang đợi cậu chuẩn bị xong các món đồ nội thất đấy!"
    ),
    ('SP_rco_05_MigrantsQuest.msbt.json', '104_04'): (
        "{TAG:0e0028001500040000cd0000}Nhờ có cậu mà tôi như đang được sống trong thiên đường xây dựng vậy!"
    ),

    # SP_rco_06_Office
    ('SP_rco_06_Office.msbt.json', '004'): (
        "{TAG:0e0028000700040000cd0000}{TAG:0e000a0001000000}Cậu là {TAG:0e006e0001000000}, đúng không?{TAG:0e000a0004000000}"
        "{TAG:0e0028000200040000cd0000} Chào mừng cậu đến với Văn phòng Dịch vụ Cư dân mới khang trang của chúng tôi!"
    ),

    # SP_rco_07_IslandDevelopment
    ('SP_rco_07_IslandDevelopment.msbt.json', '004_a'): (
        "Tôi là người hâm mộ cuồng nhiệt nhất của anh ấy!"
    ),
    ('SP_rco_07_IslandDevelopment.msbt.json', '005_01'): (
        "{TAG:0e0028001500040000cd0000}Tôi luôn biết là cậu có gu âm nhạc rất tuyệt vời mà!"
    ),
    ('SP_rco_07_IslandDevelopment.msbt.json', '005_02'): (
        "{TAG:0e0028001c00040000cd0000}Cái gì cơ?!{TAG:0e000a0002000000} Cậu nói thật đấy chứ?{TAG:0e00000004000000}"
        "{TAG:0e0028002b00040000cd0000}Cậu thực sự chưa từng nghe về nghệ sĩ tài ba {TAG:0e000000030002000300}K.K. Slider"
        "{TAG:0e00000003000200ffff} sao?!"
    ),
    ('SP_rco_07_IslandDevelopment.msbt.json', '006'): (
        "{TAG:0e0028003200040000cd0000}À, xin lỗi cậu về việc đó. Như cậu có thể thấy đấy, tôi rất tâm huyết với dự án này."
    ),
    ('SP_rco_07_IslandDevelopment.msbt.json', '101'): (
        "{TAG:0e0028000200040000cd0000}Kế hoạch này của tôi được chia thành ba bước rõ ràng."
    ),
    ('SP_rco_07_IslandDevelopment.msbt.json', '401_b'): (
        "Anh ấy muốn dọn đến đây sống!"
    ),
    ('SP_rco_07_IslandDevelopment.msbt.json', '402_b'): (
        "Anh ấy muốn dọn đến đây sống!"
    ),
    ('SP_rco_07_IslandDevelopment.msbt.json', '604'): (
        "{TAG:0e0014000200020004cd}{TAG:0e0028000700040000cd0000}{TAG:0e000a0001000000}Đừng lo lắng, {TAG:0e000a0002000000}"
        "{TAG:0e000000030002000300}ngài Nook{TAG:0e00000003000200ffff}!{TAG:0e0014000200020005cd}{TAG:0e00000004000000}"
        "{TAG:0e0028002500040000cd0000}Chỉ cần tất cả chúng ta cùng nhau cố gắng, tôi tin chắc chúng ta sẽ đạt được mục tiêu "
        "mời được {TAG:0e000000030002000300}K.K.{TAG:0e00000003000200ffff} về tổ chức hòa nhạc tại đây!{TAG:0e0028000200040000cd0000}"
    ),

    # SP_rco_11_TkkFirstLive
    ('SP_rco_11_TkkFirstLive.msbt.json', '002'): (
        "Cậu có thích {TAG:0e0028002600040000cd0000}buổi hòa nhạc của {TAG:0e000000030002000300}K.K.{TAG:0e00000003000200ffff} không?"
        "{TAG:0e000a0004000000}{TAG:0e0028000300040000cd0000} Tuyệt vời lắm đúng không? Tôi vui mừng khôn xiết khi chúng ta "
        "có thể mời được anh ấy biểu diễn ở đây!"
    ),
    ('SP_rco_11_TkkFirstLive.msbt.json', '003'): (
        "{TAG:0e0028000000040000cd0000}{TAG:0e0028002500040000cd0000}Đó chắc chắn là một sự kiện đặc biệt. Để làm quà kỷ niệm, "
        "tôi có bài hát {TAG:0e000000030002000100}{TAG:0e0028000200040000cd0000}{TAG:0e00320000000400000003cd}Welcome Horizons"
        "{TAG:0e00000003000200ffff} của anh ấy dành cho cậu đây!"
    ),
    ('SP_rco_11_TkkFirstLive.msbt.json', '003_00'): (
        "{TAG:0e0028002500040000cd0000}Để kỷ niệm buổi hòa nhạc trên đảo của anh ấy,{TAG:0e000a0001000000}"
        "{TAG:0e0028000000040000cd0000}tôi xin gửi tặng cậu bài hát mà anh ấy vừa biểu diễn: "
        "{TAG:0e000000030002000100}{TAG:0e00320000000400000003cd}Welcome Horizons{TAG:0e00000003000200ffff},"
        "{TAG:0e000a0002000000}{TAG:0e0028002200040000cd0000} như một món quà kỷ niệm!"
    ),
    ('SP_rco_11_TkkFirstLive.msbt.json', '004'): (
        "{TAG:0e0028001e00040000cd0000}À! Tôi còn có một tin tức lớn nữa!{TAG:0e00000004000000}"
        "{TAG:0e0028002500040000cd0000}{TAG:0e000000030002000300}K.K.{TAG:0e00000003000200ffff} dường như rất yêu thích "
        "hòn đảo của chúng ta.{TAG:0e0028000200040000cd0000}{TAG:0e00000004000000}{TAG:0e0028001500040000cd0000}"
        "Kể từ nay, anh ấy sẽ đến đây biểu diễn vào {TAG:0e000000030002000100}mỗi tối thứ Bảy hàng tuần{TAG:0e00000003000200ffff}!"
    ),
    ('SP_rco_11_TkkFirstLive.msbt.json', '006'): (
        "{TAG:0e0028003900040000cd0000}Nhân tiện, tôi vừa phát triển một {TAG:0e0028000700040000cd0000}ứng dụng mới "
        "giúp cậu quy hoạch hòn đảo trở nên hấp dẫn hơn nữa.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}"
        "Để tôi gửi nó sang máy của cậu ngay nhé.{TAG:0e000a0001000000}{TAG:0e0028000200040000cd0000}"
    ),

    # SP_rco_12_Infra_BridgeSlope
    ('SP_rco_12_Infra_BridgeSlope.msbt.json', '402'): (
        "{TAG:0e0028000000040000cd0000}Có một vài điều cần lưu ý khi chọn vị trí xây cầu.{TAG:0e000a0002000000}"
        "{TAG:0e0028002500040000cd0000} Chúng ta muốn công trình phải thật hoàn hảo mà!{TAG:0e00000004000000}"
        "{TAG:0e0028000200040000cd0000}Cách làm cũng tương tự như khi dựng lều thôi. Trước tiên, hãy nói về "
        "{TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}bộ đánh dấu vị trí cầu{TAG:0e00000003000200ffff} "
        "mà tôi đã đưa cho cậu.{TAG:0e0028002900040000cd0000}Chỉ cần tìm một vị trí thuận lợi, hướng mặt ra bờ sông, "
        "{TAG:0e0028000200040000cd0000}rồi cắm mốc xuống!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}"
        "Tuy nhiên, {TAG:0e000a0002000000}{TAG:0e0028000d00040000cd0000}nếu lòng sông quá rộng hoặc quá hẹp, "
        "hoặc{TAG:0e0028000200040000cd0000} hai bên bờ không bằng phẳng, thì sẽ không thi công được đâu.{TAG:0e00000004000000}"
        "{TAG:0e0028000000040000cd0000}Và đó{TAG:0e006e0000000000}{TAG:0e000a0001000000}{TAG:0e0028000200040000cd0000}"
        "là toàn bộ những điều cơ bản về việc xây dựng cầu."
    ),
    ('SP_rco_12_Infra_BridgeSlope.msbt.json', '402_01'): (
        "{TAG:0e0028000000040000cd0000}Có một vài điều cần lưu ý khi chọn vị trí xây đường dốc. Chúng ta muốn "
        "công trình phải thật hoàn hảo mà!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Cách làm cũng tương tự "
        "như khi dựng lều thôi. Trước tiên, hãy nói về {TAG:0e000000030002000100}{TAG:0e00320000000400000203cd}"
        "bộ đánh dấu vị trí dốc{TAG:0e00000003000200ffff} mà tôi đã đưa cho cậu.{TAG:0e0028002900040000cd0000}"
        "Chỉ cần tìm một vị trí thích hợp ngay {TAG:0e000000030002000100}chân vách đá{TAG:0e00000003000200ffff}, "
        "{TAG:0e0028000200040000cd0000}rồi cắm mốc xuống!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}"
        "Mọi việc sẽ diễn ra hết sức suôn sẻ miễn là {TAG:0e0028002200040000cd0000}cậu có đủ không gian để thi công.{TAG:0e00000004000000}"
        "{TAG:0e0028000000040000cd0000}Và đó{TAG:0e006e0000000000}{TAG:0e000a0001000000}{TAG:0e0028000200040000cd0000}"
        "là toàn bộ những điều cơ bản về việc xây dốc."
    ),

    # SP_rco_13_Infra_MoveStructure
    ('SP_rco_13_Infra_MoveStructure.msbt.json', '023'): (
        "{TAG:0e0028002200040000cd0000}Vâng, vâng! Rất tốt!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}"
        "Để xem {TAG:0e000000030002000300}người dân{TAG:0e00000003000200ffff} nghĩ gì về việc này nhé!"
    ),
    ('SP_rco_13_Infra_MoveStructure.msbt.json', '034_01'): (
        "{TAG:0e0028000200040000cd0000}Nghe hay đấy...{TAG:0e006e0000000000} Nhưng đợi một chút đã. "
        "Tôi cần cậu xác nhận lại trước khi tiến hành."
    ),
    ('SP_rco_13_Infra_MoveStructure.msbt.json', '071'): (
        "{TAG:0e0028002500040000cd0000}Được rồi! Tuyệt vời lắm.{TAG:0e000a0004000000}{TAG:0e0028000200040000cd0000} "
        "Tôi sẽ lo liệu phần còn lại cho cậu nhé."
    ),
    ('SP_rco_13_Infra_MoveStructure.msbt.json', '111'): (
        "{TAG:0e0028002600040000cd0000}Ôi trời! Cậu gặp khó khăn khi tìm vị trí thích hợp sao? "
        "Không sao cả, cứ từ từ chọn lựa nhé!"
    ),

    # SP_rco_14_CoordinateNpcHouse
    ('SP_rco_14_CoordinateNpcHouse.msbt.json', '001'): (
        "{TAG:0e0028000600040000cd0000}Ồ!{TAG:0e000a0002000000} Cậu muốn đề xuất một số ý tưởng cải tạo mới à?"
    ),
    ('SP_rco_14_CoordinateNpcHouse.msbt.json', '020_01'): (
        "{TAG:0e0028002900040000cd0000}Tôi muốn cậu hình dung xem ngôi nhà sẽ trông như thế nào sau khi hoàn thiện."
    ),
    ('SP_rco_14_CoordinateNpcHouse.msbt.json', '073'): (
        "{TAG:0e0028002500040000cd0000}Được rồi, chúng tôi sẽ tiến hành theo kế hoạch mà cậu đã vạch ra!"
    ),
    ('SP_rco_14_CoordinateNpcHouse.msbt.json', '1006'): (
        "Tóm lại là{TAG:0e006e0000000000}{TAG:0e0028002500040000cd0000}bất cứ khi nào cậu muốn cải tạo nhà cửa, "
        "cứ đến gặp tôi nhé!"
    ),
    ('SP_rco_14_CoordinateNpcHouse.msbt.json', '1011'): (
        "{TAG:0e0028002000040000cd0000}Ồ, nhắc mới nhớ! Tôi có một ý tưởng này rất hay muốn chia sẻ với cậu."
    ),
    ('SP_rco_14_CoordinateNpcHouse.msbt.json', '2051'): (
        "{TAG:0e0028001a00040000cd0000}Thật sao?{TAG:0e000a0002000000} Những kế hoạch mà cậu đang thực hiện "
        "trông rất có triển vọng đấy!"
    ),

    # SP_rco_15_HotelTutorial
    ('SP_rco_15_HotelTutorial.msbt.json', '003_03_01'): (
        "{TAG:0e0028000b00040000cd0000}Nhưng chỉ giữa hai chúng ta thôi nhé...{TAG:0e006e0000000000}{TAG:0e000a0002000000}"
        "{TAG:0e0028000200040000cd0000}đây là một cơ hội kinh doanh vô cùng tiềm năng đấy!"
    ),

    # SP_rco_16_TradeBoxTutorial
    ('SP_rco_16_TradeBoxTutorial.msbt.json', '004_b'): (
        "Ý cậu là sao?"
    ),
    ('SP_rco_16_TradeBoxTutorial.msbt.json', '009'): (
        "{TAG:0e0028000300040000cd0000}Cảm ơn cậu!{TAG:0e000a00000002002800} Vâng, vâng!{TAG:0e000a0001000000} "
        "Tôi biết mình luôn có thể trông cậy vào cậu mà!"
    ),

    # SP_rco_20_PhoneCall
    ('SP_rco_20_PhoneCall.msbt.json', '103_01'): (
        "{TAG:0e00640005000000}Tôi biết cuộc gọi này có vẻ hơi bất ngờ,{TAG:0e000a0002000000} nhưng tôi vừa nhớ ra một "
        "ứng dụng mà tôi nghĩ cậu nhất định nên có!{TAG:0f0064000500}"
    ),
    ('SP_rco_20_PhoneCall.msbt.json', '151'): (
        "Ồ!{TAG:0e000000030002000300}{TAG:0e000a0002000000} Tom Nook{TAG:0e00000003000200ffff} vừa gửi cho mình "
        "một ứng dụng mới!"
    ),
    ('SP_rco_20_PhoneCall.msbt.json', '403'): (
        "{TAG:0e00640005000000}Cậu có bận không?{TAG:0e000a0002000000} Có một vị khách đang ở đây muốn gặp cậu đấy!{TAG:0f0064000500}"
    ),
    ('SP_rco_20_PhoneCall.msbt.json', '504'): (
        "{TAG:0e00640005000000}Tôi vừa cúp máy với {TAG:0e000000030002000300}Lottie{TAG:0e00000003000200ffff}.{TAG:0e00000004000000}"
        "Có vẻ như lễ hội âm nhạc quy mô lớn do {TAG:0e000000030002000100}Paradise Planning{TAG:0e00000003000200ffff} tài trợ "
        "đã diễn ra hết sức suôn sẻ không gặp chút trở ngại nào, hm?{TAG:0e00000004000000}Tôi rất mừng cho mọi người bên đó."
        "{TAG:0e000a0002000000} Dĩ nhiên rồi, tôi đã luôn hết lòng cổ vũ cho tất cả các cậu trong suốt thời gian qua! "
        "{TAG:0e000a0001000000}Vâng, vâng!{TAG:0e00000004000000}Ồ, và cô ấy cũng nói rằng cá nhân cậu,{TAG:0e000a0002000000} "
        "đặc biệt đóng vai trò vô giá trong việc đưa sự kiện này khởi động thành công.{TAG:0e000a0002000000} Làm tốt lắm!{TAG:0f0064000500}"
    ),

    # SP_rco_62_Event_MayDay
    ('SP_rco_62_Event_MayDay.msbt.json', '008'): (
        "{TAG:0e0028000200040000cd0000}Ồ!{TAG:0e000a0001000000} Tôi nghe nói cậu đã dùng vé {TAG:0e000000030002000100}May Day Ticket"
        "{TAG:0e00000003000200ffff} để đi du lịch rồi đúng không? Hy vọng cậu đã có một chuyến đi thật vui vẻ!"
    ),

    # SP_rco_81_WherearenIntroduction
    ('SP_rco_81_WherearenIntroduction.msbt.json', '004'): (
        "{TAG:0e0028002500040000cd0000}Tôi từng làm việc chung với {TAG:0e000000030002000300}ngài{TAG:0e00000003000200ffff} "
        "{TAG:0e000000030002000300}Nook{TAG:0e00000003000200ffff} từ lâu rồi!"
    ),
    ('SP_rco_81_WherearenIntroduction.msbt.json', '010'): (
        "{TAG:0e0028000000040000cd0000}Hiện tại bên chúng tôi đang cần thêm một thành viên nữa trong đội ngũ."
    ),
    ('SP_rco_81_WherearenIntroduction.msbt.json', '011'): (
        "Nói cách khác{TAG:0e006e0000000000}{TAG:0e0028000700040000cd0000}cô ấy đang rất cần tài năng của cậu đấy!"
    ),
    ('SP_rco_81_WherearenIntroduction.msbt.json', '013'): (
        "{TAG:0e0028003600040000cd0000}Có lời giới thiệu từ {TAG:0e000000030002000300}ngài Nook{TAG:0e00000003000200ffff} "
        "thì còn gì bằng!{TAG:0e000a0002000000} Nếu cậu muốn tham gia cùng chúng tôi,{TAG:0e000a0001000000} tôi nhiệt liệt hoan nghênh!"
        "{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Chúng ta ở ngay gần đây, nên việc đi lại làm việc sẽ rất thuận tiện,"
        "{TAG:0e000a0001000000} và tôi sẵn sàng đưa ra mức đãi ngộ rất cạnh tranh.{TAG:0e0028002600040000cd0000}Cậu thấy sao? "
        "{TAG:0e000a0002000000}Cậu có hứng thú không, {TAG:0e006e0001000000}?"
    ),
    ('SP_rco_81_WherearenIntroduction.msbt.json', '026'): (
        "{TAG:0e0028002900040000cd0000}Nhân tiện,{TAG:0e000a0001000000} như cậu có thể đã nghe trong bản tin hôm nay, "
        "tôi đang mở một khóa hướng dẫn mới về {TAG:0e000000030002000100}tùy biến đồ đạc{TAG:0e00000003000200ffff}."
        "{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Chỉ là linh cảm thôi,{TAG:0e000a0002000000} nhưng tôi tin "
        "kỹ năng tùy biến sẽ vô cùng quan trọng cho công việc của cậu đấy.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}"
        "Tôi sẽ trực tiếp đứng lớp tại {TAG:0e000000030002000100}Văn phòng Dân cư{TAG:0e00000003000200ffff}.{TAG:0e000a0002000000} "
        "{TAG:0e0028002200040000cd0000}Sao cậu không tham gia trước khi lên đường nhỉ, hm?"
    ),
    ('SP_rco_81_WherearenIntroduction.msbt.json', '027'): (
        "{TAG:0e0028002900040000cd0000}Nhân tiện,{TAG:0e000a0001000000} cậu vẫn chưa tham gia khóa hướng dẫn về "
        "{TAG:0e000000030002000100}tùy biến đồ đạc{TAG:0e00000003000200ffff} của tôi đâu đấy.{TAG:0e00000004000000}"
        "{TAG:0e0028000d00040000cd0000}Chỉ là linh cảm thôi,{TAG:0e000a0002000000} nhưng tôi tin kỹ năng tùy biến sẽ "
        "vô cùng quan trọng cho công việc của cậu.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Tôi đang tổ chức khóa học "
        "ngay tại {TAG:0e000000030002000100}Văn phòng Dân cư{TAG:0e00000003000200ffff}.{TAG:0e000a0002000000} "
        "{TAG:0e0028002200040000cd0000}Sao cậu không tham gia trước khi lên đường nhỉ, hm?"
    ),
    ('SP_rco_81_WherearenIntroduction.msbt.json', '028'): (
        "{TAG:0e0028002900040000cd0000}Nhân tiện,{TAG:0e000a0001000000} cậu vẫn chưa hoàn thành xong khóa hướng dẫn về "
        "{TAG:0e000000030002000100}tùy biến đồ đạc{TAG:0e00000003000200ffff} của tôi đâu đấy.{TAG:0e00000004000000}"
        "{TAG:0e0028000d00040000cd0000}Chỉ là linh cảm thôi,{TAG:0e000a0002000000} nhưng tôi tin kỹ năng tùy biến sẽ "
        "rất quan trọng cho công việc của cậu.{TAG:0e00000004000000}{TAG:0e0028002200040000cd0000}Hãy ghé qua "
        "{TAG:0e000000030002000100}Văn phòng Dân cư{TAG:0e00000003000200ffff} khi nào cậu sẵn sàng hoàn thành nốt khóa học nhé, hm?"
    ),

    # SP_rco_91_BreakInSpeak
    ('SP_rco_91_BreakInSpeak.msbt.json', '032'): (
        "Tôi đã bắt đầu cung cấp {TAG:0e0028000200040000cd0000}{TAG:0e000000030002000100}công thức làm hàng rào"
        "{TAG:0e00000003000200ffff}{TAG:0e000a0002000000} như một lựa chọn đổi điểm dặm thưởng tại máy "
        "{TAG:0e000000030002000100}Nook Stop{TAG:0e00000003000200ffff}!{TAG:0e0028003100040000cd0000}\n"
        "Cậu có thể dùng hàng rào để bao quanh khuôn viên nhà,{TAG:0e000a0002000000} ngăn một khoảnh đất làm công viên,"
        "{TAG:0e000a0001000000} và nhiều điều thú vị khác nữa.{TAG:0e0028000200040000cd0000}\n"
        "Tôi rất mong cậu sẽ đổi điểm dặm lấy công thức làm hàng rào. Sẽ thật thú vị khi được chiêm ngưỡng những gì cậu sáng tạo ra đấy!"
    ),

    # SP_rco_93_BlancoSettings
    ('SP_rco_93_BlancoSettings.msbt.json', '015'): (
        "{TAG:0e0028002000040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0001000000}, tôi tin là cậu "
        "{TAG:0e0028000000040000cd0000}đã có thể truy cập {TAG:0e000000030002000100}NookLink{TAG:0e00000003000200ffff} rồi.{TAG:0e000a00000002001e00}"
        "{TAG:0e0028002600040000cd0000}Cậu có muốn nghe hướng dẫn chi tiết không?"
    ),

    # SP_rco_95_PlayerMoving
    ('SP_rco_95_PlayerMoving.msbt.json', '002_01'): (
        "{TAG:0e0028003900040000cd0000}Vậy là cậu đang nghĩ đến việc rời đảo {TAG:0e006e0009000000}, hm? "
        "{TAG:0e000a0002000000}{TAG:0e0028000d00040000cd0000}Tôi hiểu rồi, tôi hiểu rồi...{TAG:0e006e0000000000}{TAG:0e00000004000000}"
        "{TAG:0e0028000000040000cd0000}Thế nhưng, tôi e rằng{TAG:0e000a0001000000} vì cậu là Đại diện Cư dân của chúng ta,"
        "{TAG:0e000a0001000000} {TAG:0e0028002700040000cd0000}tôi không thể hỗ trợ riêng cậu rời đảo {TAG:0e006e0009000000} được."
        "{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Tuy nhiên, nếu cậu muốn, tôi có thể hỗ trợ chuyển toàn bộ hòn đảo "
        "{TAG:0e006e0009000000} sang một máy Nintendo Switch khác.{TAG:0e0028000000040000cd0000}"
    ),
    ('SP_rco_95_PlayerMoving.msbt.json', '002_02'): (
        "Bây giờ,{TAG:0e000a0001000000} mặc dù tôi không thể giúp cậu chuyển riêng mình sang hòn đảo khác,"
        "{TAG:0e000a0002000000} {TAG:0e0028002500040000cd0000}nhưng có phải cậu muốn chuyển một người chơi khác đi không?{TAG:0e00000004000000}"
        "{TAG:0e0028000000040000cd0000}Nếu cậu muốn {TAG:0e000000030002000100}bắt đầu thủ tục chuyển dời thay mặt cho một "
        "người chơi khác trên đảo này{TAG:0e00000003000200ffff},{TAG:0e000a0002000000} {TAG:0e0028002400040000cd0000}tôi rất sẵn lòng giúp đỡ."
    ),
    ('SP_rco_95_PlayerMoving.msbt.json', '1001'): (
        "{TAG:0e0028002000040000cd0000}Cậu muốn chuyển sang một hòn đảo khác sao?{TAG:0e000a0002000000} "
        "Tôi biết mọi người sẽ nhớ cậu nhiều lắm đấy..."
    ),
    ('SP_rco_95_PlayerMoving.msbt.json', '1004'): (
        "{TAG:0e0028000000040000cd0000}Tôi hiểu rồi.{TAG:0e000a0002000000} Trong trường hợp đó,{TAG:0e000a0001000000} "
        "tôi muốn cậu kiểm tra lại hành trang và nhà cửa thật cẩn thận trước nhé."
    ),
    ('SP_rco_95_PlayerMoving.msbt.json', '1004_00_01'): (
        "Tôi hiểu rồi.{TAG:0e000a0002000000} Trong trường hợp đó,{TAG:0e000a0001000000} tôi muốn cậu chuẩn bị đầy đủ "
        "mọi thứ trước khi khởi hành nhé."
    ),
    ('SP_rco_95_PlayerMoving.msbt.json', '1009'): (
        "{TAG:0e0028002900040000cd0000}Nếu cậu tiếp tục chuyển đi,{TAG:0e000a0002000000} {TAG:0e000000030002000100}toàn bộ "
        "đồ đạc trong nhà của cậu{TAG:0e00000003000200ffff} sẽ được chuyển cùng cậu sang hòn đảo mới."
    ),

    # SP_rco_99_Select
    ('SP_rco_99_Select.msbt.json', '010_01'): (
        "Tôi là fan hâm mộ số một của anh ấy!"
    ),
    ('SP_rco_99_Select.msbt.json', '012_02'): (
        "Anh ấy muốn sống ở đây!"
    ),

    # SP_rco_Spot_WherearenGarden
    ('SP_rco_Spot_WherearenGarden.msbt.json', '001_01'): (
        "{TAG:0e0028002900040000cd0000}Tốt lắm, {TAG:0e000a0002000000}bây giờ cậu sẽ là người chỉ huy buổi thiết kế này đấy, "
        "{TAG:0e006e0001000000}!{TAG:0e000a00000002002800}{TAG:0e00000004000000}{TAG:0e0028002200040000cd0000}Hãy thể hiện tài năng ma thuật của cậu đi nào!"
    ),
    ('SP_rco_Spot_WherearenGarden.msbt.json', '003_04'): (
        "{TAG:0e0028001a00040000cd0000}Ồ...{TAG:0e006e0000000000}{TAG:0e000a00000002002800} {TAG:0e0028000b00040000cd0000}"
        "Tôi vừa ngó qua căn phòng bên kia, và {TAG:0e0028001200040000cd0000}có vẻ như đồ đạc chất hơi bị chật chội quá đấy.{TAG:0e00000004000000}"
        "{TAG:0e0028000b00040000cd0000}Tôi không muốn làm tăng khối lượng công việc của cậu đâu, nhưng cậu có thể vui lòng dọn dẹp "
        "cho ngăn nắp hơn được không?{TAG:0e000a0001000000} {TAG:0e0028000600040000cd0000}Như vậy thì ở đây sẽ thoải mái hơn nhiều đấy!"
    ),
    ('SP_rco_Spot_WherearenGarden.msbt.json', '007'): (
        "{TAG:0e0028001400040000cd0000}Cậu vẫn luôn đáng tin cậy như mọi khi đúng không nào,{TAG:0e000a0002000000} "
        "{TAG:0e006e0001000000}?{TAG:0e000a00000002002800}{TAG:0e00000004000000}{TAG:0e0028002200040000cd0000}Một lần nữa "
        "xin cảm ơn tất cả những nỗ lực tuyệt vời mà cậu đã dành cho tôi nhé!"
    ),
    ('SP_rco_Spot_WherearenGarden.msbt.json', '020'): (
        "Tôi hiểu rồi.{TAG:0e000a0002000000} {TAG:0e0028000200040000cd0000}À, nếu cậu đã ở đây rồi, sao không cứ tự nhiên "
        "như ở nhà mình nhỉ, hm?"
    ),
    ('SP_rco_Spot_WherearenGarden.msbt.json', '111_01'): (
        "{TAG:0e0028001b00040000cd0000}{TAG:0e000a0002000000}Ồ!{TAG:0e000a0002000000} Tôi nghe nói cậu thỉnh thoảng rất hay "
        "ghé thăm khách hàng.{TAG:0e000a00000002002800} {TAG:0e0028001600040000cd0000}Cậu quả là người có khiếu chăm sóc khách hàng bẩm sinh đấy!"
    ),
    ('SP_rco_Spot_WherearenGarden.msbt.json', '124_01'): (
        "Vậy thì tốt rồi!{TAG:0e000a0001000000} Tôi biết cậu vẫn còn nhiều việc phải làm,{TAG:0e000a0001000000} "
        "{TAG:0e0028002200040000cd0000}nên tôi để cậu tiếp tục làm việc nhé."
    ),

    # SP_rco_Spot_WherearenMainField
    ('SP_rco_Spot_WherearenMainField.msbt.json', '002'): (
        "{TAG:0e0028002500040000cd0000}Cậu đã làm được những điều thật phi thường cho ngôi nhà nghỉ dưỡng của tôi."
        "{TAG:0e000a0002000000} {TAG:0e0028000600040000cd0000}Tôi luôn biết là cậu sẽ làm được mà.{TAG:0e00000004000000}"
        "{TAG:0e0028000000040000cd0000}Vâng, vâng!{TAG:0e000a0001000000} Cậu đã cống hiến hết mình, nên giờ đến lượt tôi."
        "{TAG:0e000a0002000000} {TAG:0e0028002200040000cd0000}Món quà này là dành cho cậu đấy!"
    ),

    # SP_rco_Spot_WherearenOrder
    ('SP_rco_Spot_WherearenOrder.msbt.json', '003'): (
        "{TAG:0e0028002000040000cd0000}Ồ!{TAG:0e000a0002000000} Tôi chưa chuẩn bị tinh thần cho việc này đâu đấy.{TAG:0e00000004000000}"
        "{TAG:0e0028000000040000cd0000}Đến giờ thì cậu và tôi cũng đã hiểu nhau khá rõ rồi.{TAG:0e000a0002000000} "
        "{TAG:0e0028002400040000cd0000}Cậu thấy thế nào, hm?"
    ),

    # SP_PublicAnnouncement_00_Rco
    ('SP_PublicAnnouncement_00_Rco.msbt.json', '041_03'): (
        "{TAG:0e00640008000000}{TAG:0e0028000700040000cd0000}Hôm nay là {TAG:0e000000030002000100}Ngày Thỏ Bunny Day"
        "{TAG:0e00000003000200ffff}!{TAG:0e000a00000002002800}{TAG:0e0028000200040000cd0000} Hơn thế nữa,{TAG:0e000a0002000000} "
        "chúng ta còn có một vị khách đặc biệt{TAG:0e000a0001000000} đã lặn lội đường xa đến đây ăn mừng cùng chúng ta. "
        "Tôi hy vọng mọi người sẽ ghé qua quảng trường {TAG:0e0028002200040000cd0000}để chào đón ông ấy nhé.{TAG:0f0064000800}"
    ),
    ('SP_PublicAnnouncement_00_Rco.msbt.json', '048_03_01'): (
        "{TAG:0e00640008000000}{TAG:0e0028002500040000cd0000}{TAG:0e000000030002000300}Timmy{TAG:0e00000003000200ffff}"
        "{TAG:0e000a0001000000} vừa báo cho tôi biết cháu nó đã bắt đầu bày bán {TAG:0e000000030002000100}cây giống bí ngô"
        "{TAG:0e00000003000200ffff},{TAG:0e000a0001000000} nên mọi người hãy ghé qua nhé, cháu nó có thể giúp các bạn"
        "{TAG:0e006e0000000000}{TAG:0e000a0001000000}{TAG:0e0028002400040000cd0000}bắt tay vào{TAG:0e000a0001000000} "
        "trồng thử một ít!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Cháu nó cũng nhắn là cửa hàng đang có "
        "{TAG:0e000000030002000100}kẹo Halloween{TAG:0e00000003000200ffff} nữa đấy.{TAG:0e000a0001000000} Khi ghé thăm, "
        "đừng quên mua dự trữ cho đêm hội Halloween nhé!{TAG:0e00000004000000}{TAG:0e0028000500040000cd0000}Các bạn không thể lường trước được"
        "{TAG:0e000a0001000000} những trò nghịch ngợm ma quái đêm Halloween cần dùng đến kẹo để hóa giải đâu đấy. "
        "{TAG:0e000a0001000000}{TAG:0e0028000600040000cd0000}Ôi!{TAG:0f0064000800}"
    ),
    ('SP_PublicAnnouncement_00_Rco.msbt.json', '049_00_02'): (
        "{TAG:0e00640008000000}Đã quá nửa đêm rồi,{TAG:0e000a0001000000} {TAG:0e0028000700040000cd0000}và tôi hy vọng "
        "mọi người đã có một ngày {TAG:0e000000030002000100}Toy Day{TAG:0e00000003000200ffff} thật trọn vẹn và ấm áp.{TAG:0f0064000800}"
    ),
    ('SP_PublicAnnouncement_00_Rco.msbt.json', '049_01'): (
        "{TAG:0e00640008000000}{TAG:0e0028002500040000cd0000}Tôi nghe nói có một nhân vật đặc biệt sẽ ghé thăm đảo để phát quà."
        "{TAG:0e000a0002000000} {TAG:0e0028002200040000cd0000}Nếu gặp ông ấy, hãy gửi lời chào từ tôi nhé!{TAG:0f0064000800}"
    ),
    ('SP_PublicAnnouncement_00_Rco.msbt.json', '102_01'): (
        "{TAG:0e00640008000000}{TAG:0e0028002500040000cd0000}Tôi mong các bạn sẽ cho {TAG:0e00320011001e000f0000cd0600680069006d00060068006500720008007400680065006d00}"
        "thật nhiều lời khuyên bổ ích về cuộc sống trên đảo nhé!{TAG:0e0028000200040000cd0000}{TAG:0f0064000800}"
    ),
    ('SP_PublicAnnouncement_00_Rco.msbt.json', '614_01'): (
        "{TAG:0e00640008000000}{TAG:0e0028002b00040000cd0000}Những ngày tuyết rơi thế này quả thực khiến chúng ta lạnh buốt "
        "đến tận xương tủy...{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Thế nhưng ngắm nhìn "
        "những {TAG:0e000000030002000100}bông tuyết{TAG:0e00000003000200ffff} bay lượn trong gió thì thật êm đềm và thích mắt!"
        "{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Nếu chưa làm, các bạn hãy mang theo một chiếc {TAG:0e000000030002000100}vợt"
        "{TAG:0e00000003000200ffff} ra ngoài và thử nhẹ nhàng vớt những bông tuyết đó lên nhé.{TAG:0e0028000200040000cd0000}{TAG:0f0064000800}"
    ),
    ('SP_PublicAnnouncement_00_Rco.msbt.json', '615'): (
        "{TAG:0e00640008000000}{TAG:0e0028002b00040000cd0000}Hôm nay lại là một ngày giá rét buốt thấu xương nữa rồi..."
        "{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Nhưng đây lại là thời tiết hoàn hảo "
        "để chúng ta cùng đắp một {TAG:0e000000030002000100}Người tuyết Snowboy{TAG:0e00000003000200ffff} thân thiện cho hòn đảo!"
        "{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Khi tuyết phủ dày bên ngoài, thỉnh thoảng các bạn có thể bắt gặp "
        "những viên tuyết lăn tròn khi đi dạo quanh đảo.{TAG:0e0028000000040000cd0000}{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}"
        "Cứ tiếp tục lăn cho chúng lớn dần lên, rồi đặt viên nọ lên viên kia, là các bạn sẽ tạo ra một chú {TAG:0e000000030002000100}Người tuyết Snowboy"
        "{TAG:0e00000003000200ffff} tuyệt đẹp đấy!{TAG:0f0064000800}"
    ),
}

def run():
    modified_files = set()
    total_changes = 0

    for root, _, files in os.walk(BASE_DIR):
        for f in files:
            if not f.endswith('.msbt.json'):
                continue
            fpath = os.path.join(root, f)
            with open(fpath, 'r', encoding='utf-8') as fp:
                data = json.load(fp)
            
            dirty = False
            entries = data.get('entries', [])
            for e in entries:
                lbl = e.get('label')
                key = (f, lbl)
                if key in REWRITES:
                    new_dst = REWRITES[key]
                    src_tags = extract_tags(e.get('src', ''))
                    dst_tags = extract_tags(new_dst)
                    
                    if src_tags != dst_tags:
                        print(f"WARNING: Tag mismatch for {key}:")
                        print(f"  SRC tags: {src_tags}")
                        print(f"  NEW tags: {dst_tags}")
                    
                    if e.get('dst') != new_dst:
                        e['dst'] = new_dst
                        dirty = True
                        total_changes += 1
            
            if dirty:
                with open(fpath, 'w', encoding='utf-8') as fp:
                    json.dump(data, fp, ensure_ascii=False, indent=2)
                modified_files.add(fpath)

    print(f"Tom Nook clean master: Modified {len(modified_files)} files, updated {total_changes} entries.")

if __name__ == '__main__':
    run()
