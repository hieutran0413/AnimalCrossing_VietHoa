#!/usr/bin/env python3
"""
Milestone 10: Context-reviewed remediation of K.K. Slider's special dialogues:
- SP_tkk_1stLive.msbt.json (6 labels - island's 1st concert climax)
- SP_tkk_dream.msbt.json (7 labels - the very first opening monologue/dialogue in the game)
- SP_tkk_Amiibo.msbt.json (5 labels - campsite & VIP room invitations)
- SP_tkk_Spot_WherearenOrder.msbt.json (9 labels - Happy Home Paradise vacation home design)
- SP_tkk_Spot_WherearenMainField.msbt.json (4 labels - festival festival ground gifting)
Total: 31 labels.
Ensures 100% tag preservation, strict beatnik/jazz persona compliance, and ledger recording.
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

REMEDIATIONS = [
    # --- SP_tkk_1stLive.msbt.json (6 entries) ---
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_1stLive.msbt.json",
        "label": "001",
        "proposal": (
            "{TAG:0e002d000400040000cd0000}Chào {TAG:0e006e0008000000}.{TAG:0e000a0003000000} Cảm giác được có mặt\n"
            "tại đây hôm nay thật là phiêu tuyệt đỉnh."
        ),
        "speaker": "K.K. Slider",
        "listener": "Island / Audience",
        "situation": "K.K. Slider lần đầu tiên đặt chân đến đảo biểu diễn buổi hòa nhạc khai trương đảo 3 sao.",
        "context_evidence": "Sửa lỗi máy dịch thô ngô nghê 'Đó là sự thật thật thú vị' (real groovy) -> Cảm giác được có mặt tại đây hôm nay thật là phiêu tuyệt đỉnh.",
        "notes": "Bảo toàn 3/3 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_1stLive.msbt.json",
        "label": "002",
        "proposal": (
            "Cứ ngỡ như giấc mơ ngày xưa của tôi vậy,{TAG:0e002d000500040000cd0000}\n"
            "khi tôi còn là một chú cún bụi bặm ôm cây đàn\n"
            "guitar tự chế từ hộp đựng giày{TAG:0e006e0000000000}{TAG:0e00000004000000}Tôi từng mơ về những chuyến lưu diễn tự do\n"
            "một mình,{TAG:0e002d000500040000cd0000} lang thang tới bất cứ nơi đâu mà con đường\n"
            "dẫn lối.{TAG:0e00000004000000}Mơ về một miền đất kỳ diệu nơi những tâm hồn\n"
            "tuyệt vời như các bạn tề tựu bên nhau{TAG:0e000a0002000000}{TAG:0e002d000500040000cd0000}\n"
            "để lắng nghe tiếng đàn của một kẻ lãng du như tôi."
        ),
        "speaker": "K.K. Slider",
        "listener": "Audience",
        "situation": "K.K. Slider tâm sự về giấc mơ thời thơ ấu trước khi cất tiếng đàn buổi hòa nhạc đầu tiên.",
        "context_evidence": "Sửa thảm họa máy dịch 'chó con lôi thôi với một cây guitar hộp đựng giày... chơi đàn guitar của mình riêng... đi tìm kẻ lạc lối như mình' (scruffy pup with shoebox guitar, hitting out on my own, stray like me).",
        "notes": "Bảo toàn 7/7 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_1stLive.msbt.json",
        "label": "003",
        "proposal": "{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e002d000400040000cd0000}Thứ lỗi cho tôi nhé. Tôi lại nói hơi lan man rồi.",
        "speaker": "K.K. Slider",
        "listener": "Audience",
        "situation": "K.K. Slider xin lỗi vì đã nói dài dòng trước khi bắt đầu biểu diễn.",
        "context_evidence": "Sửa máy dịch buồn cười 'Tôi chạy tiếp' (I do run on) -> Tôi lại nói hơi lan man rồi.",
        "notes": "Bảo toàn 3/3 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_1stLive.msbt.json",
        "label": "004",
        "proposal": "{TAG:0e002d000500040000cd0000}Đã đến lúc búng tay hòa theo điệu nhạc rồi.",
        "speaker": "K.K. Slider",
        "listener": "Audience",
        "situation": "K.K. Slider giục khán giả chuẩn bị thưởng thức âm nhạc.",
        "context_evidence": "Sửa lỗi máy dịch thảm họa 'Đã đến lúc bẻ ngón tay của cậu rồi' (get your fingers snapping - búng tay theo điệu nhạc jazz!).",
        "notes": "Bảo toàn 1/1 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_1stLive.msbt.json",
        "label": "005",
        "proposal": (
            "Tuyệt lắm.{TAG:0e000a0002000000}{TAG:0e002d000400040000cd0000} Bản nhạc này xin dành tặng tất cả\n"
            "các bạn tuyệt vời trên {TAG:0e006e0008000000}.{TAG:0e000a00000002003c00}\n"
            "Tôi gọi nó là{TAG:0e000a0002000000}{TAG:0e002d000500040000cd0000} {TAG:0e000a0005000000}{TAG:0e000000030002000100}Welcome Horizons{TAG:0e00000003000200ffff}{TAG:0f000a000500}.{TAG:0e000a000700040096000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Audience",
        "situation": "K.K. Slider xướng tên bài hát chủ đề Welcome Horizons của buổi hòa nhạc đầu tiên.",
        "context_evidence": "Khôi phục tên bài hát gốc Welcome Horizons (trước bị dịch máy ngớ ngẩn thành 'Chân trời chào mừng').",
        "notes": "Bảo toàn 11/11 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_1stLive.msbt.json",
        "label": "011",
        "proposal": (
            "{TAG:0e002d000500040000cd0000}Cảm ơn mọi người rất nhiều.{TAG:0e000a00000002002d00} {TAG:0e002d000600040000cd0000}Hẹn sớm gặp lại{TAG:0e000a0002000000}\n"
            "mọi người lần sau nhé.{TAG:0e000a00080004004b000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Audience",
        "situation": "K.K. Slider kết thúc buổi hòa nhạc đầu tiên trên đảo và hẹn gặp lại tuần sau.",
        "context_evidence": "Sửa lỗi máy dịch 'bắt được cậu lần sau' (catch you next time) -> Hẹn sớm gặp lại mọi người lần sau nhé.",
        "notes": "Bảo toàn 5/5 tag chuẩn thứ tự và hex.",
    },

    # --- SP_tkk_dream.msbt.json (7 entries) ---
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_dream.msbt.json",
        "label": "001",
        "proposal": (
            "Vậy là, {TAG:0e000a00000002002800}{TAG:0e002d000500040000cd0000}có vẻ như cậu đã quyết định\n"
            "tự mở lối đi riêng cho mình giữa cuộc đời này{TAG:0e006e0000000000}\n"
            "Bước ra ngoài kia, khám phá những chân trời mới."
        ),
        "speaker": "K.K. Slider",
        "listener": "Player (Opening Dream)",
        "situation": "K.K. Slider xuất hiện trong giấc mơ mở đầu trò chơi khi người chơi chuẩn bị tạo đảo.",
        "context_evidence": "Sửa máy dịch thô 'hãy tự mình đi vào thế giới, khám phá những biên giới mới' (make your own way in the world, explore new frontiers).",
        "notes": "Bảo toàn 3/3 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_dream.msbt.json",
        "label": "002",
        "proposal": (
            "Chuẩn {TAG:0e002d000500040000cd0000}hoàn toàn luôn, người anh em.\n"
            "Cậu chẳng cần phải sống theo luật lệ của bất kỳ ai\n"
            "ngoài chính bản thân mình cả.{TAG:0e00000004000000}{TAG:0e002d000600040000cd0000}Thế giới sinh ra là để ta khám phá,{TAG:0e000a0002000000}\n"
            "hiểu chứ?{TAG:0e00000004000000}{TAG:0e002d000500040000cd0000}Sống tự do, hòa mình cùng đất trời.\n"
            "Đó thực sự là một cảm giác tuyệt vời."
        ),
        "speaker": "K.K. Slider",
        "listener": "Player (Opening Dream)",
        "situation": "K.K. Slider chia sẻ triết lý sống tự do phóng khoáng cho người chơi trong giấc mơ.",
        "context_evidence": "Sửa lỗi máy dịch tai hại 'hoàn toàn đúng, bố ạ' (all the way right, daddio), 'quy tắc nhưng của riêng cậu' (rules but your own).",
        "notes": "Bảo toàn 6/6 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_dream.msbt.json",
        "label": "003",
        "proposal": (
            "Ừ, {TAG:0e000a00000002002800}{TAG:0e002d000500040000cd0000}nhưng cứ tin lời một kẻ lãng du từng trải như tôi đi{TAG:0e006e0000000000} Lủi thủi một mình\n"
            "mãi sẽ làm tâm hồn hao mòn đấy.\n"
            "Cậu nhất định phải tìm cho mình những người bạn trên đường đời.{TAG:0e000a00000002002800}{TAG:0e002d000500040000cd0000}\n"
            "Bôn ba khắp thế gian điên rồ này sẽ tẻ nhạt vô cùng nếu thiếu vắng những người bạn hiền.\n"
            "Phải đấy, người anh em{TAG:0e006e0000000000}\n"
            "Có bạn bè mới là điều đáng quý nhất."
        ),
        "speaker": "K.K. Slider",
        "listener": "Player (Opening Dream)",
        "situation": "K.K. Slider khuyên người chơi nên kết bạn đồng hành cùng xây dựng cuộc sống mới.",
        "context_evidence": "Chuẩn hóa câu thoại triết lý sâu sắc của K.K. Slider về tình bạn ('take it from a cat who's been on the road', 'squaresville without some pals', 'Friends are where it's at').",
        "notes": "Bảo toàn 6/6 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_dream.msbt.json",
        "label": "004",
        "proposal": "Nhắc đến chuyện lãng du{TAG:0e006e0000000000} chính tôi cũng đang\nnói chuyện hơi lan man rồi.{TAG:0e000a00000002002800} Thứ lỗi nhé.",
        "speaker": "K.K. Slider",
        "listener": "Player (Opening Dream)",
        "situation": "K.K. Slider xin lỗi vì lỡ nói hơi dài dòng.",
        "context_evidence": "Sửa máy dịch vô nghĩa 'Nói lan man... Tôi đang làm một bản thân tôi cũng có chút đó. Lỗi của tôi' (Speaking of rambling... I'm doin' a bit of that myself. My bad).",
        "notes": "Bảo toàn 2/2 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_dream.msbt.json",
        "label": "005",
        "proposal": (
            "{TAG:0e002d000500040000cd0000}Có lẽ đã đến lúc cậu nên thức dậy{TAG:0e000a0001000000}\n"
            "để bắt đầu cuộc sống mới rồi đấy{TAG:0e006e0000000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Player (Opening Dream)",
        "situation": "K.K. Slider nhắc người chơi tỉnh giấc để hạ cánh xuống đảo hoang.",
        "context_evidence": "Chuẩn hóa câu kết giấc mơ thức dậy với cuộc sống mới.",
        "notes": "Bảo toàn 3/3 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_dream.msbt.json",
        "label": "006",
        "proposal": (
            "{TAG:0e002d000400040000cd0000}Ồ, nhưng nghe này{TAG:0e006e0000000000} Mấy lời tâm sự\n"
            "tôi vừa giãi bày về bạn bè ấy?\n"
            "Quan trọng lắm đấy.{TAG:0e00000004000000}Cậu sẽ cảm nhận cuộc sống trên hòn đảo này trọn vẹn hơn\n"
            "rất nhiều nếu cùng sẻ chia với những\n"
            "người bạn,{TAG:0e000a0002000000} nếu cậu cũng thích thế.\n"
            "{TAG:0e002d000500040000cd0000}Phải rồi{TAG:0e006e0000000000} Một hòn đảo thiên đường bên cạnh\n"
            "những người bạn thân nhất nghe thật là\n"
            "tuyệt vời đối với tôi."
        ),
        "speaker": "K.K. Slider",
        "listener": "Player (Opening Dream)",
        "situation": "K.K. Slider nhấn mạnh lại tầm quan trọng của bạn bè khi chơi game.",
        "context_evidence": "Sửa máy dịch buồn cười 'Đoạn rap đó tôi vừa cho cậu biết về bạn bè... Cậu sẽ tìm hiểu cuộc sống... hấp dẫn đối với tôi' (That rap I just gave you, You'll dig this island life, groovy to me).",
        "notes": "Bảo toàn 6/6 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_dream.msbt.json",
        "label": "007",
        "proposal": (
            "Tuyệt{TAG:0e006e0000000000}{TAG:0e002d000400040000cd0000} Khi thức dậy,{TAG:0e000a0003000000}{TAG:0e0028000000040000cd0000} thời gian trong game sẽ\n"
            "{TAG:0e000000030002000100}đồng bộ theo thời gian thực{TAG:0e00000003000200ffff}. {TAG:0e000a0003000000}Hãy tận hưởng trọn vẹn\n"
            "cuộc sống trên đảo nhé, và{TAG:0e000a0003000000} {TAG:0e002d000500040000cd0000}hẹn sớm gặp lại cậu sau.{TAG:0e000a00000002002800}{TAG:0e0028000000040000cd0000}{TAG:0e000a0007000400b4000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Player (Opening Dream)",
        "situation": "K.K. Slider thông báo đồng bộ thời gian thực và chào tạm biệt khi người chơi tỉnh giấc mở đầu game.",
        "context_evidence": "Sửa máy dịch tai hại 'Hãy đào cái đó cuộc sống trên đảo, và Anh sẽ gặp em sau' (Dig that island life, I'll catch you later).",
        "notes": "Bảo toàn 12/12 tag chuẩn thứ tự và hex.",
    },

    # --- SP_tkk_Amiibo.msbt.json (5 entries) ---
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Amiibo.msbt.json",
        "label": "001",
        "proposal": (
            "{TAG:0e002d000600040000cd0000}{TAG:0e006e000a000000} xin nghe.{TAG:0e000a00000002001e00} {TAG:0e002d000500040000cd0000}Đầu dây bên kia\n"
            "là{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e002d000400040000cd0000}{TAG:0e006e0001000000}?{TAG:0e000a00000002002800} {TAG:0e0028000000040000cd0000}Có chuyện gì vui\n"
            "thế, {TAG:0e00640005000000}{TAG:0e006e0001000000}{TAG:0f0064000500}?"
        ),
        "speaker": "K.K. Slider",
        "listener": "Player (Amiibo Call)",
        "situation": "K.K. Slider nghe điện thoại khi người chơi quét thẻ Amiibo.",
        "context_evidence": "Sửa máy dịch 'Cái gì vậy ù ù' (What's buzzin') -> Có chuyện gì vui thế.",
        "notes": "Bảo toàn 13/13 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Amiibo.msbt.json",
        "label": "002",
        "proposal": (
            "{TAG:0e002d000400040000cd0000}Khu {TAG:0e000000030002000100}cắm trại{TAG:0e00000003000200ffff} à?{TAG:0e000a00000002003200}{TAG:0e0028000000040000cd0000} Nghe thú vị đấy.{TAG:0e000a0002000000}{TAG:0e002d000500040000cd0000} Nhưng những cung đường\n"
            "xa đang vẫy gọi, và tôi phải lên đường thôi.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Tôi không cố ý làm bạn mất hứng đâu nhé.{TAG:0e000a00000002002800}\n"
            "{TAG:0e002d000500040000cd0000}Khi khác chúng ta lại gặp nhau nhé."
        ),
        "speaker": "K.K. Slider",
        "listener": "Player (Amiibo Call)",
        "situation": "K.K. Slider từ chối lời mời tới khu cắm trại vì phải bận lưu diễn.",
        "context_evidence": "Chuẩn hóa lời từ chối lịch sự, tự nhiên, lưu vào ledger.",
        "notes": "Bảo toàn 11/11 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Amiibo.msbt.json",
        "label": "101",
        "proposal": (
            "{TAG:0e002d000600040000cd0000}Chào cậu, {TAG:0e000a0002000000}tôi là {TAG:0e006e000a000000} đây. Cậu có\n"
            "việc gì cần tìm tôi thế?{TAG:0e000a00000002002800} {TAG:0e0028000000040000cd0000}{TAG:0e006e0000000000}Thiết kế nhà nghỉ dưỡng sao?{TAG:0e000a00000002003c00}\n"
            "{TAG:0e002d000500040000cd0000}Nghe cũng xuôi tai đấy chứ.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Nhưng {TAG:0e000a0001000000}tôi chẳng rành mấy về chuyện nhà cửa đâu,\n"
            "hiểu ý tôi chứ?{TAG:0e00000004000000}{TAG:0e002d000400040000cd0000}Cậu sẽ lo liệu từ A đến Z hết chứ?{TAG:0e000a00000002002800}\n"
            "{TAG:0e0028000000040000cd0000}Nếu vậy thì quá ổn áp rồi.{TAG:0e000a00000002002800}\n"
            "Tuyệt,{TAG:0e000a0002000000} tôi sẽ ghé qua chỗ cậu ngay đây."
        ),
        "speaker": "K.K. Slider",
        "listener": "Player (Happy Home Paradise)",
        "situation": "K.K. Slider nhận cuộc gọi mời thiết kế nhà nghỉ dưỡng qua Amiibo trong DLC.",
        "context_evidence": "Sửa lỗi máy dịch 'Nghe khá ngầu tai này... Em không biết nhiều về nhà cửa, cậu đào à? Mọi chuyện anh sẽ lo liệu à?' (xưng hô anh - em lộn xộn).",
        "notes": "Bảo toàn 17/17 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Amiibo.msbt.json",
        "label": "301",
        "proposal": (
            "{TAG:0e006e000a000000} nghe đây.{TAG:0e000a0002000000} Cứ nói tôi nghe nào.{TAG:0e00000004000000}{TAG:0e002d000600040000cd0000}{TAG:0e000a0002000000}Phòng VIP dành riêng cho kẻ lãng du này ư?{TAG:0e000a00000002002800} {TAG:0e0028000000040000cd0000}Cuộc sống đó\n"
            "thường không phải là phong cách của tôi đâu{TAG:0e006e0000000000} Nhưng cậu đã\n"
            "thiết tha mời, thì tôi xin lắng nghe.{TAG:0e00000004000000}{TAG:0e002d000500040000cd0000}Triển khai thôi nào.{TAG:0e000a00000002002800} Người ta vẫn bảo những dấu lặng\n"
            "mới chính là phần tinh túy nhất của bản nhạc.{TAG:0e000a0002000000} Cứ sắp xếp giúp tôi nhé."
        ),
        "speaker": "K.K. Slider",
        "listener": "Player (VIP Room Invitation)",
        "situation": "K.K. Slider đồng ý nhận lời mời vào phòng VIP ở quán cà phê/khách sạn.",
        "context_evidence": "Sửa máy dịch thô ngô nghê 'Nói cho tôi nghe đi nào... Thật sự là phòng VIP dành cho cậu à?... Cuộc đời ấy thường không phải là cảnh của tôi... Chấm điểm cho tôi nhé' (Bark at me, yours truly, Score it out for me).",
        "notes": "Bảo toàn 12/12 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Amiibo.msbt.json",
        "label": "302",
        "proposal": (
            "{TAG:0e006e000a000000} nghe đây.{TAG:0e000a0002000000} {TAG:0e002d000600040000cd0000}Có chuyện gì thế?{TAG:0e00000004000000}{TAG:0e002d000400040000cd0000}{TAG:0e000a0002000000}Lời mời vào phòng VIP sao?{TAG:0e000a00000002002800} {TAG:0e0028000000040000cd0000}Tôi rất cảm kích lòng tốt của cậu,\n"
            "nhưng{TAG:0e006e0000000000} tôi còn buổi diễn và không thể để người hâm mộ phải hụt hẫng được.{TAG:0e00000004000000}{TAG:0e002d000500040000cd0000}Có những duyên phận chưa thể thành.{TAG:0e000a00000002002800}\n"
            "Đừng bận lòng nhé.{TAG:0e000a0002000000} Khi khác chúng ta vẫn có thể cùng thưởng thức âm nhạc mà."
        ),
        "speaker": "K.K. Slider",
        "listener": "Player (VIP Room Invitation)",
        "situation": "K.K. Slider từ chối lời mời vào phòng VIP vì đang có lịch biểu diễn.",
        "context_evidence": "Sửa máy dịch thô 'Hey, I dig, but...' -> Tôi rất cảm kích lòng tốt của cậu, nhưng...",
        "notes": "Bảo toàn 13/13 tag chuẩn thứ tự và hex.",
    },

    # --- SP_tkk_Spot_WherearenOrder.msbt.json (9 entries) ---
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Spot_WherearenOrder.msbt.json",
        "label": "002",
        "proposal": (
            "Trông cậu rất đáng tin cậy để tôi gửi gắm\n"
            "chuyện này.{TAG:0e000a00000002002800} {TAG:0e0028002500040000cd0000}Cảm ơn nhé. Cậu thực sự là\n"
            "một người bạn tuyệt vời."
        ),
        "speaker": "K.K. Slider",
        "listener": "Player (HHP Designer)",
        "situation": "K.K. Slider tin tưởng giao việc thiết kế nhà cho người chơi.",
        "context_evidence": "Sửa lỗi máy dịch kinh điển 'Cậu là một con mèo ngầu thật' (You're a real cool cat) -> Cậu thực sự là một người bạn tuyệt vời.",
        "notes": "Bảo toàn 2/2 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Spot_WherearenOrder.msbt.json",
        "label": "003",
        "proposal": (
            "{TAG:0e0028000d00040000cd0000}Ừm.{TAG:0e000a0002000000} Đây đúng là một câu hỏi khó đây{TAG:0e006e0000000000}{TAG:0e000a0004000000}\n"
            "{TAG:0e0028000000040000cd0000}Trông cậu có vẻ rất có con mắt thẩm mỹ\n"
            "trong mấy việc này.{TAG:0e000a0002000000} {TAG:0e0028002600040000cd0000}Cậu nghĩ thế nào?"
        ),
        "speaker": "K.K. Slider",
        "listener": "Player (HHP Designer)",
        "situation": "K.K. Slider hỏi ý kiến người chơi nên chọn nhà 1 tầng hay 2 tầng.",
        "context_evidence": "Sửa máy dịch ngớ ngẩn 'Bây giờ, đó là một câu hỏi... Trông cậu có vẻ rất tinh mắt loại công việc này' (got an eye for this sort of work).",
        "notes": "Bảo toàn 7/7 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Spot_WherearenOrder.msbt.json",
        "label": "003_a",
        "proposal": "Nhà một tầng.",
        "speaker": "Player",
        "listener": "K.K. Slider",
        "situation": "Người chơi chọn phương án nhà 1 tầng.",
        "context_evidence": "0 tags, giữ nguyên.",
        "notes": "0 tags.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Spot_WherearenOrder.msbt.json",
        "label": "003_b",
        "proposal": "Nhà hai tầng rộng rãi.",
        "speaker": "Player",
        "listener": "K.K. Slider",
        "situation": "Người chơi chọn phương án nhà 2 tầng.",
        "context_evidence": "0 tags, giữ nguyên.",
        "notes": "0 tags.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Spot_WherearenOrder.msbt.json",
        "label": "004",
        "proposal": (
            "Ấm cúng đúng kiểu tôi thích đấy.{TAG:0e000a00000002003c00} {TAG:0e0028002500040000cd0000}Cứ như đang chơi một\n"
            "buổi diễn mộc nhỏ,{TAG:0e000a0002000000} bên cạnh vài người bạn tri kỷ vậy."
        ),
        "speaker": "K.K. Slider",
        "listener": "Player (HHP Designer)",
        "situation": "K.K. Slider thích thú khi người chơi gợi ý nhà 1 tầng ấm cúng.",
        "context_evidence": "Sửa máy dịch 'Ấm cúng là cách tôi thích nó. Giống như đang chơi một trò chơi buổi biểu diễn nhỏ...' (Cozy's how I like it, Like playing a small gig).",
        "notes": "Bảo toàn 3/3 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Spot_WherearenOrder.msbt.json",
        "label": "005",
        "proposal": (
            "Hay đấy, người anh em.{TAG:0e000a00000002003c00} {TAG:0e0028002500040000cd0000}Tôi cũng khoái thêm một tầng nữa.{TAG:0e000a0002000000}\n"
            "Nó giống như tầng trệt là bài hát chính mặt A,\n"
            "còn tầng trên là bản ngẫu hứng mặt B của đĩa nhạc vậy."
        ),
        "speaker": "K.K. Slider",
        "listener": "Player (HHP Designer)",
        "situation": "K.K. Slider ví von nhà 2 tầng với mặt A (single) và mặt B (flip side) của đĩa than.",
        "context_evidence": "Sửa lỗi máy dịch thảm họa 'Tuyệt vời, bố ạ. Tôi có thể đào thêm tầng nữa. Giống như tầng chính là phòng đơn, và tầng trên là mặt trái' (Cool, daddio. I can dig another floor... main floor's the single, upstairs is the flip side).",
        "notes": "Bảo toàn 3/3 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Spot_WherearenOrder.msbt.json",
        "label": "003_01",
        "proposal": (
            "Này,{TAG:0e000a0002000000} cảm ơn vì đã đợi tôi nhé.{TAG:0e000a00000002002800} {TAG:0e0028000600040000cd0000}Cậu thấy sao\n"
            "nếu chúng ta bắt đầu triển khai ngay bây giờ?"
        ),
        "speaker": "K.K. Slider",
        "listener": "Player (HHP Designer)",
        "situation": "K.K. Slider sẵn sàng đi xây nhà.",
        "context_evidence": "Sửa máy dịch vô nghĩa 'Cậu làm gì thế nói rằng chúng tôi nhận được chương trình này trên đường?' (What do you say we get this show on the road?).",
        "notes": "Bảo toàn 3/3 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Spot_WherearenOrder.msbt.json",
        "label": "003_03",
        "proposal": (
            "Ừ,{TAG:0e000a0002000000} nghe tuyệt đấy. Quá tuyệt luôn.{TAG:0e000a00000002002800}\n"
            "{TAG:0e0028002200040000cd0000}Tôi đang thấy vô cùng hào hứng với căn nhà này rồi đây."
        ),
        "speaker": "K.K. Slider",
        "listener": "Player (HHP Designer)",
        "situation": "K.K. Slider phấn khích với ý tưởng thiết kế nhà.",
        "context_evidence": "Sửa lỗi dịch ngược nghĩa 'Bây giờ tôi đang rất lo lắng vì điều này' (I'm getting psyched for this now - psyched = cực kỳ hào hứng!).",
        "notes": "Bảo toàn 3/3 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Spot_WherearenOrder.msbt.json",
        "label": "003_04",
        "proposal": (
            "Cảm ơn cậu đã lại tận tình giúp đỡ tôi nhé.{TAG:0e000a00000002002800}\n"
            "{TAG:0e0028000600040000cd0000}Tuyệt vời. Đi thôi nào."
        ),
        "speaker": "K.K. Slider",
        "listener": "Player (HHP Designer)",
        "situation": "K.K. Slider cảm ơn và cùng đi xem thành quả thiết kế.",
        "context_evidence": "Sửa máy dịch thô 'Đúng rồi. Hãy di chuyển' (Right on. Let's move) -> Tuyệt vời. Đi thôi nào.",
        "notes": "Bảo toàn 2/2 tag chuẩn thứ tự và hex.",
    },

    # --- SP_tkk_Spot_WherearenMainField.msbt.json (4 entries) ---
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Spot_WherearenMainField.msbt.json",
        "label": "002",
        "proposal": (
            "{TAG:0e0028002200040000cd0000}Chào người anh em.{TAG:0e000a0002000000} Tôi phải cảm ơn cậu một lần nữa vì\n"
            "đã tân trang căn nhà tuyệt đẹp cho tôi nhé.{TAG:0e000a0002000000}{TAG:0e0028003100040000cd0000} Nơi đó\n"
            "quả thực là phiêu ngoài sức tưởng tượng.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Bình thường tôi toàn để âm nhạc nói thay lời,\n"
            "nhưng lần này tôi muốn gửi tặng cậu một món quà\n"
            "để cảm ơn."
        ),
        "speaker": "K.K. Slider",
        "listener": "Player (HHP)",
        "situation": "K.K. Slider cảm ơn người chơi đã thiết kế căn nhà nghỉ dưỡng và muốn tặng quà tri ân.",
        "context_evidence": "Sửa máy dịch 'căn nhà của tôi, bố ơi... xa hơn là xa... xếp hàng nhận quà' (decking out my pad, daddio, farther than far out, line you up with a present).",
        "notes": "Bảo toàn 6/6 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Spot_WherearenMainField.msbt.json",
        "label": "002_001",
        "proposal": (
            "{TAG:0e0028003900040000cd0000}Xem này. {TAG:0e000a0002000000}Đây là bài hát của cậu—tôi chỉ\n"
            "hòa nhịp theo thôi. {TAG:0e000a0002000000}{TAG:0e0028000500040000cd0000}Tôi gửi tặng cậu bản {TAG:0e00320002000000}\n"
            "{TAG:0e007d00000002000000}.{TAG:0e00000004000000}{TAG:0e0028000500040000cd0000}Cũng như cách cậu luôn hiểu lòng tôi vậy, cảm được chứ?"
        ),
        "speaker": "K.K. Slider",
        "listener": "Player (HHP)",
        "situation": "K.K. Slider tặng người chơi đĩa nhạc đặc biệt sau khi hoàn thành nhà nghỉ dưỡng.",
        "context_evidence": "Sửa máy dịch ngớ ngẩn 'Anh hiểu rồi... Giống như cậu đã hiểu tôi, đào à?' (I got you..., Just like you got me, dig?).",
        "notes": "Bảo toàn 8/8 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Spot_WherearenMainField.msbt.json",
        "label": "002_002",
        "proposal": (
            "{TAG:0e0028001200040000cd0000}Tiếc quá, người anh em. {TAG:0e000a0002000000}Túi đồ của cậu chật ních rồi,\n"
            "chẳng còn chỗ để nhét thêm một đĩa nhạc nữa.{TAG:0e000a0002000000} {TAG:0e0028000600040000cd0000}Chắc là\n"
            "tôi sẽ gửi tặng cậu món quà này sau vậy."
        ),
        "speaker": "K.K. Slider",
        "listener": "Player (HHP)",
        "situation": "K.K. Slider định tặng đĩa nhạc nhưng phát hiện túi đồ người chơi đã đầy.",
        "context_evidence": "Sửa lỗi máy dịch tối nghĩa 'cậu thậm chí không thể thực hiện một giai điệu... Đoán xem' (can't even carry a tune, Guess I'll give this to you later).",
        "notes": "Bảo toàn 4/4 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Spot_WherearenMainField.msbt.json",
        "label": "002_003",
        "proposal": (
            "{TAG:0e0028002400040000cd0000}Cậu đã dọn bớt đồ trong túi rồi sao?{TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000} Được rồi,\n"
            "cứ quay lại từ đầu nhé. {TAG:0e000a0002000000}Cảm ơn cậu\n"
            "một lần nữa vì căn nhà tuyệt đẹp, người anh em."
        ),
        "speaker": "K.K. Slider",
        "listener": "Player (HHP)",
        "situation": "K.K. Slider nói chuyện khi người chơi đã dọn túi đồ và quay lại nhận quà.",
        "context_evidence": "Sửa máy dịch 'cho cái đệm nữa, bố ơi' (for the pad, daddio) -> vì căn nhà tuyệt đẹp, người anh em.",
        "notes": "Bảo toàn 4/4 tag chuẩn thứ tự và hex.",
    },
]

def main():
    dry_run = "--dry-run" in sys.argv
    print(f"=== Applying Milestone 10 ({len(REMEDIATIONS)} remediations) [dry_run={dry_run}] ===")

    # Load ledger
    with open(LEDGER_PATH, "r", encoding="utf-8") as f:
        ledger = json.load(f)

    # Group by file
    file_map: dict[str, list[dict]] = {}
    for r in REMEDIATIONS:
        file_map.setdefault(r["file"], []).append(r)

    total_applied = 0

    for rel_path, items in file_map.items():
        raw_path = ROOT / "raw" / rel_path
        trans_path = ROOT / "translated" / rel_path

        with open(raw_path, "r", encoding="utf-8") as f:
            raw_data = json.load(f)
        raw_entries = {e["label"]: e for e in raw_data["entries"]}

        with open(trans_path, "r", encoding="utf-8") as f:
            trans_data = json.load(f)
        trans_entries = {e["label"]: e for e in trans_data["entries"]}

        modified = False
        for item in items:
            lbl = item["label"]
            if lbl not in raw_entries:
                print(f"ERROR: Label {lbl} not in raw {rel_path}")
                sys.exit(1)
            if lbl not in trans_entries:
                print(f"ERROR: Label {lbl} not in translated {rel_path}")
                sys.exit(1)

            raw_entry = raw_entries[lbl]
            trans_entry = trans_entries[lbl]

            raw_tags = get_tags(raw_entry["src"])
            prop_tags = get_tags(item["proposal"])

            if raw_tags != prop_tags:
                print(f"TAG MISMATCH in {rel_path}:{lbl}!")
                print(f"  raw  ({len(raw_tags)}): {raw_tags}")
                print(f"  prop ({len(prop_tags)}): {prop_tags}")
                sys.exit(1)

            # Update translated
            old_dst = trans_entry["dst"]
            new_dst = item["proposal"]

            if old_dst != new_dst:
                trans_entry["dst"] = new_dst
                modified = True
                print(f"Remediated [{rel_path}:{lbl}]")
            else:
                print(f"Verified unchanged [{rel_path}:{lbl}]")

            # Add to ledger
            ledger_key = f"{rel_path}:{lbl}"
            ledger[ledger_key] = {
                "speaker": item["speaker"],
                "listener": item["listener"],
                "situation": item["situation"],
                "context_evidence": item["context_evidence"],
                "notes": item["notes"],
                "reviewer": "Hughie & Antigravity (Pair Programming)",
                "src_sha256": digest(raw_entry["src"]),
                "dst_sha256": digest(new_dst),
                "contract_sha256": CONTRACT_SHA,
                "status": "context_reviewed"
            }
            total_applied += 1

        if modified and not dry_run:
            with open(trans_path, "w", encoding="utf-8") as f:
                json.dump(trans_data, f, ensure_ascii=False, indent=2)
            print(f"Saved: {trans_path}")

    if not dry_run:
        with open(LEDGER_PATH, "w", encoding="utf-8") as f:
            json.dump(ledger, f, ensure_ascii=False, indent=2)
        print(f"Saved ledger: {len(ledger)} total entries.")

    print(f"=== Successfully processed {total_applied} entries in Milestone 10! ===")

if __name__ == "__main__":
    main()
