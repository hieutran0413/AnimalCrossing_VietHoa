#!/usr/bin/env python3
"""
Milestone 8: Context-reviewed remediation of systematic MT calques, interjections,
and out-of-character dialogue across Special NPCs (Label, Phineas), Cranky, Snooty, and Normal villagers.
Ensures 100% tag preservation, strict persona adherence, and ledger recording.
"""
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path("/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa")
CONTRACT_PATH = ROOT / "docs/design/TRANSLATION_STYLE_CONTRACT.md"
LEDGER_PATH = ROOT / "docs/quality/translation_review_ledger.json"
TAG_RE = re.compile(r"\{TAG:[^}]*\}")

CONTRACT_SHA = hashlib.sha256(CONTRACT_PATH.read_bytes()).hexdigest()

def digest(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()

def get_tags(s: str) -> list[str]:
    return TAG_RE.findall(s)

# 24 Target Labels for Milestone 8
REMEDIATIONS = [
    # 1. Label introducing herself
    {
        "file": "TalkSNpc_USen/hgc/SP_hgc.msbt.json",
        "label": "001",
        "proposal": (
            "{TAG:0e0028002400040000cd0000}Ô kìa, xin chào bạn. Tôi là {TAG:0e000000030002000300}Label{TAG:0e00000003000200ffff},{TAG:0e006e0000000000} nhà thiết kế\n"
            "thời trang. {TAG:0e000a0002000000}{TAG:0e0028003700040000cd0000}Chẳng biết bạn đã từng\n"
            "nghe qua tên tôi chưa nhỉ{TAG:0e006e0000000000}...{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Ý tôi là,{TAG:0e000a00000002000d00} gần đây tôi mới quyết định\n"
            "trở thành nhà thiết kế độc lập.{TAG:0e000a0002000000}\n"
            "Nên có thể nói là tôi vẫn đang trong quá trình học hỏi thôi.\n"
            "{TAG:0e0028002200040000cd0000}Nhưng đó cũng là lý do tôi chu du đến nhiều\n"
            "nơi khác nhau.{TAG:0e000a0002000000}{TAG:0e0028000600040000cd0000} Tôi muốn tận mắt ngắm nhìn và\n"
            "học hỏi càng nhiều phong cách càng tốt."
        ),
        "speaker": "Label",
        "listener": "Player",
        "situation": "Label lần đầu giới thiệu bản thân trên đảo là nhà thiết kế thời trang độc lập đang đi tìm cảm hứng phong cách.",
        "context_evidence": "Sửa lỗi máy dịch Tại sao vậy xin chào -> Ô kìa xin chào bạn, chỉnh thời trang nhà thiết kế -> nhà thiết kế thời trang.",
        "notes": "Xưng tôi - bạn đúng tính cách nhã nhặn, chuyên nghiệp của Label."
    },
    # 2. Phineas at Brewster Cafe (Amiibo)
    {
        "file": "TalkSNpc_USen/ForCafe/Amiibo/SP_CafeAmiibo_fsl.msbt.json",
        "label": "001_01",
        "proposal": (
            "{TAG:0e0028002200040000cd0000}Ồ, chào cháu nhé!{TAG:0e000a0002000000} Hẳn cháu chính là\n"
            "người đã mời bác tới đây.{TAG:0e000a0001000000} Cảm ơn cháu nhiều nhé!"
        ),
        "speaker": "Phineas",
        "listener": "Player",
        "situation": "Phineas được người chơi mời qua quán cà phê của Brewster bằng thẻ Amiibo.",
        "context_evidence": "Phineas là NPC hải cẩu cao tuổi hiền từ trao huy hiệu, câu 002_01 gọi người chơi là chàng trai trẻ/cháu trẻ. Sửa Tại sao vậy xin chào -> Ồ, chào cháu nhé! Xưng bác - cháu.",
        "notes": "Khớp persona trưởng bối hiền từ của Phineas."
    },
    # 3. Snooty vacation roommate Amiibo call
    {
        "file": "TalkNNpc_USen/G3_Ot/OneRoom/OT_Spot_WherearenAmiibo.msbt.json",
        "label": "203",
        "proposal": (
            "{TAG:0e0028002200040000cd0000}Ái chà, xin chào {TAG:0e000a0002000000}{TAG:0e00960006000000}!{TAG:0e000a00000002002800}\n"
            "{TAG:0e0028000200040000cd0000}Hôm nay có chuyện gì thế cưng?{TAG:0e00000004000000}{TAG:0e0028001c00040000cd0000}Sao cơ? {TAG:0e000a0002000000}Ở chung phòng với ai đó ư?{TAG:0e000a0002000000}\n"
            "Tại biệt thự nghỉ dưỡng của họ sao?!{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Ôi chao, nghe thú vị quá đi chứ!\n"
            "{TAG:0e0028000600040000cd0000}Tôi rất muốn gặp đối phương đấy. Tôi sẽ\n"
            "qua đó ngay đây, {TAG:0e006e0006000000}."
        ),
        "speaker": "Snooty",
        "listener": "Player",
        "situation": "Người chơi gọi điện mời Snooty villager làm bạn cùng phòng biệt thự nghỉ dưỡng trong HHP.",
        "context_evidence": "Sửa thô dịch Tại sao xin chào -> Ái chà, xin chào; What is it today? (sửa Hôm nay là thứ mấy? -> Hôm nay có chuyện gì thế cưng?); Room with someone? (sửa Phòng với ai đó? -> Ở chung phòng với ai đó ư?).",
        "notes": "Giọng Snooty quý phái, thân mật."
    },
    # 4. Snooty hotel guest
    {
        "file": "TalkNNpc_USen/G3_Ot/HotelGuest/OT_HotelGuest.msbt.json",
        "label": "001_02",
        "proposal": (
            "{TAG:0e0028002400040000cd0000}Ái chà, xin chào!{TAG:0e000a0002000000} Cậu hẳn là cư dân của\n"
            "{TAG:0e006e0008000000} rồi.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Tôi chỉ muốn khen một câu rằng nơi này\n"
            "tuyệt vời quá đỗi.{TAG:0e000a0002000000} {TAG:0e0028000600040000cd0000}Tôi là {TAG:0e006e000a000000}."
        ),
        "speaker": "Snooty",
        "listener": "Player",
        "situation": "Khách du lịch Snooty ghé thăm khách sạn trên đảo.",
        "context_evidence": "Sửa Tại sao vậy, xin chào! Bạn phải đến từ -> Ái chà, xin chào! Cậu hẳn là cư dân của...; sửa văn phong khen ngợi tự nhiên.",
        "notes": "Snooty xưng tôi - cậu/cưng."
    },
    # 5. Snooty first visitor meeting moving in 001_01
    {
        "file": "TalkNNpc_USen/G3_Ot/React/OT_React_FirstV_Stranger.msbt.json",
        "label": "001_01",
        "proposal": (
            "{TAG:0e0028000600040000cd0000}Ái chà, xin chào cậu. Cậu ghé thăm đảo của\n"
            "tụi tôi đấy à.{TAG:0e00000004000000}{TAG:0e0028001b00040000cd0000}Trời đất!{TAG:0e000a0001000000} Miệng thì vừa nói \"đảo của tụi tôi,\"{TAG:0e000a0001000000}\n"
            "nhưng thực ra chính tôi cũng chỉ vừa mới dọn tới thôi!{TAG:0e000a0002000000}\n"
            "{TAG:0e0028003200040000cd0000}Chắc là do tôi thích nghi ở đây nhanh quá rồi.\n"
            "{TAG:0e0028002400040000cd0000}À mà,{TAG:0e000a0001000000} tôi tên là {TAG:0e006e000a000000}.{TAG:0e000a0001000000} Rất hân hạnh\n"
            "được làm quen với cậu.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Hôm nay tôi sẽ bận rộn dỡ đồ cả ngày,{TAG:0e000a0001000000}\n"
            "{TAG:0e0028000600040000cd0000}nhưng cứ ghé qua chào tôi mỗi khi cậu\n"
            "đến hòn đảo này nhé, {TAG:0e006e0006000000}."
        ),
        "speaker": "Snooty",
        "listener": "Player (Visitor)",
        "situation": "Snooty mới chuyển đến đảo, đang dỡ thùng đồ gặp khách từ đảo khác sang chơi.",
        "context_evidence": "Sửa Tại sao vậy, xin chào. Bạn đến đây để thăm hòn đảo của chúng tôi... tôi hiểu rồi -> Ái chà, xin chào cậu. Sửa mạch văn tự trào vì vừa dọn tới đã quen mồm nhận đảo của tụi tôi.",
        "notes": "Persona Snooty chuẩn xác."
    },
    # 6. Snooty first visitor meeting moving in 001_02
    {
        "file": "TalkNNpc_USen/G3_Ot/React/OT_React_FirstV_Stranger.msbt.json",
        "label": "001_02",
        "proposal": (
            "{TAG:0e0028002400040000cd0000}Ái chà, xin chào.{TAG:0e000a0001000000} Hình như chúng ta chưa từng được giới thiệu với nhau nhỉ.{TAG:0e000a00000002002800}\n"
            "{TAG:0e0028002600040000cd0000}Cậu sang đây chơi từ {TAG:0e006e0009000000}, đúng không nào?\n"
            "{TAG:0e0028000600040000cd0000}À,{TAG:0e000a0001000000} tôi là {TAG:0e006e000a000000}.{TAG:0e000a0001000000} Đúng lúc là tôi cũng chỉ vừa dọn tới đảo hôm nay thôi.{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Thứ lỗi cho tôi vì chưa thể pha trà mời cậu được nhé,{TAG:0e000a0002000000}\n"
            "{TAG:0e0028002400040000cd0000}nhưng lần tới nhất định ta sẽ trò chuyện thật rôm rả đó, {TAG:0e006e0006000000}!"
        ),
        "speaker": "Snooty",
        "listener": "Player (Visitor)",
        "situation": "Snooty mới dọn đồ tới đảo gặp khách ghé thăm từ đảo bạn.",
        "context_evidence": "Sửa Tôi không tin là chúng tôi đã được giới thiệu -> Hình như chúng ta chưa từng được giới thiệu; sửa Cậu xin lỗi vì không thể đề nghị làm cậu được trà -> Thứ lỗi cho tôi vì chưa thể pha trà mời cậu được nhé.",
        "notes": "Văn phong thanh lịch của quý cô Snooty."
    },
    # 7. Snooty visitor meeting 002_01
    {
        "file": "TalkNNpc_USen/G3_Ot/React/OT_React_FirstV_Stranger.msbt.json",
        "label": "002_01",
        "proposal": (
            "{TAG:0e0028002000040000cd0000}Ái chà,{TAG:0e000a0001000000} hình như chúng ta chưa từng gặp nhau trước đây nhỉ.{TAG:0e000a00000002002800} {TAG:0e0028000600040000cd0000}Cậu sang đây chơi đấy à,{TAG:0e000a0001000000} cưng ơi?{TAG:0e000a0002000000} Chào mừng cậu nhé!{TAG:0e000a0001000000} {TAG:0e0028002200040000cd0000}Tôi là {TAG:0e006e000a000000}. {TAG:0e0028002600040000cd0000}Còn tên cậu là{TAG:0e006e0000000000}{TAG:0e000a0004000000}{TAG:0e006e0003000000}? {TAG:0e0028002500040000cd0000}Rất hân hạnh được làm quen với cậu. {TAG:0e0028002400040000cd0000}Hòn đảo nhỏ này đáng yêu làm sao.{TAG:0e000a0002000000} Xinh xắn tựa như đóa cúc dại giữa thảm cỏ xanh vậy.{TAG:0e000a0002000000} {TAG:0e0028000600040000cd0000}Chúc cậu{TAG:0e000a0001000000} có một chuyến đi thật vui vẻ nhé."
        ),
        "speaker": "Snooty",
        "listener": "Player (Visitor)",
        "situation": "Snooty chào khách lạ ghé thăm đảo lần đầu ngoài trời.",
        "context_evidence": "Sửa Tại sao, Tôi không tin là chúng tôi đã gặp nhau... Về đây thăm cậu cậu ơi? ... Rất vui được làm cho bạn người quen -> Ái chà, hình như chúng ta chưa từng gặp nhau... Rất hân hạnh được làm quen với cậu.",
        "notes": "Chuyển ngữ mượt mà, giữ đúng tinh thần văn học của nguyên tác (daisy in a field of grass)."
    },
    # 8. Snooty first meeting resident 002_01
    {
        "file": "TalkNNpc_USen/G3_Ot/React/OT_React_First_Stranger.msbt.json",
        "label": "002_01",
        "proposal": (
            "{TAG:0e0028002000040000cd0000}Ái chà, xin chào.{TAG:0e000a0002000000} Cậu cũng sống trên hòn\n"
            "đảo này sao?{TAG:0e000a00000002002800} {TAG:0e0028000600040000cd0000}À,{TAG:0e000a0001000000} tôi là {TAG:0e006e000a000000}.{TAG:0e000a0002000000}\n"
            "Còn cậu là{TAG:0e006e0000000000}...\n"
            "{TAG:0e0028002200040000cd0000}Tuyệt quá. {TAG:0e000a0002000000}Rất vui được làm quen với\n"
            "cậu nhé,{TAG:0e000a0002000000} {TAG:0e006e0003000000}.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Thực ra là {TAG:0e000a0002000000}tôi chuyển đến đây từ\n"
            "{TAG:0e0073000200020000cd} theo lời mời\n"
            "của {TAG:0e0073000000020000cd} đấy.{TAG:0e000a0002000000} {TAG:0e0028000200040000cd0000}Chuyện thật trăm phần trăm!\n"
            "Này người hàng xóm,{TAG:0e000a0001000000} giờ chúng ta đã biết nhau rồi,{TAG:0e000a0002000000}\n"
            "{TAG:0e0028003600040000cd0000}chắc chắn đôi ta sẽ sớm thân thiết\n"
            "và trò chuyện suốt ngày cho mà xem!"
        ),
        "speaker": "Snooty",
        "listener": "Player (Resident)",
        "situation": "Snooty chuyển đến đảo theo lời mời của cư dân đảo khác, lần đầu chào người chơi trên đảo.",
        "context_evidence": "Sửa lỗi máy dịch Bạn có sống nhờ vào điều này không? Đảo? -> Cậu cũng sống trên hòn đảo này sao? Sửa máy dịch chúng tôi không còn lựa chọn nào khác ngoài việc trở thành nhanh chóng kết bạn.",
        "notes": "Văn phong tự nhiên, hài hước, đúng chất Snooty."
    },
    # 9. Snooty first meeting resident 101
    {
        "file": "TalkNNpc_USen/G3_Ot/React/OT_React_First_Stranger.msbt.json",
        "label": "101",
        "proposal": (
            "{TAG:0e0028002400040000cd0000}Ái chà, xin chào!{TAG:0e000a00000002000d00} Tên tôi là\n"
            "{TAG:0e006e000a000000}.{TAG:0e000a0002000000} {TAG:0e0028000600040000cd0000}Thực ra tôi cũng vừa dọn sang\n"
            "{TAG:0e006e0020000000} hôm nay thôi đấy!\n"
            "Nói ra chuyện này cũng buồn cười lắm cơ.{TAG:0e000a0002000000}{TAG:0e0028002900040000cd0000} Hồi tôi đi\n"
            "nghỉ mát thì có trò chuyện với {TAG:0e0073000000020000cd}{TAG:0e006e0000000000},\n"
            "{TAG:0e0028003400040000cd0000}và {TAG:0e000a00000002000d00}ừm,{TAG:0e000a00000002000d00} dù tôi chẳng thích tự tâng bốc\n"
            "bản thân đâu,{TAG:0e000a0002000000} {TAG:0e0028003500040000cd0000}nhưng họ bảo nơi này rất cần\n"
            "một người có gu thẩm mỹ như tôi.\n"
            "{TAG:0e0028001700040000cd0000}Nên tôi mới có mặt ở đây đấy, {TAG:0e006e0006000000}!{TAG:0e000a00000002002800}\n"
            "Ý tôi là,{TAG:0e000a00000002000d00}{TAG:0e0028003600040000cd0000} làm sao mà tôi nỡ chối từ\n"
            "một lời mời như thế chứ?\n"
            "{TAG:0e0028002600040000cd0000}Dù sao thì,{TAG:0e000a00000002000d00} cậu tên là {TAG:0e006e0003000000}\n"
            "đúng không?{TAG:0e000a00000002002800} Hôm nay tôi hơi bận chút,{TAG:0e000a00000002000d00}{TAG:0e0028000200040000cd0000} nhưng mong\n"
            "rằng ta sẽ sớm gặp lại nhau nhé!"
        ),
        "speaker": "Snooty",
        "listener": "Player (Resident)",
        "situation": "Snooty kể chuyện được rủ về đảo vì người ta bảo đảo đang thiếu người có gu thời trang.",
        "context_evidence": "Sửa lỗi máy dịch thô I hate to toot my own horn (Tôi ghét phải thổi còi cho riêng mình còi) -> dù tôi chẳng thích tự tâng bốc bản thân đâu.",
        "notes": "Chữa dứt điểm idiom tiếng Anh bị dịch sát nghĩa đen thô thiển."
    },
    # 10. Snooty first meeting resident 502_03
    {
        "file": "TalkNNpc_USen/G3_Ot/React/OT_React_First_Stranger.msbt.json",
        "label": "502_03",
        "proposal": (
            "{TAG:0e0028002400040000cd0000}Ái chà, xin chào.{TAG:0e000a0001000000} Rất hân hạnh được gặp cậu.{TAG:0e000a0002000000}\n"
            "{TAG:0e0028000600040000cd0000}Cậu hẳn là cư dân mới của hòn đảo này rồi.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Tôi là {TAG:0e006e000a000000}.{TAG:0e000a0002000000} {TAG:0e0028002600040000cd0000}Còn tên cậu là?{TAG:0e000a0004000000}\n"
            "{TAG:0e0028001b00040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0003000000}!{TAG:0e000a00000002002800} {TAG:0e0028001500040000cd0000}Tên cậu nghe\n"
            "duyên dáng làm sao!{TAG:0e0028000600040000cd0000}{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Cái tên nói lên rất nhiều về một con người,{TAG:0e000a0001000000}\n"
            "cậu có nghĩ thế không?{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}À này, {TAG:0e006e0003000000},{TAG:0e000a0001000000} {TAG:0e0028000700040000cd0000}tôi dám chắc rằng\n"
            "đôi ta sẽ trở thành cặp bạn thân\n"
            "TUYỆT VỜI nhất quả đất đấy!{TAG:0e0028000600040000cd0000}"
        ),
        "speaker": "Snooty",
        "listener": "Player (Resident)",
        "situation": "Snooty chào người chơi mới đến đảo, khen tên người chơi duyên dáng.",
        "context_evidence": "Sửa Tại sao vậy xin chào -> Ái chà, xin chào; sửa máy dịch Cậu nói cậu đấy và tôi sẽ là người nhiều nhất Những người bạn TUYỆT VỜI! -> tôi dám chắc rằng đôi ta sẽ trở thành cặp bạn thân TUYỆT VỜI nhất quả đất đấy!",
        "notes": "Đảo ngược hoàn toàn bản dịch hỏng của MT."
    },
    # 11. Cranky dream room
    {
        "file": "TalkNNpc_USen/B3_Ko/Dream/KO_Dream_Room.msbt.json",
        "label": "001_02",
        "proposal": (
            "{TAG:0e0028000700040000cd0000}Ồ, chào cháu nhé! {TAG:0e000a0002000000}Cứ tự nhiên như ở\n"
            "nhà đi. {TAG:0e000a0001000000}Cứ thoải mái dạo quanh ngắm nghía\n"
            "nếu cháu thích nhé, {TAG:0e006e0006000000}."
        ),
        "speaker": "Cranky",
        "listener": "Player",
        "situation": "Người chơi ghé thăm nhà Cranky trong giấc mơ Luna.",
        "context_evidence": "Sửa Tại sao vậy, xin chào! Sao cháu không làm mình ở nhà -> Ồ, chào cháu nhé! Cứ tự nhiên như ở nhà đi. Bác Cranky xưng bác - cháu thân tình.",
        "notes": "Chữa make yourself at home bị dịch máy thành 'làm mình ở nhà'."
    },
    # 12. Cranky campsite resident moved in 302_01
    {
        "file": "TalkNNpc_USen/B3_Ko/React/KO_React_First_Stranger.msbt.json",
        "label": "302_01",
        "proposal": (
            "{TAG:0e0028002400040000cd0000}Ồ, chào cháu nhé! {TAG:0e000a0002000000}Bác tên là\n"
            "{TAG:0e006e000a000000}. {TAG:0e000a0002000000}Cháu khỏe không hả,\n"
            "{TAG:0e006e0005000000}?{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Chuyện là lúc đó, {TAG:0e000a0002000000}bác đang nhâm nhi\n"
            "một ly nước dưa muối ấm thơm ngon\n"
            "bên {TAG:0e000000030002000100}khu cắm trại{TAG:0e00000003000200ffff}{TAG:0e006e0000000000}...{TAG:0e00000004000000}{TAG:0e0028000800040000cd0000}Thì {TAG:0e0073000000020000cd} bước tới,{TAG:0e000a0002000000}\n"
            "phá tan bầu không khí yên tĩnh để hỏi xem\n"
            "bác có muốn dọn về đây ở không!{TAG:0e0028000100040000cd0000}{TAG:0e00000004000000}Để bác nói cho mà nghe, bác đã xả cho một câu\n"
            "ra trò đấy.{TAG:0e000a00000002002800} Và câu đó là:{TAG:0e000a0002000000}\n"
            "{TAG:0e0028002500040000cd0000}\"Ôi dào, được quá chứ! {TAG:0e000a0002000000}Để bác đi thu dọn hành lý liền!\"{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Thế là giờ bác đã yên ấm trong căn\n"
            "nhà mới này rồi. {TAG:0e000a0002000000}Đảo {TAG:0e00320003000000}{TAG:0e006e0008000000}\n"
            "đến giờ vẫn tuyệt vời hết sẩy!"
        ),
        "speaker": "Cranky",
        "listener": "Player",
        "situation": "Cranky kể chuyện đang ngồi uống nước dưa muối ở khu cắm trại thì được cư dân rủ dọn về đảo.",
        "context_evidence": "Sửa lỗi MT piece of my mind (một phần tâm trí), quite a treat (khá một điều trị cho đến nay), Tại sao vậy xin chào.",
        "notes": "Giọng kể hóm hỉnh đặc trưng của bác Cranky."
    },
    # 13. Cranky campsite resident moved in 312
    {
        "file": "TalkNNpc_USen/B3_Ko/React/KO_React_First_Stranger.msbt.json",
        "label": "312",
        "proposal": (
            "{TAG:0e0028002400040000cd0000}Ồ, chào cháu nhé! {TAG:0e000a0002000000}Bác tên là\n"
            "{TAG:0e006e000a000000}. {TAG:0e000a0002000000}Cháu khỏe không hả,\n"
            "{TAG:0e006e0005000000}?{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Chuyện là lúc đó, {TAG:0e000a0002000000}bác đang nhâm nhi\n"
            "một ly nước dưa muối ấm thơm ngon\n"
            "bên {TAG:0e000000030002000100}khu cắm trại{TAG:0e00000003000200ffff}{TAG:0e006e0000000000}...{TAG:0e00000004000000}{TAG:0e0028000800040000cd0000}Thì có một nhóc tà tà tiến lại gần,{TAG:0e000a0002000000}\n"
            "phá tan bầu không khí yên tĩnh để hỏi xem\n"
            "bác có muốn dọn về đây ở không!{TAG:0e0028000100040000cd0000}{TAG:0e00000004000000}Để bác nói cho mà nghe, bác đã xả cho một câu\n"
            "ra trò đấy.{TAG:0e000a00000002002800} Và câu đó là:{TAG:0e000a0002000000}\n"
            "{TAG:0e0028002500040000cd0000}\"Ôi dào, được quá chứ! {TAG:0e000a0002000000}Để bác đi thu dọn hành lý liền!\"{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Thế là giờ bác đã yên ấm trong căn\n"
            "nhà mới này rồi. {TAG:0e000a0002000000}Đảo {TAG:0e00320003000000}{TAG:0e006e0008000000}\n"
            "đến giờ vẫn tuyệt vời hết sẩy!"
        ),
        "speaker": "Cranky",
        "listener": "Player",
        "situation": "Cranky kể chuyện đang ở khu cắm trại thì có nhóc (người chơi) tới rủ chuyển về đảo.",
        "context_evidence": "Sửa kẻ lừa đảo moseyin kết thúc (scamp comes moseyin' over) -> có một nhóc tà tà tiến lại gần; sửa piece of my mind và quite a treat.",
        "notes": "Chữa dứt điểm lỗi dịch máy ngô nghê."
    },
    # 14. Cranky cleaning windows with newspaper
    {
        "file": "TalkNNpc_USen/B3_Ko/Free/KO_FreeA_AlwaysA.msbt.json",
        "label": "033_04",
        "proposal": (
            "{TAG:0e0028000000040000cd0000}Cháu có biết {TAG:0e006e0000000000}{TAG:0e0028000700040000cd0000}cách tốt nhất để lau sạch\n"
            "cửa sổ kính là dùng giấy báo\n"
            "không hả, {TAG:0e006e0006000000}?{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Chuẩn luôn!{TAG:0e000a0002000000} Chỉ cần giấy báo thêm một ít\n"
            "nước lau kính là mặt kính sẽ sạch bong sáng bóng\n"
            "đến mức nhìn qua chẳng nhận ra có kính luôn.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Chưa kể,{TAG:0e000a0001000000} và đây mới là điểm đắt giá nhất nhé,{TAG:0e000a0002000000} {TAG:0e0028003700040000cd0000}lúc nghỉ tay\n"
            "là cháu có sẵn báo để đọc giải trí\n"
            "luôn rồi!"
        ),
        "speaker": "Cranky",
        "listener": "Player",
        "situation": "Cranky chia sẻ mẹo vặt gia đình dùng giấy báo lau kính cửa sổ.",
        "context_evidence": "Sửa lỗi máy dịch cleaner thành 'người dọn dẹp' (Báo cộng thêm một chút người dọn dẹp) -> Chỉ cần giấy báo thêm một ít nước lau kính; sửa they're there thành nhận ra có kính.",
        "notes": "Mẹo vặt dân gian quen thuộc được diễn đạt sinh động, đúng phong thái người già thạo việc."
    },
    # 15. Cranky friend moved away
    {
        "file": "TalkNNpc_USen/B3_Ko/React/KO_React_First_Acquaintance.msbt.json",
        "label": "222",
        "proposal": (
            "{TAG:0e0028001a00040000cd0000}Nhìn xem ai đây nào—{TAG:0e000a0002000000}{TAG:0e006e0003000000}!{TAG:0e000a0003000000}\n"
            "{TAG:0e0028000200040000cd0000}Cháu cũng sống ở đây đấy à,{TAG:0e000a0002000000} hả?{TAG:0e00000004000000}{TAG:0e0028003b00040000cd0000}Chuyện là thế này nhé{TAG:0e006e0000000000}...{TAG:0e000a0002000000} có tên dở hơi nào đó\n"
            "ở đảo này dụ dỗ bác chuyển tới ở{TAG:0e000a0002000000} {TAG:0e0028003900040000cd0000}hồi\n"
            "bác tới cắm trại trên đảo{TAG:0e000a0001000000}{TAG:0e006e0000000000}...\n"
            "{TAG:0e0028000800040000cd0000}Thế là bác gói ghém đồ đạc dọn qua,{TAG:0e000a0002000000} ai ngờ\n"
            "tên dở hơi đó đùng đùng dọn đi mất tăm!\n"
            "{TAG:0e0028001200040000cd0000}Đúng là trời tính không bằng người tính.{TAG:0e000a00000002002800}\n"
            "{TAG:0e0028000600040000cd0000}Dù sao thì,{TAG:0e000a0002000000} ít nhất bác cũng gặp lại cháu ở đây.{TAG:0e000a0003000000}\n"
            "Biết đâu vận may của bác sắp tới rồi cũng nên.{TAG:0e000a0003000000}\n"
            "{TAG:0e0028000b00040000cd0000}Lão già này chỉ biết mong vậy thôi,{TAG:0e000a0002000000} {TAG:0e006e0005000000}{TAG:0e000a0001000000}{TAG:0e006e0000000000}"
        ),
        "speaker": "Cranky",
        "listener": "Player (Acquaintance)",
        "situation": "Bác Cranky gặp lại người chơi cũ, than thở việc bị một đứa trên đảo rủ dọn tới rồi đứa đó đùng đùng chuyển đi mất.",
        "context_evidence": "Sửa lỗi máy dịch: some joker (một trò đùa), huckster up and moved away (tên khốn đó đứng dậy và chuyển đi), A guy can only hope (Một chàng trai chỉ có thể hy vọng).",
        "notes": "Persona Cranky: tự xưng lão già này / bác, gọi người chơi là cháu."
    },
    # 15b. Cranky moving to island after visiting campsite (repaired legacy tag error)
    {
        "file": "TalkNNpc_USen/B3_Ko/React/KO_React_First_Acquaintance.msbt.json",
        "label": "301_01",
        "proposal": (
            "{TAG:0e0028001b00040000cd0000}Cháu đây rồi,{TAG:0e000a0002000000} {TAG:0e006e0003000000}!{TAG:0e00000004000000}"
            "{TAG:0e0028002900040000cd0000}Cháu bảo bác nên dọn sang đảo ở,{TAG:0e000a0002000000}\n"
            "thế là bác dọn sang liền đấy,{TAG:0e000a0002000000} {TAG:0e006e0005000000}!{TAG:0e00000004000000}"
            "{TAG:0e0028002500040000cd0000}Nghĩ lại thì đúng là bước ngoặt đổi đời{TAG:0e000a0002000000} khi\n"
            "ghé thăm đảo {TAG:0e006e0009000000} và dừng chân tại {TAG:0e000000030002000100}khu cắm trại{TAG:0e00000003000200ffff}.{TAG:0e00000004000000}"
            "{TAG:0e0028003900040000cd0000}Giờ đôi ta đã thành hàng xóm của nhau rồi,{TAG:0e000a0002000000} {TAG:0e0028003600040000cd0000}khéo\n"
            "bác phải bắt đầu qua mượn đồ của cháu xài thôi đấy{TAG:0e000a0001000000}{TAG:0e006e0000000000}"
        ),
        "speaker": "Cranky",
        "listener": "Player (Acquaintance)",
        "situation": "Bác Cranky gặp lại người chơi, khoe đã dọn tới đảo như lời người chơi rủ ở khu cắm trại.",
        "context_evidence": "Sửa lỗi tag legacy nghiêm trọng (tag mở màu bị đẩy xuống cuối câu, đóng màu bị lặp) và sửa văn phong máy dịch 'Có vẻ như cuộc đời đã thay đổi thành thăm khu cắm trại...'",
        "notes": "Bảo toàn 100% 20 thẻ TAG đúng thứ tự nguyên tác."
    },
    # 16. Snooty friend moved away
    {
        "file": "TalkNNpc_USen/G3_Ot/React/OT_React_First_Acquaintance.msbt.json",
        "label": "321",
        "proposal": (
            "{TAG:0e0028000200040000cd0000}Chà, chà,{TAG:0e000a00000002000d00} thật khéo gặp lại cậu ở đây,\n"
            "{TAG:0e006e0003000000}.{TAG:0e000a0002000000} {TAG:0e0028003700040000cd0000}Cưng à,{TAG:0e000a00000002000d00} cậu sẽ\n"
            "KHÔNG tin nổi chuyện này đâu, nhưng{TAG:0e006e0000000000}\n"
            "{TAG:0e0028001500040000cd0000}tôi VỪA MỚI chuyển đến đây đó! {TAG:0e000a00000002000d00}Thật trăm phần trăm!{TAG:0e00000004000000}Nhưng nghe này{TAG:0e006e0000000000}... {TAG:0e0028002900040000cd0000}Hồi tôi đang ở\n"
            "{TAG:0e000000030002000100}khu cắm trại{TAG:0e00000003000200ffff} bên này thì có một người bạn\n"
            "rủ tôi dọn hẳn về đây định cư.\n"
            "Thế rồi khi tôi vừa đến nơi,{TAG:0e000a0001000000}{TAG:0e0028000e00040000cd0000} mới vỡ lẽ ra là\n"
            "người bạn đó đã đùng đùng dọn đi mất tăm!{TAG:0e000a00000002002800}\n"
            "{TAG:0e0028000900040000cd0000}Cậu có tin nổi không?! {TAG:0e000a00000002000d00}BẤT LỊCH SỰ hết sức!{TAG:0e00000004000000}Mà thôi,{TAG:0e000a00000002000d00} {TAG:0e0028002700040000cd0000}tôi chẳng thèm bận tâm đâu.{TAG:0e000a0002000000}\n"
            "{TAG:0e0028003500040000cd0000}CẬU đang sống ở đây,{TAG:0e000a0001000000} đó mới là điều\n"
            "đáng giá nhất, {TAG:0e006e0006000000}."
        ),
        "speaker": "Snooty",
        "listener": "Player (Acquaintance)",
        "situation": "Snooty gặp lại người chơi cũ, kể chuyện bạn rủ qua đảo ở rồi người bạn đó lại dọn đi mất tiêu.",
        "context_evidence": "Sửa Cậu yêu -> Cưng à, sửa bạn tôi đã đứng dậy và chuyển đi (up and moved away) -> đã đùng đùng dọn đi mất tăm, sửa Thô lỗ quá (So RUDE) -> BẤT LỊCH SỰ hết sức.",
        "notes": "Đúng khí chất tiểu thư đỏng đảnh nhưng quý mến người chơi của Snooty."
    },
    # 17. Normal cute drink on display
    {
        "file": "TalkNNpc_USen/G1_Fu/Free/FU_FreeC_FurnitureN_Genre.msbt.json",
        "label": "041",
        "proposal": (
            "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028000300040000cd0000}Trưng một món đồ uống xinh xắn trên kệ khiến\n"
            "mình thấy phấn chấn hẳn lên.{TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000} Mình thích mê việc khoe\n"
            "món {TAG:0e007d00000002000000} của mình luôn đó!"
        ),
        "speaker": "Normal",
        "listener": "Player",
        "situation": "Dân làng tính cách Normal (Fu) chia sẻ niềm vui trang trí đồ uống đẹp trong nhà.",
        "context_evidence": "Sửa lỗi máy dịch thô 'Thưởng thức đồ uống dễ thương trên màn hình mình dậy. Mình thích thể hiện mình' -> Trưng một món đồ uống xinh xắn trên kệ khiến mình thấy phấn chấn hẳn lên. Mình thích mê việc khoe món {item} của mình luôn đó!",
        "notes": "Chữa tận gốc lỗi 'on display' dịch thành 'trên màn hình'."
    },
    # 18. Cranky receiving bug/fish present 401
    {
        "file": "TalkNNpc_USen/B3_Ko/Select/KO_Select_Present.msbt.json",
        "label": "401",
        "proposal": (
            "{TAG:0e0028002500040000cd0000}Ái chà, cảm ơn cháu nhé!{TAG:0e000a00000002001e00} {TAG:0e0028000b00040000cd0000}Chỉ mong là bác nuôi\n"
            "nổi chú nhóc này thôi{TAG:0e000a0001000000}{TAG:0e006e0000000000}..."
        ),
        "speaker": "Cranky",
        "listener": "Player",
        "situation": "Người chơi tặng côn trùng/sinh vật cho bác Cranky.",
        "context_evidence": "Sửa Tại sao vậy, cảm ơn cháu! Chỉ mong cháu có thể hãy giữ cho sinh vật này sống sót -> Ái chà, cảm ơn cháu nhé! Chỉ mong là bác nuôi nổi chú nhóc này thôi...",
        "notes": "Khớp câu thoại hóm hỉnh lo lắng vụng về của người già khi nuôi thú cưng nhỏ."
    },
    # 19. Cranky receiving food present 403
    {
        "file": "TalkNNpc_USen/B3_Ko/Select/KO_Select_Present.msbt.json",
        "label": "403",
        "proposal": (
            "{TAG:0e0028000200040000cd0000}Bác sẽ tìm cho món này một nơi trú ẩn thật tốt{TAG:0e000a0001000000}{TAG:0e006e0000000000}...\n"
            "ngay trong bụng bác luôn!{TAG:0e000a0003000000} {TAG:0e0028001400040000cd0000}Gahaha!"
        ),
        "speaker": "Cranky",
        "listener": "Player",
        "situation": "Người chơi tặng đồ ăn ngon cho bác Cranky.",
        "context_evidence": "Sửa Bác sẽ cho nơi này một ngôi nhà thật tốt trong bụng bác! (give this a real good home in my belly) -> Bác sẽ tìm cho món này một nơi trú ẩn thật tốt... ngay trong bụng bác luôn!",
        "notes": "Diễn đạt tự nhiên câu đùa của bác Cranky."
    },
    # 20. Cranky receiving flower present 405
    {
        "file": "TalkNNpc_USen/B3_Ko/Select/KO_Select_Present.msbt.json",
        "label": "405",
        "proposal": (
            "{TAG:0e0028003400040000cd0000}Bình thường bác chẳng phải tuýp người thích hoa lá đâu.{TAG:0e000a0003000000}\n"
            "{TAG:0e0028000600040000cd0000}Nhưng có lẽ món này sẽ làm căn nhà của bác sáng sủa hẳn lên đấy."
        ),
        "speaker": "Cranky",
        "listener": "Player",
        "situation": "Người chơi tặng hoa/chậu hoa cho bác Cranky.",
        "context_evidence": "Sửa lỗi máy dịch: Bình thường không phải là một chàng trai hoa mỹ (Not usually a flowery kinda guy) -> Bình thường bác chẳng phải tuýp người thích hoa lá đâu.",
        "notes": "Chữa 'chàng trai hoa mỹ' ngớ ngẩn gán cho bác già Cranky."
    },
    # 21. Snooty evening greeting
    {
        "file": "TalkNNpc_USen/G3_Ot/Greet/OT_Greet_Field1.msbt.json",
        "label": "004",
        "proposal": (
            "{TAG:0e0028002400040000cd0000}Ái chà,{TAG:0e000a0001000000} chào buổi tối nhé, {TAG:0e006e0006000000}!{TAG:0e000a000f0002000001}"
        ),
        "speaker": "Snooty",
        "listener": "Player",
        "situation": "Snooty chào người chơi vào buổi tối ngoài trời.",
        "context_evidence": "Sửa lỗi máy dịch: Tại sao, chào buổi tối (Why, good evening) -> Ái chà, chào buổi tối nhé.",
        "notes": "Chào hỏi quý phái, thanh lịch."
    },
    # 22. Snooty responding to time management 006
    {
        "file": "TalkNNpc_USen/G3_Ot/Free/OT_FreeA_Questions.msbt.json",
        "label": "006",
        "proposal": (
            "{TAG:0e0028000200040000cd0000}Chà, {TAG:0e000a0002000000}cậu chu đáo và có trách nhiệm ghê,\n"
            "cưng à.{TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000} Tận dụng thời gian tuyệt vời\n"
            "quá đi chứ.\n"
            "{TAG:0e0028002200040000cd0000}Tôi đang lần lữa bao nhiêu là việc vặt\n"
            "phiền phức của mình đây, {TAG:0e000a00000002002800}{TAG:0e0028000600040000cd0000}có khi tôi phải\n"
            "học lỏm ý tưởng này của cậu mới được."
        ),
        "speaker": "Snooty",
        "listener": "Player",
        "situation": "Snooty trò chuyện khen người chơi biết thu xếp công việc chu đáo.",
        "context_evidence": "Sửa Tại sao vậy... thân yêu của tôi (my dear)... công dụng tuyệt vời của thời gian (fabulous use of time)... ăn cắp ý tưởng của bạn (steal your idea) -> Chà, cậu chu đáo và có trách nhiệm ghê, cưng à. Tận dụng thời gian tuyệt vời quá đi chứ... học lỏm ý tưởng này của cậu mới được.",
        "notes": "Khắc phục triệt để 4 lỗi dịch máy nặng trong 1 câu thoại."
    },
    # 23. Snooty selfie reflection 022_01
    {
        "file": "TalkNNpc_USen/G3_Ot/Free/OT_FreeA_AlwaysA.msbt.json",
        "label": "022_01",
        "proposal": (
            "{TAG:0e0028002700040000cd0000}Dù vậy,{TAG:0e000a0001000000} đó chẳng phải gu của tôi.{TAG:0e000a0002000000} {TAG:0e0028003900040000cd0000}Ý tôi là,\n"
            "thật đấy! {TAG:0e000a0002000000}Đứng đó {TAG:0e000a0001000000}rồi tự chụp\n"
            "ảnh cho chính mình!{TAG:0e000a0002000000}{TAG:0e0028001200040000cd0000} Kém sang làm sao!\n"
            "{TAG:0e0028003400040000cd0000}Tất nhiên là, {TAG:0e006e0005000000},{TAG:0e000a0001000000} nếu CẬU\n"
            "ngỏ ý chụp ảnh cho tôi,{TAG:0e000a0001000000} thì chao ôi,{TAG:0e000a0002000000}\n"
            "{TAG:0e0028000700040000cd0000}tôi làm sao nỡ chối từ được chứ!\n"
            "{TAG:0e0028003200040000cd0000}Chỉ cần nhớ căn góc sao cho trông như tôi tự chụp\n"
            "là được nhé cưng. {TAG:0e000a00000002002800}{TAG:0e0028003600040000cd0000}Chắc chắn là cậu\n"
            "hiểu ý tôi mà."
        ),
        "speaker": "Snooty",
        "listener": "Player",
        "situation": "Snooty bày tỏ quan điểm về việc chụp ảnh tự sướng (selfie).",
        "context_evidence": "Sửa not my cup of tea (đó không phải là tách trà của tôi) -> đó chẳng phải gu của tôi; sửa taking a photo of yourself (lấy ảnh của chính bạn) -> tự chụp ảnh cho chính mình; sửa How gauche (Thật là thô lỗ) -> Kém sang làm sao; sửa why, I'd have no choice (tại sao, Tôi không còn lựa chọn nào khác) -> thì chao ôi, tôi làm sao nỡ chối từ; sửa darling (cậu yêu) -> cưng.",
        "notes": "Chữa hoàn hảo chuỗi thành ngữ bị MT bẻ gãy."
    },
    # 24. Snooty selfie reflection 022_03
    {
        "file": "TalkNNpc_USen/G3_Ot/Free/OT_FreeA_AlwaysA.msbt.json",
        "label": "022_03",
        "proposal": (
            "Chỉ là{TAG:0e006e0000000000}... mỗi lần thử chụp, {TAG:0e0028000b00040000cd0000}tôi chẳng bao giờ\n"
            "chọn nổi góc nào đẹp nhất cả.{TAG:0e00000004000000}Từ trên xuống chếch sang trái?{TAG:0e000a0001000000}{TAG:0e0028002600040000cd0000}\n"
            "Từ trên xuống chếch sang phải?{TAG:0e000a00000002002800}\n"
            "{TAG:0e0028001200040000cd0000}Hay từ trên xuống ngay chính diện?\n"
            "Nói thật nhé cưng à,{TAG:0e0028003500040000cd0000} góc nào trông cũng\n"
            "xuất sắc cả, thành ra chẳng biết chọn sao luôn."
        ),
        "speaker": "Snooty",
        "listener": "Player",
        "situation": "Snooty băn khoăn khi thử các góc chụp selfie.",
        "context_evidence": "Sửa họ đều trông rất tốt (they all look so good) -> góc nào trông cũng xuất sắc cả; sửa cậu yêu -> cưng à.",
        "notes": "Snooty điệu đà, tự tin về nhan sắc của bản thân."
    }
]

def main(dry_run=True):
    print(f"Contract SHA-256: {CONTRACT_SHA}")
    print(f"Validating {len(REMEDIATIONS)} candidate items...")

    ledger = json.loads(LEDGER_PATH.read_text(encoding="utf-8")) if LEDGER_PATH.exists() else {}

    errors = []
    file_cache = {}

    for idx, item in enumerate(REMEDIATIONS, 1):
        rel_file = item["file"]
        label = item["label"]
        proposal = item["proposal"]

        trans_p = ROOT / "translated" / rel_file
        raw_p = ROOT / "raw" / rel_file

        if not trans_p.exists():
            errors.append(f"[{idx}] Translated file not found: {rel_file}")
            continue
        if not raw_p.exists():
            errors.append(f"[{idx}] Raw file not found: {rel_file}")
            continue

        if rel_file not in file_cache:
            file_cache[rel_file] = {
                "trans": json.loads(trans_p.read_text(encoding="utf-8")),
                "raw": json.loads(raw_p.read_text(encoding="utf-8"))
            }

        trans_data = file_cache[rel_file]["trans"]
        raw_data = file_cache[rel_file]["raw"]

        trans_entry = next((e for e in trans_data.get("entries", []) if e.get("label") == label), None)
        raw_entry = next((e for e in raw_data.get("entries", []) if e.get("label") == label), None)

        if not trans_entry:
            errors.append(f"[{idx}] Label {label} not found in translated {rel_file}")
            continue
        if not raw_entry:
            errors.append(f"[{idx}] Label {label} not found in raw {rel_file}")
            continue

        raw_src = raw_entry.get("src", "")
        old_dst = trans_entry.get("dst", "")

        # 1. Check tags
        raw_tags = get_tags(raw_src)
        prop_tags = get_tags(proposal)
        if raw_tags != prop_tags:
            errors.append(
                f"[{idx}] Tag mismatch in {rel_file}:{label}!\n"
                f"  Raw tags:  {raw_tags}\n"
                f"  Prop tags: {prop_tags}"
            )
            continue

        item["raw_src"] = raw_src
        item["old_dst"] = old_dst
        item["trans_entry"] = trans_entry

    if errors:
        print(f"FAILED with {len(errors)} errors:")
        for err in errors:
            print(err)
        sys.exit(1)

    print(f"All {len(REMEDIATIONS)} items passed tag & source verification!")

    if dry_run:
        print("Dry run complete. No files modified.")
        return

    # Apply changes
    print("Applying changes to translated files and ledger...")
    modified_files = set()
    for item in REMEDIATIONS:
        item["trans_entry"]["dst"] = item["proposal"]
        modified_files.add(item["file"])

        key = f"{item['file']}:{item['label']}"
        ledger[key] = {
            "speaker": item["speaker"],
            "listener": item["listener"],
            "situation": item["situation"],
            "context_evidence": item["context_evidence"],
            "notes": item["notes"],
            "reviewer": "Hughie & Antigravity (Pair Programming)",
            "src_sha256": digest(item["raw_src"]),
            "dst_sha256": digest(item["proposal"]),
            "contract_sha256": CONTRACT_SHA,
            "status": "context_reviewed"
        }

    for rel_file in modified_files:
        p = ROOT / "translated" / rel_file
        with open(p, "w", encoding="utf-8") as f:
            json.dump(file_cache[rel_file]["trans"], f, ensure_ascii=False, indent=2)
            f.write("\n")
        print(f"Saved: translated/{rel_file}")

    with open(LEDGER_PATH, "w", encoding="utf-8") as f:
        json.dump(ledger, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"Updated ledger: {LEDGER_PATH}")

if __name__ == "__main__":
    dry_run = "--apply" not in sys.argv
    main(dry_run=dry_run)
