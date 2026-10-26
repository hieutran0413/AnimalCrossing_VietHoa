#!/usr/bin/env python3
"""
Milestone 9: Context-reviewed remediation of K.K. Slider's live performance dialogues
and concert interactions across TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json (28 labels)
and TalkSNpc_USen/tkk/SP_tkk.msbt.json (14 labels). Total: 42 labels.
Ensures 100% tag preservation, faithful persona (poetic jazz beatnik), and ledger recording.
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
    # --- TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json (28 entries) ---
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json",
        "label": "001",
        "proposal": (
            "Tuyệt lắm. Đàn đã lên dây, sẵn sàng\n"
            "bùng nổ rồi đây. Ai muốn thưởng thức một chút giai điệu của\n"
            "{TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000}{TAG:0e000a0005000000}{TAG:0e007d00000002000000}{TAG:0f000a000500} nào?{TAG:0e000a0007000400b4000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Audience / Player",
        "situation": "K.K. Slider chuẩn bị bắt đầu buổi diễn, hỏi khán giả ai muốn nghe bản nhạc được chọn.",
        "context_evidence": "Sửa máy dịch 'sẵn sàng để cuộn' (ready to roll) -> sẵn sàng bùng nổ, 'có tâm trạng một chút nào' -> muốn thưởng thức một chút giai điệu.",
        "notes": "Bảo toàn 6/6 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json",
        "label": "002",
        "proposal": (
            "Tuyệt vời, buổi diễn xin phép được bắt đầu.\n"
            "Dành tặng riêng cho {TAG:0e0073000000020000cd},{TAG:0e000a00000002003c00} giai điệu\n"
            "{TAG:0e000000030002000100}{TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000}{TAG:0e000a0005000000}{TAG:0e008c000900020000cd}{TAG:0f000a000500}{TAG:0e00000003000200ffff} bắt đầu cất lên.{TAG:0e000a0007000400b4000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Audience / Player",
        "situation": "K.K. Slider bắt đầu diễn bài hát theo yêu cầu của người chơi.",
        "context_evidence": "Sửa lỗi máy dịch ngô nghê 'Đi ra {Player}, đấy thời gian' -> Dành tặng riêng cho {Player}, giai điệu bắt đầu cất lên.",
        "notes": "Bảo toàn 10/10 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json",
        "label": "003",
        "proposal": (
            "{TAG:0e002d000500040000cd0000}Tuyệt lắm, người anh em.{TAG:0e000a00000002002800} Cảm ơn cậu.{TAG:0e000a00000002002800} Giai điệu đó\n"
            "nghe có đã tai không?{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Thú thật là tôi có điều này muốn giãi bày.{TAG:0e000a00000002002800} Tôi không\n"
            "biết bài hát cậu vừa yêu cầu,{TAG:0e002d000500040000cd0000} nên tôi\n"
            "đã chọn tạm một bản cũ trong kho nhạc của mình.{TAG:0e000a0007000400b4000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Player",
        "situation": "K.K. Slider biểu diễn xong bài hát người chơi gõ tên sai hoặc không có trong danh mục, thú nhận lôi một bài cũ trong kho ra diễn.",
        "context_evidence": "Sửa lỗi máy dịch tai hại 'Hay quá bố ơi' (Cool, daddio), 'lời tỏ tình' (confession) -> điều muốn giãi bày, 'danh mục phía sau' (back catalog) -> kho nhạc.",
        "notes": "Bảo toàn 8/8 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json",
        "label": "004",
        "proposal": (
            "Tuyệt lắm, {TAG:0e002d000500040000cd0000}hỡi những tâm hồn yêu nhạc.\n"
            "{TAG:0e00320003000000}{TAG:0e0073000000020000cd} đang muốn lắng nghe\n"
            "bản {TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000}{TAG:0e000a0005000000}{TAG:0e007d00000002000000}{TAG:0f000a000500}, cảm được chứ?{TAG:0e000a0007000400b4000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Audience",
        "situation": "K.K. Slider giới thiệu bài hát theo yêu cầu của người chơi trước khán giả.",
        "context_evidence": "Sửa lỗi máy dịch thô bạo 'cậu gan mèo và mèo con' (hep cats and kittens) -> hỡi những tâm hồn yêu nhạc, 'đào?' (dig?) -> cảm được chứ?",
        "notes": "Bảo toàn 9/9 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json",
        "label": "005",
        "proposal": (
            "{TAG:0e002d000600040000cd0000}Đang thấy tẻ nhạt sao, {TAG:0e0073000000020000cd}?{TAG:0e000a00000002002800}{TAG:0e0028000000040000cd0000}\n"
            "Giai điệu này sẽ truyền thêm năng lượng\n"
            "cho từng bước chân của cậu: {TAG:0e000a0002000000}{TAG:0e000a0005000000}{TAG:0e007d00000002000000}{TAG:0f000a000500}!{TAG:0e000a0007000400b4000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Player",
        "situation": "K.K. Slider giới thiệu bài hát khi người chơi chọn tâm trạng buồn chán.",
        "context_evidence": "Sửa máy dịch 'dullsville' -> tẻ nhạt, 'put some pep in your step' (truyền năng lượng cho bước chân) dịch thô thành 'mang lại chút động lực cho cậu bước'.",
        "notes": "Bảo toàn 9/9 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json",
        "label": "006",
        "proposal": (
            "{TAG:0e002d000600040000cd0000}Muốn sống chậm lại một chút giữa dòng đời hối hả ư?\n"
            "{TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000}Tôi hiểu cảm giác đó chứ.{TAG:0e000a00000002002800} Sao không hòa nhịp tâm hồn cùng\n"
            "{TAG:0e000a0002000000}{TAG:0e000a0005000000}{TAG:0e007d00000002000000}{TAG:0f000a000500} một lát nhỉ?{TAG:0e000a0007000400b4000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Player",
        "situation": "K.K. Slider giới thiệu bài hát êm dịu khi người chơi chọn tâm trạng thư thái (laid-back).",
        "context_evidence": "Sửa lỗi máy dịch 'lái xe chậm ở làn đường nhanh' (drive slow in the fast lane), 'Tôi có thể đào nó' (I can dig it) -> Tôi hiểu cảm giác đó chứ, 'điều chỉnh quay số' -> hòa nhịp tâm hồn.",
        "notes": "Bảo toàn 9/9 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json",
        "label": "007",
        "proposal": (
            "Đang thấy chùng lòng xuống ư?{TAG:0e000a00000002002800} Vậy thì,{TAG:0e002d000500040000cd0000}\n"
            "để tôi khơi lại nhịp điệu cho cậu nhé,\n"
            "theo phong cách {TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000}{TAG:0e000a0005000000}{TAG:0e007d00000002000000}{TAG:0f000a000500}.{TAG:0e000a0007000400b4000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Player",
        "situation": "K.K. Slider giới thiệu bài hát khi người chơi chọn tâm trạng buồn bã (blue).",
        "context_evidence": "Sửa máy dịch thô 'đặt nhịp đó xuống' (lay that beat down) -> khơi lại nhịp điệu.",
        "notes": "Bảo toàn 8/8 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json",
        "label": "008",
        "proposal": (
            "{TAG:0e002d000500040000cd0000}Bản nhạc này xin gửi tới những tâm hồn tự do\n"
            "không thích bị gò bó.{TAG:0e000a00000002002800} {TAG:0e0028000000040000cd0000}Hãy cùng phiêu lưu\n"
            "tới thế giới của {TAG:0e000a0002000000}{TAG:0e000a0005000000}{TAG:0e007d00000002000000}{TAG:0f000a000500} nào.{TAG:0e000a0007000400b4000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Audience",
        "situation": "K.K. Slider giới thiệu bài hát thể loại tự do/phóng khoáng.",
        "context_evidence": "Sửa máy dịch thô 'những chú mèo không biết thích bị đóng hộp quá' (cats who don't like to be boxed in) -> những tâm hồn tự do không thích bị gò bó, 'thị trấn' -> thế giới của.",
        "notes": "Bảo toàn 8/8 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json",
        "label": "009",
        "proposal": (
            "Bản hòa ca sinh nhật này xin dành tặng\n"
            "người bạn tuyệt vời {TAG:0e006e0010000000}.{TAG:0e000a0002000000}{TAG:0e002d000500040000cd0000} Giai điệu\n"
            "{TAG:0e000a00000002003c00}{TAG:0e0028000000040000cd0000}{TAG:0e000a0005000000}{TAG:0e007d00000002000000} xin được bắt đầu.{TAG:0f000a000500}{TAG:0e000a0007000400b4000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Player (Birthday)",
        "situation": "K.K. Slider biểu diễn bài K.K. Birthday tặng sinh nhật người chơi.",
        "context_evidence": "Sửa máy dịch 'Vụ nổ sinh nhật này đi ra ngoài con mèo ngầu của tôi' (This birthday blast goes out to my cool cat) -> Bản hòa ca sinh nhật này xin dành tặng người bạn tuyệt vời.",
        "notes": "Bảo toàn 9/9 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json",
        "label": "011",
        "proposal": (
            "Tuyệt lắm. {TAG:0e002d000500040000cd0000}Hãy cùng xuôi dòng phiêu lãng\n"
            "vào thế giới giai điệu với những nốt nhạc tuyệt hảo\n"
            "{TAG:0e0028000000040000cd0000}được tôi chọn riêng cho cậu nhé.{TAG:0e000a0007000400b4000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Player",
        "situation": "K.K. Slider giới thiệu bài hát chọn ngẫu nhiên cho người chơi.",
        "context_evidence": "Sửa máy dịch ngớ ngẩn 'ra khơi thôi rãnhville với một số sự lựa chọn ghi chú' (groovesville with choice notes) -> xuôi dòng phiêu lãng vào thế giới giai điệu với những nốt nhạc tuyệt hảo.",
        "notes": "Bảo toàn 3/3 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json",
        "label": "012",
        "proposal": (
            "Dậy sớm mới là phong cách của thời nay, hiểu chứ?{TAG:0e000a0002000000} Vậy thì\n"
            "cùng săn bắt mồi thôi nào, chú chim sớm{TAG:0e006e0000000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Player",
        "situation": "K.K. Slider nói chuyện khi người chơi tới nghe nhạc vào buổi sáng sớm (sinh nhật).",
        "context_evidence": "Sửa máy dịch thô 'Sớm là muộn mới đào được? Vậy đi bắt con sâu đó thôi chim nhỏ' (Early is the new late, you dig? get that worm, little birdie).",
        "notes": "Bảo toàn 2/2 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json",
        "label": "013",
        "proposal": (
            "Nếu cậu hỏi tôi, thì chẳng bao giờ là quá muộn\n"
            "để cùng hòa mình vào không khí tiệc tùng cả{TAG:0e006e0000000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Player",
        "situation": "K.K. Slider nói chuyện khi người chơi tới nghe nhạc sinh nhật muộn vào ban đêm.",
        "context_evidence": "Sửa máy dịch 'làm cảnh ăn mừng' (make the celebration scene) -> hòa mình vào không khí tiệc tùng.",
        "notes": "Bảo toàn 1/1 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json",
        "label": "014",
        "proposal": "Hôm nay tôi có một giai điệu mới toanh dành cho cậu đây.",
        "speaker": "K.K. Slider",
        "listener": "Player",
        "situation": "K.K. Slider thông báo có bài hát mới (jam) cho người chơi.",
        "context_evidence": "Sửa lỗi máy dịch kinh điển 'mứt mới' (new jam) -> giai điệu mới toanh.",
        "notes": "0 tags, sửa trúng ngữ cảnh âm nhạc.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json",
        "label": "015",
        "proposal": (
            "Cảm ơn mọi người rất nhiều. Gửi tới tất cả các bạn sành điệu và những tâm hồn tự do có mặt tại đêm diễn hôm nay.{TAG:0e000a0007000400b4000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Audience",
        "situation": "K.K. Slider cảm ơn khán giả sau khi kết thúc buổi diễn.",
        "context_evidence": "Sửa lỗi dịch máy tai hại 'Tới tất cả gan mèo và chó kỳ lạ trong nhà' (hep cats and odd dogs in the house) -> Gửi tới tất cả các bạn sành điệu và những tâm hồn tự do có mặt tại đêm diễn hôm nay.",
        "notes": "Bảo toàn 1/1 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json",
        "label": "016",
        "proposal": (
            "Thật là phiêu hết nấc. Cảm ơn các bạn đã mở lòng hòa nhịp cùng tiếng đàn của tôi.{TAG:0e000a0007000400b4000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Audience",
        "situation": "K.K. Slider cảm kích sự ủng hộ của khán giả sau bài diễn đỉnh cao.",
        "context_evidence": "Sửa lỗi máy dịch 'Điều đó giống như không thực tế. Cảm ơn vì điều chỉnh quay số của cậu theo hướng của tôi' (unreal, tuning your dial in my direction).",
        "notes": "Bảo toàn 1/1 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json",
        "label": "017",
        "proposal": (
            "Chuẩn luôn, người anh em.{TAG:0e000a0002000000} {TAG:0e002d000600040000cd0000}Sao cậu không kiểm tra lại túi đồ của mình một chút xem?{TAG:0e000a00000002002800}{TAG:0e0028000000040000cd0000} Tôi vừa nhét tặng cậu bản ghi âm buổi diễn đấy.{TAG:0e000a0007000400b4000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Player",
        "situation": "K.K. Slider tặng người chơi đĩa nhạc ghi âm buổi diễn vào túi đồ.",
        "context_evidence": "Xác nhận và chuẩn hóa nhãn K.K. tặng đĩa ghi âm (boot of the show), xưng người anh em phong trần, lưu bằng chứng vào ledger.",
        "notes": "Bảo toàn 5/5 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json",
        "label": "018",
        "proposal": (
            "{TAG:0e002d000400040000cd0000}Cảm ơn tất cả các bạn đã tới chung vui\n"
            "đêm nay nhé.{TAG:0e000a00000002002800} Âm nhạc của tôi sinh ra là để\n"
            "tự do, nên tôi định tặng cậu{TAG:0e006e0000000000}{TAG:0e000a0007000400b4000000}\n"
            "Ồ, tiếc thật đấy.{TAG:0e000a00000002002800}{TAG:0e002d000600040000cd0000} Túi đồ của cậu chật ních\n"
            "mất rồi, người anh em ơi.{TAG:0e000a0007000400b4000000}{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}{TAG:0e002d000500040000cd0000}Hãy cất bớt đồ đi rồi quay lại\n"
            "gặp tôi nhé, hiểu ý tôi chứ?{TAG:0e000a0007000400b4000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Player / Audience",
        "situation": "K.K. Slider định tặng đĩa nhạc nhưng phát hiện túi đồ người chơi đã đầy.",
        "context_evidence": "Sửa lỗi máy dịch 'quay cảnh này', 'lực cản', 'chật cứng vào tường, bố ơi' (packed to the walls, daddio), 'mất ít hàng' (lose some goods).",
        "notes": "Bảo toàn 11/11 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json",
        "label": "019",
        "proposal": (
            "{TAG:0e002d000400040000cd0000}Cảm ơn tất cả mọi người.{TAG:0e000a00070004003c000000}{TAG:0e0028000000040000cd0000} Tôi sẽ gửi tặng mọi người\n"
            "bài hát hôm nay qua bưu thiếp nhé.{TAG:0e000a0007000400b4000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Audience",
        "situation": "K.K. Slider thông báo sẽ gửi bài hát qua bưu thiếp khi người chơi là khách đảo.",
        "context_evidence": "Sửa lệch persona nghiêm trọng 'Anh sẽ gửi cho em tất cả bài hát...' -> Tôi sẽ gửi tặng mọi người...",
        "notes": "Bảo toàn 4/4 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json",
        "label": "020",
        "proposal": (
            "{TAG:0e002d000400040000cd0000}Chúc mừng sinh nhật nhé, người anh em.{TAG:0e000a0002000000} Lại hoàn thành\n"
            "một vòng quay quanh mặt trời rồi đấy, cảm giác\n"
            "phiêu thật tuyệt đỉnh.{TAG:0e000a0007000400b4000000}{TAG:0e00000004000000}{TAG:0e002d000500040000cd0000}Hãy nhớ kiểm tra hòm thư để nhận đĩa thu âm\n"
            "buổi diễn hôm nay nhé. Cảm được chứ,\n"
            "{TAG:0e006e0010000000}?{TAG:0e000a0007000400b4000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Player (Birthday)",
        "situation": "K.K. Slider chúc mừng sinh nhật người chơi và bảo kiểm tra hòm thư nhận đĩa thu âm.",
        "context_evidence": "Sửa máy dịch ngớ ngẩn 'Ngày nến vui vẻ anh nhé', 'thư ốc' (snail mail) -> hòm thư, 'khởi động' (boot) -> đĩa thu âm, 'Cậu đào?' (You dig?) -> Cảm được chứ?",
        "notes": "Bảo toàn 7/7 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json",
        "label": "021",
        "proposal": (
            "{TAG:0e002d000400040000cd0000}Chúc mừng sinh nhật nhé, người anh em.{TAG:0e000a0002000000} Lại hoàn thành\n"
            "một vòng quay quanh mặt trời rồi đấy, cảm giác\n"
            "phiêu thật tuyệt đỉnh.{TAG:0e000a0007000400b4000000}{TAG:0e00000004000000}{TAG:0e002d000500040000cd0000}Dù sao thì, nhớ kiểm tra túi đồ để lấy đĩa thu âm\n"
            "buổi diễn hôm nay nhé. Cảm được chứ,\n"
            "{TAG:0e006e0010000000}?{TAG:0e000a0007000400b4000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Player (Birthday)",
        "situation": "K.K. Slider chúc mừng sinh nhật và bảo kiểm tra túi đồ nhận đĩa thu âm.",
        "context_evidence": "Sửa máy dịch xưng anh - em lệch lạc, sửa khởi động / đào, đồng bộ phong cách beatnik phóng khoáng.",
        "notes": "Bảo toàn 7/7 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json",
        "label": "022",
        "proposal": (
            "{TAG:0e002d000600040000cd0000}Chúc mừng sinh nhật nhé, người anh em.{TAG:0e000a0002000000} Lại hoàn thành\n"
            "một vòng quay quanh mặt trời rồi đấy, cảm giác\n"
            "phiêu thật tuyệt đỉnh.{TAG:0e000a0007000400b4000000}{TAG:0e00000004000000}{TAG:0e002d000500040000cd0000}Hãy nhớ kiểm tra hòm thư để nhận đĩa thu âm\n"
            "buổi diễn hôm nay nhé. Cảm được chứ,\n"
            "{TAG:0e006e0010000000}?{TAG:0e000a0007000400b4000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Player (Birthday)",
        "situation": "K.K. Slider chúc mừng sinh nhật và nhắc kiểm tra hòm thư.",
        "context_evidence": "Sửa máy dịch Ngày nến / thư ốc / khởi động / cậu đào.",
        "notes": "Bảo toàn 7/7 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json",
        "label": "023",
        "proposal": (
            "Buổi diễn của tôi đến đây là kết thúc. Cảm ơn tất cả\n"
            "các bạn tuyệt vời đã tới chung vui\n"
            "đêm nay.{TAG:0e000a0007000400b4000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Audience",
        "situation": "K.K. Slider chào khán giả kết thúc buổi diễn.",
        "context_evidence": "Sửa lỗi máy dịch 'Đó là từ tôi. Cảm ơn tất cả cậu là những người xinh đẹp vì đã làm hiện trường' (making the scene).",
        "notes": "Bảo toàn 1/1 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json",
        "label": "024",
        "proposal": (
            "{TAG:0e002d000400040000cd0000}Tôi sẽ gửi những lời chúc mừng sinh nhật của mọi người vào\n"
            "hòm thư cho cậu sau khi buổi diễn kết thúc nhé.{TAG:0e000a0002000000}{TAG:0e002d000500040000cd0000}\n"
            "Cứ thong thả đọc khi có thời gian.{TAG:0e000a0007000400b4000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Player",
        "situation": "K.K. Slider nói về việc chuyển các tin nhắn chúc mừng sinh nhật từ dân làng vào hòm thư người chơi.",
        "context_evidence": "Sửa máy dịch lệch nhân vật 'Anh sẽ nhét tin nhắn chúc mừng sinh nhật em vào thư...' -> Tôi sẽ gửi những lời chúc mừng sinh nhật của mọi người vào hòm thư...",
        "notes": "Bảo toàn 4/4 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json",
        "label": "025",
        "proposal": (
            "{TAG:0e002d000500040000cd0000}Cảm ơn tất cả các bạn đã tới hòa mình cùng\n"
            "đêm diễn hôm nay.{TAG:0e000a0007000400b4000000}{TAG:0e00000004000000}{TAG:0e002d000500040000cd0000}Âm nhạc của tôi sinh ra là để tự do, nên hãy\n"
            "ngó hòm thư để nhận đĩa thu âm mới toanh của\n"
            "buổi diễn nhé.{TAG:0e000a00000002002800} Cảm được chứ, {TAG:0e006e0010000000}?{TAG:0e000a0007000400b4000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Player / Audience",
        "situation": "K.K. Slider chào tạm biệt và nhắn người chơi kiểm tra thư.",
        "context_evidence": "Sửa máy dịch 'quay cảnh này', 'khởi động mới', 'Đào, {Player}?'.",
        "notes": "Bảo toàn 7/7 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json",
        "label": "026",
        "proposal": (
            "{TAG:0e002d000500040000cd0000}Cảm ơn tất cả các bạn đã tới hòa mình cùng\n"
            "đêm diễn hôm nay.{TAG:0e000a0007000400b4000000}{TAG:0e00000004000000}{TAG:0e002d000500040000cd0000}Âm nhạc của tôi sinh ra là để tự do,\n"
            "nên hãy ngó hòm thư để nhận đĩa thu âm mới toanh\n"
            "của buổi diễn nhé, cảm được chứ?{TAG:0e000a0007000400b4000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Audience",
        "situation": "K.K. Slider kết thúc concert, nhắn khán giả kiểm tra hòm thư.",
        "context_evidence": "Sửa quay cảnh này, khởi động chương trình, cậu hiểu không.",
        "notes": "Bảo toàn 5/5 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json",
        "label": "027",
        "proposal": (
            "{TAG:0e002d000500040000cd0000}Cảm ơn tất cả các bạn đã tới hòa mình cùng\n"
            "đêm diễn hôm nay.{TAG:0e000a0007000400b4000000}{TAG:0e00000004000000}{TAG:0e002d000500040000cd0000}Âm nhạc của tôi sinh ra là để tự do,\n"
            "nên hãy kiểm tra hòm thư để nhận đĩa thu âm mới toanh\n"
            "của buổi diễn nhé, cảm được chứ?{TAG:0e000a0007000400b4000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Audience",
        "situation": "K.K. Slider kết thúc concert, nhắc check mail.",
        "context_evidence": "Sửa máy dịch tương tự 026.",
        "notes": "Bảo toàn 5/5 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json",
        "label": "029",
        "proposal": (
            "{TAG:0e002d000500040000cd0000}Mãi giữ trọn chất riêng nhé, {TAG:0e006e0008000000}.{TAG:0e000a0002000000} Hòn đảo này\n"
            "thực sự là một nơi tràn đầy xúc cảm.{TAG:0e000a0007000400b4000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Island / Audience",
        "situation": "K.K. Slider gửi lời nhắn tới toàn hòn đảo sau buổi diễn.",
        "context_evidence": "Sửa máy dịch ngây ngô 'Hãy luôn đúng nhé, {Island}. Cậu là một nơi thực sự hấp dẫn' (Stay true, groovy place).",
        "notes": "Bảo toàn 4/4 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json",
        "label": "030",
        "proposal": (
            "{TAG:0e002d000500040000cd0000}Nhân tiện, tuần nào tôi cũng ghé qua đây diễn.{TAG:0e000a00000002002800}\n"
            "Bất cứ khi nào con tim thôi thúc muốn nghe nhạc, cứ ghé qua nhé, người anh em.{TAG:0e000a0007000400b4000000}"
        ),
        "speaker": "K.K. Slider",
        "listener": "Player",
        "situation": "K.K. Slider nhắc người chơi tuần nào mình cũng tới đảo biểu diễn.",
        "context_evidence": "Xác nhận và chuẩn hóa nhãn K.K. Slider mời ghé nghe nhạc hàng tuần, lưu bằng chứng vào ledger.",
        "notes": "Bảo toàn 3/3 tag chuẩn thứ tự và hex.",
    },

    # --- TalkSNpc_USen/tkk/SP_tkk.msbt.json (14 entries) ---
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk.msbt.json",
        "label": "002",
        "proposal": (
            "{TAG:0e002d000600040000cd0000}Còn chần chừ gì nữa thế, nhóc?{TAG:0e000a00000002002800} {TAG:0e0028000000040000cd0000}Cứ kiếm một chỗ\n"
            "ngồi đi,{TAG:0e000a0001000000} rồi tôi sẽ bắt đầu gảy đàn ngay đây."
        ),
        "speaker": "K.K. Slider",
        "listener": "Player",
        "situation": "K.K. Slider giục người chơi ngồi xuống để bắt đầu chơi đàn.",
        "context_evidence": "Sửa máy dịch 'Cậu lấy một ngồi đi, và tôi sẽ bắt tay vào chơi' (You take a seat, and I'll get my paws to playin').",
        "notes": "Bảo toàn 4/4 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk.msbt.json",
        "label": "003",
        "proposal": (
            "{TAG:0e002d000600040000cd0000}Sao cậu không kiếm chỗ ngồi và gác chân\n"
            "thư giãn đi nào?{TAG:0e000a0004000000}{TAG:0e0028000000040000cd0000} Nhắn với cả bạn bè\n"
            "của cậu nữa nhé,{TAG:0e000a0002000000} {TAG:0e002d000500040000cd0000}để tôi còn bắt đầu buổi diễn."
        ),
        "speaker": "K.K. Slider",
        "listener": "Player",
        "situation": "K.K. Slider mời người chơi và bạn bè ngồi xuống thư giãn nghe đàn.",
        "context_evidence": "Sửa máy dịch thảm họa 'Sao em không ngồi xuống và đứng lên đôi chân của cậu? Hãy chuyển lời tới cậu các cậu nữa nhé, để mình bắt đầu nhé' (put up your feet, pass the word).",
        "notes": "Bảo toàn 5/5 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk.msbt.json",
        "label": "004",
        "proposal": (
            "Tôi đã sẵn sàng biểu diễn rồi.{TAG:0e000a0004000000} {TAG:0e002d000600040000cd0000}Sao cậu không\n"
            "tìm một chỗ ngồi{TAG:0e000a0001000000} rồi lắng nghe giai điệu nhỉ, cảm được chứ?"
        ),
        "speaker": "K.K. Slider",
        "listener": "Player",
        "situation": "K.K. Slider sẵn sàng biểu diễn, bảo người chơi kiếm chỗ ngồi.",
        "context_evidence": "Sửa máy dịch 'Sao em không ngồi xuống và bắt sóng, cậu hiểu không?'.",
        "notes": "Bảo toàn 3/3 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk.msbt.json",
        "label": "005",
        "proposal": (
            "{TAG:0e002d000600040000cd0000}Tôi sẽ bắt đầu chơi đàn {TAG:0e000000030002000100}ngay khi tất cả mọi người\n"
            "an tọa{TAG:0e00000003000200ffff}.{TAG:0e000a0004000000} {TAG:0e0028000000040000cd0000}Bảo với mọi người là cần phải\n"
            "{TAG:0e000a0002000000}{TAG:0e002d000500040000cd0000}ngồi xuống thì mới phiêu được nhé."
        ),
        "speaker": "K.K. Slider",
        "listener": "Player",
        "situation": "K.K. Slider yêu cầu tất cả mọi người có mặt phải ngồi xuống thì mới bắt đầu biểu diễn.",
        "context_evidence": "Sửa jammin' để nguyên, sửa 'sit down to get down' (chơi chữ jazz) -> ngồi xuống thì mới phiêu được.",
        "notes": "Bảo toàn 7/7 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk.msbt.json",
        "label": "006",
        "proposal": (
            "Tôi sắp bắt đầu rồi.{TAG:0e000a0004000000}{TAG:0e002d000600040000cd0000} Cậu sẽ tìm\n"
            "một chỗ ngồi và thưởng thức buổi diễn của tôi chứ, hả?{TAG:0e000a0002000000}\n"
            "Tuyệt.{TAG:0e000a0002000000}{TAG:0e002d000500040000cd0000} Bắt đầu chương trình thôi nào."
        ),
        "speaker": "K.K. Slider",
        "listener": "Player",
        "situation": "K.K. Slider hỏi người chơi có ngồi nghe trọn set diễn không rồi bắt đầu.",
        "context_evidence": "Sửa lỗi máy dịch hài hước 'Anh sẽ là cảnh sát ngồi xuống và kiểm tra bộ của tôi nhé?' (cop a seat and check out my set).",
        "notes": "Bảo toàn 5/5 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk.msbt.json",
        "label": "007_a",
        "proposal": "{TAG:0e0028002500040000cd0000}Biểu diễn đi nào!",
        "speaker": "Player",
        "listener": "K.K. Slider",
        "situation": "Tùy chọn phản hồi của người chơi khi K.K. Slider hỏi có muốn nghe nhạc không.",
        "context_evidence": "Sửa máy dịch vô lý 'Nói mình nghe xem nào!' (Let's hear it!) -> Biểu diễn đi nào!",
        "notes": "Bảo toàn 1/1 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk.msbt.json",
        "label": "008",
        "proposal": (
            "{TAG:0e002d000600040000cd0000}Tuyệt vời.{TAG:0e000a00000002002800} {TAG:0e002d000500040000cd0000}Vậy thì sao cậu không kiếm\n"
            "một chỗ ngồi đi,{TAG:0e000a0002000000} để tôi còn bắt đầu biểu diễn."
        ),
        "speaker": "K.K. Slider",
        "listener": "Player",
        "situation": "K.K. Slider hào hứng khi người chơi đồng ý nghe đàn, bảo tìm chỗ ngồi.",
        "context_evidence": "Sửa máy dịch 'Hấp dẫn... Thế còn cậu thì sao ngồi xuống đi' (Groovy... cop a seat).",
        "notes": "Bảo toàn 4/4 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk.msbt.json",
        "label": "009",
        "proposal": (
            "{TAG:0e002d000600040000cd0000}Tuyệt vời.{TAG:0e000a00000002002800} {TAG:0e002d000500040000cd0000}Vậy thì sao cậu không kiếm\n"
            "một chỗ ngồi đi,{TAG:0e000a0002000000} để tôi còn bắt đầu biểu diễn.{TAG:0e00000004000000}Nếu cậu có bạn bè cũng muốn lắng nghe\n"
            "giai điệu,{TAG:0e000a0002000000} {TAG:0e002d000600040000cd0000}sao không bảo họ tìm chỗ ngồi\n"
            "cùng luôn nhỉ?"
        ),
        "speaker": "K.K. Slider",
        "listener": "Player",
        "situation": "K.K. Slider bảo người chơi và bạn bè cùng kiếm chỗ ngồi để diễn.",
        "context_evidence": "Sửa máy dịch thô 'sao không bảo họ chộp lấy một chỗ ngồi quá?'.",
        "notes": "Bảo toàn 7/7 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk.msbt.json",
        "label": "010",
        "proposal": "Tùy cậu vậy.{TAG:0e000a0002000000} Hẹn gặp lại cậu\nlần sau nhé{TAG:0e006e0000000000}",
        "speaker": "K.K. Slider",
        "listener": "Player",
        "situation": "Người chơi từ chối nghe nhạc, K.K. Slider chào tạm biệt.",
        "context_evidence": "Sửa máy dịch ngớ ngẩn 'Bắt lấy em lần sau' (Catch you next time) -> Hẹn gặp lại cậu lần sau nhé.",
        "notes": "Bảo toàn 2/2 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk.msbt.json",
        "label": "011",
        "proposal": (
            "Tôi vừa định thu dọn đàn rời khỏi\n"
            "đây rồi đấy.{TAG:0e000a00000002002800} {TAG:0e002d000500040000cd0000}Nhưng tôi nghĩ mình vẫn có thể nán lại\n"
            "chơi thêm một bản nhạc cuối cùng{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Cũng sắp hết giờ rồi, nên{TAG:0e000a0002000000}{TAG:0e002d000600040000cd0000} cậu\n"
            "có phiền nếu tôi bắt đầu gảy đàn luôn không?"
        ),
        "speaker": "K.K. Slider",
        "listener": "Player",
        "situation": "K.K. Slider sắp hết giờ diễn (gần nửa đêm), nhưng vẫn nán lại chơi thêm bản nhạc cuối cùng cho người chơi.",
        "context_evidence": "Sửa lỗi máy dịch thảm họa 'đập chân ra của đây', 'bóp được ở một số cuối cùng', 'giờ làm tròn' (beat feet, squeeze in one last number, round-up time).",
        "notes": "Bảo toàn 7/7 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk.msbt.json",
        "label": "081",
        "proposal": (
            "Tôi sẽ bắt đầu nhận yêu cầu bài hát vào khoảng\n"
            "{TAG:0e000000030002000100}6 giờ tối{TAG:0e00000003000200ffff}.{TAG:0e000a0001000000}{TAG:0e002d000500040000cd0000} Lúc đó nhớ ghé qua nghe nhé, hiểu chứ?"
        ),
        "speaker": "K.K. Slider",
        "listener": "Player",
        "situation": "K.K. Slider thông báo ban ngày chưa nhận yêu cầu, phải chờ đến 6 giờ tối.",
        "context_evidence": "Sửa lỗi dịch máy 'xung quanh 6 giờ chiều', 'Đến bắt tôi đi, cậu đào à?' (Come catch me then, you dig?).",
        "notes": "Bảo toàn 4/4 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk.msbt.json",
        "label": "082",
        "proposal": (
            "Tôi chẳng đòi hỏi gì nhiều đâu.{TAG:0e000a00000002001e00} Chỉ một chiếc ghế đẩu\n"
            "để ngồi, một bài hát để cất lên,{TAG:0e000a0002000000}{TAG:0e002d000500040000cd0000} cùng vài người bạn\n"
            "quây quần lắng nghe là đủ rồi."
        ),
        "speaker": "K.K. Slider",
        "listener": "Player",
        "situation": "K.K. Slider tâm sự về lý tưởng âm nhạc mộc mạc đường phố.",
        "context_evidence": "Sửa máy dịch thô 'Ghế đẩu để ngồi bật lên, một bài hát để hát, và vài người tụ tập lại để nghe nó' -> văn phong mộc mạc lãng tử.",
        "notes": "Bảo toàn 3/3 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk.msbt.json",
        "label": "083",
        "proposal": (
            "{TAG:0e002d000400040000cd0000}Này,{TAG:0e000a0001000000} có gì mới không?{TAG:0e000a0004000000}{TAG:0e0028000000040000cd0000} Tôi là {TAG:0e000000030002000300}K.K.\n"
            "Slider{TAG:0e00000003000200ffff}.{TAG:0e000a00000002002800} Tôi ghé qua đây chơi nhạc một thời gian\n"
            "trước khi lại tiếp tục lên đường lưu diễn.{TAG:0e00000004000000}Hiện tại tôi chưa nhận yêu cầu bài hát đâu.{TAG:0e000a0002000000}{TAG:0e002d000500040000cd0000}\n"
            "Tôi chỉ muốn đàn hát tự do theo cảm xúc thôi.{TAG:0e000a0002000000} Cứ để\n"
            "âm nhạc dẫn lối đến bất cứ nơi nào nó muốn.\n"
            "Tôi sẽ bắt đầu nhận yêu cầu bài hát vào khoảng\n"
            "{TAG:0e000000030002000100}6 giờ tối{TAG:0e00000003000200ffff}.{TAG:0e000a0001000000}{TAG:0e002d000500040000cd0000} Lúc đó nhớ ghé qua nghe nhé, hiểu chứ?"
        ),
        "speaker": "K.K. Slider",
        "listener": "Player",
        "situation": "K.K. Slider lần đầu tự giới thiệu bản thân vào ban ngày trước buổi diễn tối.",
        "context_evidence": "Sửa máy dịch tai hại 'chơi phép giai điệu', 'nhấn con đường', 'Đến bắt tôi đi, cậu đào à?'.",
        "notes": "Bảo toàn 15/15 tag chuẩn thứ tự và hex.",
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk.msbt.json",
        "label": "084",
        "proposal": (
            "{TAG:0e002d000400040000cd0000}Này,{TAG:0e000a0002000000} có gì mới không?{TAG:0e000a0004000000} Hôm nay tôi lại biểu diễn\n"
            "thêm một buổi nữa trước khi tiếp tục\n"
            "lên đường lưu diễn đây.{TAG:0e00000004000000}Hiện tại tôi chưa nhận yêu cầu bài hát đâu.{TAG:0e000a0002000000}{TAG:0e002d000500040000cd0000}\n"
            "Tôi chỉ muốn đàn hát tự do theo cảm xúc thôi.{TAG:0e000a0002000000} Cứ để\n"
            "âm nhạc dẫn lối đến bất cứ nơi nào nó muốn.\n"
            "Tôi sẽ bắt đầu nhận yêu cầu bài hát vào khoảng\n"
            "{TAG:0e000000030002000100}6 giờ tối{TAG:0e00000003000200ffff}.{TAG:0e000a0001000000}{TAG:0e002d000500040000cd0000} Lúc đó nhớ ghé qua nghe nhé, hiểu chứ?"
        ),
        "speaker": "K.K. Slider",
        "listener": "Player",
        "situation": "K.K. Slider chào người chơi khi tổ chức buổi diễn thêm (chủ nhật hoặc dịp sự kiện).",
        "context_evidence": "Sửa máy dịch ngớ ngẩn 'Tôi đang mặc đồ một chương trình khác hôm nay trước khi tôi nhấn con đường nữa', 'Đến bắt tôi đi, cậu đào à?' (putting on another show before I hit the road).",
        "notes": "Bảo toàn 11/11 tag chuẩn thứ tự và hex.",
    },
]

def main():
    dry_run = "--dry-run" in sys.argv
    print(f"=== Applying Milestone 9 ({len(REMEDIATIONS)} remediations) [dry_run={dry_run}] ===")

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

    print(f"=== Successfully processed {total_applied} entries in Milestone 9! ===")

if __name__ == "__main__":
    main()
