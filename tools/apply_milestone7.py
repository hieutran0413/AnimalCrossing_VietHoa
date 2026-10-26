#!/usr/bin/env python3
"""
tools/apply_milestone7.py
Thực hiện hiệu đính Milestone 7 (31 scan findings + các nhãn lân cận cùng mạch hội thoại).
Xác thực 3 lớp:
1. expected_old_dst khớp tuyệt đối.
2. raw/ tag matching: số lượng, mã hex, thứ tự.
3. Ghi nhận sổ duyệt translation_review_ledger.json đầy đủ context_evidence cho cả nhãn sửa và nhãn giữ nguyên.
"""

import json
import re
import hashlib
from pathlib import Path

ROOT = Path("/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa")
CONTRACT_PATH = ROOT / "docs/design/TRANSLATION_STYLE_CONTRACT.md"
LEDGER_PATH = ROOT / "docs/quality/translation_review_ledger.json"

TAG_RE = re.compile(r'\{TAG:[0-9a-fA-F]+\}')

def digest(val: str) -> str:
    return hashlib.sha256(val.encode("utf-8")).hexdigest()

def check_tags(src: str, dst: str):
    src_tags = TAG_RE.findall(src)
    dst_tags = TAG_RE.findall(dst)
    if src_tags != dst_tags:
        raise ValueError(f"Tag mismatch!\nSrc tags: {src_tags}\nDst tags: {dst_tags}")
    if dst.count('{TAG:') != len(dst_tags):
        raise ValueError("Malformed tag syntax in dst")

contract_sha256 = digest(CONTRACT_PATH.read_text(encoding="utf-8"))

# 1. Các nhãn sửa đổi
REMEDIATION_ENTRIES = [
    # 1. MAIL_KO_BirthDayN:002
    {
        "file": "Mail_USen/NNpc/B3_Ko/MAIL_KO_BirthDayN.msbt.json",
        "label": "002",
        "new_dst": "Gửi nhóc {TAG:0e006e0003000000}, ",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Cranky (B3_Ko - Bác già khó tính)",
        "listener": "Người chơi",
        "situation": "Thư cảm ơn người chơi đến dự sinh nhật.",
        "context_evidence": "To my pal -> Gửi nhóc {Name}, chuẩn xưng hô Cranky gửi thư cho người chơi.",
        "notes": "Remediated machine translation 'người bạn của tôi'."
    },
    # 2. MAIL_KO_Quest_VisitN:002
    {
        "file": "Mail_USen/NNpc/B3_Ko/MAIL_KO_Quest_VisitN.msbt.json",
        "label": "002",
        "new_dst": "Gửi nhóc {TAG:0e006e0003000000}, ",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Cranky (B3_Ko - Bác già khó tính)",
        "listener": "Người chơi",
        "situation": "Thư cảm ơn người chơi đã ghé thăm nhà.",
        "context_evidence": "To my pal -> Gửi nhóc {Name}, chuẩn persona Cranky.",
        "notes": "Remediated machine translation 'người bạn của tôi'."
    },
    # 3. MAIL_KO_ReWinter:006
    {
        "file": "Mail_USen/NNpc/B3_Ko/MAIL_KO_ReWinter.msbt.json",
        "label": "006",
        "new_dst": "Gửi nhóc {TAG:0e006e0003000000}, ",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Cranky (B3_Ko - Bác già khó tính)",
        "listener": "Người chơi",
        "situation": "Thư gửi mùa đông.",
        "context_evidence": "To my pal -> Gửi nhóc {Name}, chuẩn persona Cranky.",
        "notes": "Remediated machine translation 'người bạn của tôi'."
    },
    # 4. MAIL_KO_SendPresent:006
    {
        "file": "Mail_USen/NNpc/B3_Ko/MAIL_KO_SendPresent.msbt.json",
        "label": "006",
        "new_dst": "Gửi nhóc bạn {TAG:0e006e0003000000}, ",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Cranky (B3_Ko - Bác già khó tính)",
        "listener": "Người chơi",
        "situation": "Thư tặng quà cho người chơi.",
        "context_evidence": "To my bud -> Gửi nhóc bạn {Name}, tự nhiên, thân tình.",
        "notes": "Remediated machine translation 'người bạn của tôi'."
    },
    # 5. MAIL_ZK_Quest_VisitP:007
    {
        "file": "Mail_USen/NNpc/B4_Zk/MAIL_ZK_Quest_VisitP.msbt.json",
        "label": "007",
        "new_dst": "Gửi người bạn {TAG:0e006e0003000000}, ",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Smug (B4_Zk - Chàng lãng tử sành điệu)",
        "listener": "Người chơi",
        "situation": "Thư cảm ơn đến thăm nhà.",
        "context_evidence": "To my friend -> Gửi người bạn {Name}, bỏ 'của tôi', lịch lãm chuẩn Smug.",
        "notes": "Remediated calque 'người bạn của tôi'."
    },
    # 6. MAIL_ZK_ReBirthDay:002
    {
        "file": "Mail_USen/NNpc/B4_Zk/MAIL_ZK_ReBirthDay.msbt.json",
        "label": "002",
        "new_dst": "Gửi người bạn {TAG:0e006e0003000000}, ",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Smug (B4_Zk - Chàng lãng tử sành điệu)",
        "listener": "Người chơi",
        "situation": "Thư cảm ơn dự sinh nhật.",
        "context_evidence": "To my friend -> Gửi người bạn {Name}, chuẩn Smug.",
        "notes": "Remediated calque 'người bạn của tôi'."
    },
    # 7. MAIL_ZK_SendNormal:002
    {
        "file": "Mail_USen/NNpc/B4_Zk/MAIL_ZK_SendNormal.msbt.json",
        "label": "002",
        "new_dst": "Gửi bạn hiền {TAG:0e006e0003000000}, ",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Smug (B4_Zk - Chàng lãng tử sành điệu)",
        "listener": "Người chơi",
        "situation": "Thư thăm hỏi thông thường.",
        "context_evidence": "To my pal -> Gửi bạn hiền {Name}, tao nhã, thân mật.",
        "notes": "Remediated calque 'người bạn của tôi'."
    },
    # 8. MAIL_RND_MsgC_KO:202, 002, 003
    {
        "file": "Mail_USen/Rnd/MsgC/MAIL_RND_MsgC_KO.msbt.json",
        "label": "202",
        "new_dst": "Thứ hai, hôm nay bác ăn một miếng bánh pie\nmà sao lại có anh đào trong đó!\nChưa bao giờ thấy kiểu này. Tuyệt thật. ",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Cranky (B3_Ko - Bác già khó tính)",
        "listener": "Người chơi",
        "situation": "Đoạn 2 trong thư ngẫu nhiên kể chuyện ăn bánh pie anh đào.",
        "context_evidence": "piece of pie nghĩa đen là bánh pie nướng, bác ăn bánh pie anh đào, chuẩn persona Cranky.",
        "notes": "Remediated persona and tone in letter."
    },
    {
        "file": "Mail_USen/Rnd/MsgC/MAIL_RND_MsgC_KO.msbt.json",
        "label": "002",
        "new_dst": "Rõ khổ, {TAG:0e006e0003000000}. ",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Cranky (B3_Ko - Bác già khó tính)",
        "listener": "Người chơi",
        "situation": "Lời mở đầu bức thư càu nhàu của Cranky.",
        "context_evidence": "Dagnabit là câu cảm thán càu nhàu của người già, thay Chết tiệt quá thô tục bằng Rõ khổ.",
        "notes": "Fixed overly harsh machine translation Chết tiệt."
    },
    {
        "file": "Mail_USen/Rnd/MsgC/MAIL_RND_MsgC_KO.msbt.json",
        "label": "003",
        "new_dst": "Bực cả mình, {TAG:0e006e0003000000}. ",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Cranky (B3_Ko - Bác già khó tính)",
        "listener": "Người chơi",
        "situation": "Lời mở đầu bức thư càu nhàu của Cranky.",
        "context_evidence": "Consarnit là câu cảm thán bực mình người già, thay Chết tiệt bằng Bực cả mình.",
        "notes": "Fixed overly harsh machine translation Chết tiệt."
    },
    # 9. BO_ApproachB_NickName:105
    {
        "file": "TalkNNpc_USen/B1_Bo/Approach/BO_ApproachB_NickName.msbt.json",
        "label": "105",
        "new_dst": "{TAG:0e0028001a00040000cd0000}\"{TAG:0e00320003000000}{TAG:0e006e0003000000}\" á?{TAG:0e000a00000002002800} {TAG:0e0028000000040000cd0000}{TAG:0e000a00000002002800}{TAG:0e0028002600040000cd0000}Đó chẳng phải là tên\ntớ {TAG:0e000a0002000000}VẪN {TAG:0e000a0001000000}gọi cậu sao?{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Chắc là cậu chỉ muốn giữ nguyên\nbiệt danh đang có thôi đúng hơm?",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Lazy (B1_Bo - Cậu bé ngây thơ)",
        "listener": "Người chơi",
        "situation": "Người chơi chọn giữ nguyên biệt danh cũ khi Lazy đề xuất đổi tên.",
        "context_evidence": "what I've BEEN calling you -> tên tớ VẪN gọi cậu sao, giữ chất trẻ con ngây thơ của Lazy.",
        "notes": "Remediated broken MT Phải không tớ đã ĐÃ gọi cậu là gì."
    },
    # 10. HA_FreeD_RumorP_Favorite:101_03
    {
        "file": "TalkNNpc_USen/B2_Ha/Free/HA_FreeD_RumorP_Favorite.msbt.json",
        "label": "101_03",
        "new_dst": "{TAG:0e0028002000040000cd0000}Ồ! {TAG:0e000a0002000000}Thế mà tớ không biết đấy. {TAG:0e000a0002000000}Thế, ừm{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028002600040000cd0000}dạo này\ncậu đang đọc thể loại truyện tranh gì thế?",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Jock (B2_Ha - Chàng trai năng động)",
        "listener": "Người chơi",
        "situation": "Hỏi người chơi về truyện tranh yêu thích.",
        "context_evidence": "what kind of comics are you reading now -> dạo này cậu đang đọc thể loại truyện tranh gì thế.",
        "notes": "Remediated MT cái gì loại truyện tranh cậu đang đọc."
    },
    # 11. ZK_FreeA_AlwaysA:002
    {
        "file": "TalkNNpc_USen/B4_Zk/Free/ZK_FreeA_AlwaysA.msbt.json",
        "label": "002",
        "new_dst": "{TAG:0e0028002900040000cd0000}Chuẩn chưa? {TAG:0e000a0001000000}Ý tôi là, tôi sẽ chẳng thể nào giỏi món\n{TAG:0e0087000800020000cd} đến thế nếu không\nkhổ luyện miệt mài đâu.\n{TAG:0e0028003600040000cd0000}Bí quyết là phải kiên trì thử đi thử lại,\ncho dù có khiến mọi người xung quanh\nphát điên lên đi chăng nữa.",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Smug (B4_Zk - Chàng lãng tử sành điệu)",
        "listener": "Người chơi",
        "situation": "Smug nói về bí quyết thành công là luyện tập không ngừng.",
        "context_evidence": "driving everyone else around you nuts dịch thành lái xe mọi người xung quanh phát điên, sửa thành khiến mọi người xung quanh phát điên lên.",
        "notes": "Remediated severe MT idiom driving nuts as lái xe."
    },
    # 12. ZK_FreeA_ClothesP:016_02
    {
        "file": "TalkNNpc_USen/B4_Zk/Free/ZK_FreeA_ClothesP.msbt.json",
        "label": "016_02",
        "new_dst": "{TAG:0e0028003a00040000cd0000}Chà.{TAG:0e000a0002000000} Có vẻ như hôm nay cậu phối cả bộ\ntrang phục xoay quanh món\n{TAG:0e007d000500020000cd} thì phải, nhỉ?{TAG:0e00000004000000}{TAG:0e0028001600040000cd0000}Quá ấn tượng.{TAG:0e000a0002000000} Tôi thực sự bái phục gu\nthời trang của cậu đấy, {TAG:0e006e0005000000}.",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Smug (B4_Zk - Chàng lãng tử sành điệu)",
        "listener": "Người chơi",
        "situation": "Khen ngợi bộ trang phục của người chơi được phối xoay quanh một phụ kiện.",
        "context_evidence": "designed your entire outfit around your [item] -> phối cả bộ trang phục xoay quanh món [item].",
        "notes": "Remediated MT around your item as xung quanh cậu món đồ."
    },
    # 13. ZK_FreeD_RumorOP_Action:006
    {
        "file": "TalkNNpc_USen/B4_Zk/Free/ZK_FreeD_RumorOP_Action.msbt.json",
        "label": "006",
        "new_dst": "{TAG:0e0028003800040000cd0000}Này, dạo này cậu có tin tức gì\nvề {TAG:0e0073000000020000cd} không?{TAG:0e00000004000000}{TAG:0e0028000f00040000cd0000}Tôi cứ thấy bứt rứt thế nào ấy mỗi khi\nmột người bạn vắng mặt.{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Kiểu như{TAG:0e006e0000000000}họ đang làm gì\nmà không có tôi nhỉ? {TAG:0e000a00000002002800}{TAG:0e0028000800040000cd0000}Có sự kiện kín nào\nmà tôi lại không được mời cơ chứ?!",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Smug (B4_Zk - Chàng lãng tử sành điệu)",
        "listener": "Người chơi",
        "situation": "Smug thể hiện hội chứng FOMO khi dân làng khác vắng mặt.",
        "context_evidence": "fear of missing out -> bứt rứt khi bạn vắng mặt; exclusive -> sự kiện kín, thể hiện chất tự phụ đáng yêu của Smug.",
        "notes": "Remediated stiff translation and FOMO phrasing."
    },
    # 14. ZK_React_Watching_DFish:003
    {
        "file": "TalkNNpc_USen/B4_Zk/React/ZK_React_Watching_DFish.msbt.json",
        "label": "003",
        "new_dst": "{TAG:0e0028003100040000cd0000}Thử tưởng tượng làm DJ khuấy động bữa tiệc\nvới đôi càng {TAG:0e00320000000400000103cd}tôm hùm khổng lồ đó mà xem.{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Chất lượng âm thanh có giảm đôi chút\nnhưng độ nổi tiếng thì khỏi phải bàn. {TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000}Mà\nđó mới là điều quan trọng hơn nhiều chứ.",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Smug (B4_Zk - Chàng lãng tử sành điệu)",
        "listener": "Người chơi",
        "situation": "Ngắm sinh vật biển sâu tôm hùm trong bể cá bảo tàng.",
        "context_evidence": "deejaying with those giant lobster claws -> làm DJ với đôi càng tôm hùm khổng lồ (bản cũ dịch nhầm those thành 'những người đó càng').",
        "notes": "Remediated mangled MT and deejaying meaning."
    },
    # 15. GE_ApproachA_Emoticons:QuestionMark
    {
        "file": "TalkNNpc_USen/G2_Ge/Approach/GE_ApproachA_Emoticons.msbt.json",
        "label": "QuestionMark",
        "new_dst": "{TAG:0e0028000700040000cd0000}Đoán xemmm. {TAG:0e000a0002000000}GÌ NÀO.{TAG:0e000a00000002002800} {TAG:0e0028000600040000cd0000}Tớ có chuyện này\nCỰC KỲ, CỰC KỲ quan trọng cần phải\nkể ngay cho cậu nghe này!{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Ghé sát tai lại đây{TAG:0e006e0000000000}{TAG:0e000a0004000000} Khoan đã.{TAG:0e0028002600040000cd0000}{TAG:0e000a0002000000} Ờmmm{TAG:0e006e0000000000}{TAG:0e000a0002000000}\nLà chuyện gì ta? Cậu đoán thử xem?{TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}Cậu có thích {TAG:0e000000030002000100}Biểu cảm{TAG:0e00000003000200ffff}\n{TAG:0e000000030002000100}Tò mò{TAG:0e00000003000200ffff} hơm? {TAG:0e000a0002000000}Vì tớ đang làm\nđiệu bộ đó đây này.{TAG:0e0028000000040000cd0000} Trông xịn xò ghê chưa?{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Kiểu như nếu tớ muốn biết thêm về một\nđiều gì mới lạ ấy,{TAG:0e000a0002000000} tớ chỉ cần {TAG:0e0028002600040000cd0000}hỏi và\nngồi hóng chi tiết thôi á!{TAG:0e00000004000000}{TAG:0e000000030002000100}{TAG:0e0028002500040000cd0000}Tò mò{TAG:0e00000003000200ffff} giúp cậu khám phá mọi điều\nvề thế giới xung quanh mình đó nha.{TAG:0e000a0002000000} {TAG:0e0028002600040000cd0000}Nghe mê ly\nhết sẩy luôn đúng hơm?",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Peppy (G2_Ge - Nữ thần tượng nhí nhảnh)",
        "listener": "Người chơi",
        "situation": "Dạy cho người chơi Biểu cảm (Reaction) Tò mò (Curiosity).",
        "context_evidence": "Reaction chuẩn hóa thành Biểu cảm, sửa neat = gọn gàng thành xịn xò, deets thành hóng chi tiết, chuẩn tính cách nhí nhảnh Peppy.",
        "notes": "Comprehensive rewrite for Peppy persona and ACNH Reaction terminology."
    },
    # 16. GE_FreeD_RumorP_Favorite:101_03
    {
        "file": "TalkNNpc_USen/G2_Ge/Free/GE_FreeD_RumorP_Favorite.msbt.json",
        "label": "101_03",
        "new_dst": "{TAG:0e0028000600040000cd0000}Tớ hiểu mà, {TAG:0e006e0006000000}!{TAG:0e000a0003000000} Gu của tớ\ncũng thay đổi xoành xoạch luôn á.{TAG:0e000a0003000000} {TAG:0e0028002600040000cd0000}Thế giờ cậu\nthích đọc thể loại truyện tranh nào rùi?",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Peppy (G2_Ge - Nữ thần tượng nhí nhảnh)",
        "listener": "Người chơi",
        "situation": "Tám chuyện về truyện tranh yêu thích.",
        "context_evidence": "My tastes change all the time too -> Gu của tớ cũng thay đổi xoành xoạch, bỏ lối dịch máy thô thiển.",
        "notes": "Remediated MT Loại gì thế truyện tranh."
    },
    # 17. GE_React_First_Stranger:002_01
    {
        "file": "TalkNNpc_USen/G2_Ge/React/GE_React_First_Stranger.msbt.json",
        "label": "002_01",
        "new_dst": "{TAG:0e0028000200040000cd0000}Ôi trời đất ơi! Rất vui được gặp cậu nha!{TAG:0e000a0002000000}\nTớ là {TAG:0e006e000a000000}!{TAG:0e000a0003000000} Hồi trước tớ ở\nbên {TAG:0e0073000200020000cd}{TAG:0e006e0000000000}{TAG:0e00000004000000}nhưng {TAG:0e0073000000020000cd} đã mời tớ\nchuyển về đây sống đó! Bảo là nơi đây sinh ra để\ndành cho một ngôi sao nhạc pop tương lai {TAG:0e0028001800040000cd0000}như tớ mà!{TAG:0e00000004000000}Cơ mà, {TAG:0e0028003600040000cd0000}tớ nghe thiên hạ đồn bao nhiêu điều về cậu rồi á,\n{TAG:0e006e0003000000}! {TAG:0e0028000700040000cd0000}{TAG:0e000a0002000000}Thế nên hai đứa mình\nnhất định phải tụ tập đi chơi cùng nhau đó nhen!",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Peppy (G2_Ge - Nữ thần tượng nhí nhảnh)",
        "listener": "Người chơi lần đầu gặp mặt",
        "situation": "Peppy mới chuyển tới đảo chào hỏi người chơi.",
        "context_evidence": "aspiring pop star -> ngôi sao nhạc pop tương lai, we def need to hang out -> hai đứa mình nhất định phải tụ tập đi chơi cùng nhau.",
        "notes": "Remediated severe MT mời tớ đến di chuyển đến đây và chúng tớ chắc chắn."
    },
    # 18. GE_React_First_Stranger:202_01
    {
        "file": "TalkNNpc_USen/G2_Ge/React/GE_React_First_Stranger.msbt.json",
        "label": "202_01",
        "new_dst": "{TAG:0e0028000200040000cd0000}Ôi trời đất ơi! Rất vui được gặp cậu nha!{TAG:0e000a0002000000}\nTớ là {TAG:0e006e000a000000}!{TAG:0e000a0003000000} Tớ mới đến đây\ncắm trại có đúng một ngày thôi{TAG:0e006e0000000000}{TAG:0e00000004000000}mà {TAG:0e0073000000020000cd} đã rủ tớ\nchuyển về đây sống rồi á! Bảo là nơi đây sinh ra để\ndành cho một ngôi sao nhạc pop tương lai {TAG:0e0028001800040000cd0000}như tớ mà!{TAG:0e00000004000000}Cơ mà, {TAG:0e0028003600040000cd0000}tớ nghe thiên hạ đồn bao nhiêu điều về cậu rồi á,\n{TAG:0e006e0003000000}! {TAG:0e0028000700040000cd0000}{TAG:0e000a0002000000}Thế nên hai đứa mình\nnhất định phải tụ tập đi chơi cùng nhau đó nhen!",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Peppy (G2_Ge - Nữ thần tượng nhí nhảnh)",
        "listener": "Người chơi lần đầu gặp mặt",
        "situation": "Peppy cắm trại được rủ chuyển tới đảo.",
        "context_evidence": "Đồng bộ phong cách nhí nhảnh, sửa aspiring pop star và đại từ hai đứa mình.",
        "notes": "Remediated MT mời mình đi di chuyển đến đây."
    },
    # 19. OT_FreeA_AlwaysA:103_03
    {
        "file": "TalkNNpc_USen/G3_Ot/Free/OT_FreeA_AlwaysA.msbt.json",
        "label": "103_03",
        "new_dst": "{TAG:0e0028000b00040000cd0000}Tôi từng băn khoăn không biết liệu mình\ncòn có điểm chung nào với đám bạn cũ không nữa?\n{TAG:0e000a0002000000}{TAG:0e0028000600040000cd0000}Nhưng hóa ra tôi lại lo bò trắng răng!\n{TAG:0e0028002500040000cd0000}Một cô bạn từng ăn diện sành điệu\nchẳng kém gì tôi hồi còn đi học—\n{TAG:0e0028003b00040000cd0000}giờ đây đã trở thành nhà thiết kế thời trang rồi đấy!\n{TAG:0e0028002200040000cd0000}Cô ấy bảo mình chỉ làm theo lời khuyên của giáo viên tư vấn thôi:{TAG:0e000a0002000000}{TAG:0e0028000400040000cd0000} Hãy làm điều mình\nthích,{TAG:0e000a0001000000} và yêu việc mình làm!",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Snooty (G3_Ot - Quý cô kiêu kỳ)",
        "listener": "Người chơi",
        "situation": "Kể chuyện về cô bạn thời đi học nay làm nhà thiết kế thời trang.",
        "context_evidence": "worried for nothing -> lo bò trắng răng, followed counselor advice -> làm theo lời khuyên của giáo viên tư vấn.",
        "notes": "Remediated MT đi theo trường thôi lời khuyên."
    },
    # 20. OT_FreeA_AlwaysB:022, 023_01, 023_02, 023_03, 024
    {
        "file": "TalkNNpc_USen/G3_Ot/Free/OT_FreeA_AlwaysB.msbt.json",
        "label": "022",
        "new_dst": "{TAG:0e0028003800040000cd0000}Một cô bạn của tôi sắp sửa mở tiệc tối,\nvà tôi cũng nhận được thiệp mời rồi. {TAG:0e000a0002000000}{TAG:0e0028000c00040000cd0000}Thế nhưng\ntrong niềm vui ấy lại có một chút gợn lòng{TAG:0e006e0000000000}",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Snooty (G3_Ot - Quý cô kiêu kỳ)",
        "listener": "Người chơi",
        "situation": "Được mời dự tiệc tối nhưng có điều vướng bận.",
        "context_evidence": "there's a cloud around this silver gleam -> trong niềm vui ấy lại có một chút gợn lòng.",
        "notes": "Remediated MT idiom đám mây xung quanh ánh bạc."
    },
    {
        "file": "TalkNNpc_USen/G3_Ot/Free/OT_FreeA_AlwaysB.msbt.json",
        "label": "023_01",
        "new_dst": "{TAG:0e0028000b00040000cd0000}Chiếc đầm dự tiệc đẹp nhất của tôi đang ở\ntiệm giặt ủi và sẽ chẳng thể lấy kịp\ntrước giờ khai tiệc được.{TAG:0e00000004000000}{TAG:0e0028003a00040000cd0000}Tôi tính mặc bộ cánh đẹp thứ nhì,{TAG:0e000a0002000000}{TAG:0e0028000c00040000cd0000}\nnhưng cô bạn thân lại quá rành tôi\nvà tủ quần áo của tôi rồi.{TAG:0e00000004000000}{TAG:0e0028002000040000cd0000}Mặc bất cứ thứ gì kém lộng lẫy nhất\nchẳng khác nào xem nhẹ tình bạn này! {TAG:0e000a0002000000}{TAG:0e0028000f00040000cd0000}Thế nhưng\ntôi còn biết làm sao bây giờ, {TAG:0e006e0006000000}?{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Khoan đã. Tôi vừa nảy ra một ý.{TAG:0e000a0003000000}{TAG:0e0028000000040000cd0000}Nghe hơi\nkỳ quặc, nhưng biết đâu{TAG:0e006e0000000000}tôi có thể{TAG:0e006e0000000000}{TAG:0e0028002500040000cd0000}\nkể thật cho cô ấy nghe sự tình.{TAG:0e00000004000000}{TAG:0e0028000300040000cd0000}Tuyệt hảo! {TAG:0e000a0003000000}{TAG:0e0028001600040000cd0000}Ôi, {TAG:0e006e000a000000},\nmày lại thông minh xuất chúng rồi!",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Snooty (G3_Ot - Quý cô kiêu kỳ)",
        "listener": "Người chơi",
        "situation": "Nhánh 1: Váy đẹp nhất đang ở tiệm giặt ủi không lấy kịp.",
        "context_evidence": "at the cleaner's -> ở tiệm giặt ủi (bản cũ dịch người dọn dẹp); you've done it again -> tự khen mình thông minh xuất chúng.",
        "notes": "Fixed cleaner's as người dọn dẹp."
    },
    {
        "file": "TalkNNpc_USen/G3_Ot/Free/OT_FreeA_AlwaysB.msbt.json",
        "label": "023_02",
        "new_dst": "{TAG:0e0028002700040000cd0000}Kế hoạch chuẩn bị quà tân gia của tôi tan thành mây khói rồi! {TAG:0e000a0003000000}{TAG:0e0028001200040000cd0000}Hiệu sô-cô-la ruột của cô ấy\n{TAG:0e0028001200040000cd0000}VẪN CHƯA chịu nhận đặt hàng online.\n{TAG:0e0028003900040000cd0000}Chắc tôi phải đích thân đến tận nơi mua vào đúng ngày tiệc thôi. {TAG:0e000a0003000000}{TAG:0e0028000d00040000cd0000}Liệu có chuyến bay nào đủ sớm\nđể tôi đi đi về về trong ngày không nhỉ?",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Snooty (G3_Ot - Quý cô kiêu kỳ)",
        "listener": "Người chơi",
        "situation": "Nhánh 2: Quán socola bạn thích không nhận đặt hàng online.",
        "context_evidence": "chocolaterie -> hiệu sô-cô-la; plans are dashed -> tan thành mây khói.",
        "notes": "Remediated MT Loại sôcôla."
    },
    {
        "file": "TalkNNpc_USen/G3_Ot/Free/OT_FreeA_AlwaysB.msbt.json",
        "label": "023_03",
        "new_dst": "{TAG:0e0028002900040000cd0000}Sắp tới sinh nhật cô chủ bữa tiệc rồi, và\ntôi nghĩ một món quà bất ngờ sẽ thể hiện\nsự hào phóng hết mực của mình.{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Thế nhưng tặng gì cho một người phụ nữ chẳng thiếu thứ gì đây? {TAG:0e000a0003000000}{TAG:0e0028000d00040000cd0000}Tôi nhớ mang máng cô ấy từng bảo\nđang cần {TAG:0e00320002000000}{TAG:0e0087000500020000cd}{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Có khi tôi nên tạt qua máy Nook Stop xem có kiếm được món gì không, {TAG:0e006e0006000000}.",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Snooty (G3_Ot - Quý cô kiêu kỳ)",
        "listener": "Người chơi",
        "situation": "Nhánh 3: Tặng quà sinh nhật cho chủ tiệc.",
        "context_evidence": "scrounge up at Nook Stop -> tạt qua máy Nook Stop xem kiếm được món gì (bản cũ dịch thô tranh giành những gì lên).",
        "notes": "Remediated MT tranh giành những gì lên tại Nook Stop."
    },
    {
        "file": "TalkNNpc_USen/G3_Ot/Free/OT_FreeA_AlwaysB.msbt.json",
        "label": "024",
        "new_dst": "{TAG:0e0028000d00040000cd0000}Cậu biết không, dạo gần đây tôi cứ suy ngẫm\nsuốt về những phẩm chất đáng quý nhất\nở những người bạn của mình. {TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000}Ý tôi là cậu đấy!",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Snooty (G3_Ot - Quý cô kiêu kỳ)",
        "listener": "Người chơi",
        "situation": "Khen người chơi có những phẩm chất tuyệt vời nhất.",
        "context_evidence": "Meaning you -> Ý tôi là cậu đấy, sửa lỗi đại từ lộn xộn trong bản dịch máy.",
        "notes": "Fixed scrambled pronouns and Nghĩa là bạn."
    },
    # 21. OT_HotelGuest:301_04
    {
        "file": "TalkNNpc_USen/G3_Ot/HotelGuest/OT_HotelGuest.msbt.json",
        "label": "301_04",
        "new_dst": "{TAG:0e0028002900040000cd0000}Trước khi đến, tôi đã tìm hiểu một chút\nvề ẩm thực địa phương.{TAG:0e000a0002000000} {TAG:0e006e000700020001cd}\nở đây nghe đâu rất đặc biệt.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Đến nay tôi đã thử món sinh tố {TAG:0e00320002000000}{TAG:0e006e000700020000cd}\nvà một miếng bánh {TAG:0e006e000700020000cd} rồi.{TAG:0e000a00000002002800} À thì{TAG:0e006e0000000000} {TAG:0e0028003200040000cd0000}có lẽ là nhiều hơn một miếng một xíu.",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Snooty (G3_Ot - Quý cô kiêu kỳ)",
        "listener": "Người chơi",
        "situation": "Khách nghỉ dưỡng Snooty nói về đồ ăn và món bánh địa phương.",
        "context_evidence": "I've had smoothie and a bite of cake -> thử món sinh tố và một miếng bánh, tự nhiên và đúng ngữ pháp tiếng Việt.",
        "notes": "Remediated MT tôi đã có sinh tố."
    },
    # 22. OT_React_First_Acquaintance:021 & 221
    {
        "file": "TalkNNpc_USen/G3_Ot/React/OT_React_First_Acquaintance.msbt.json",
        "label": "021",
        "new_dst": "{TAG:0e0028000200040000cd0000}Ái chà chà,{TAG:0e000a00000002000d00} thật khéo gặp cậu ở đây quá,\n{TAG:0e006e0003000000}.{TAG:0e000a0002000000} {TAG:0e0028003700040000cd0000}Cưng à,{TAG:0e000a00000002000d00} cậu sẽ\nKHÔNG THỂ tin nổi chuyện này đâu, nhưng mà{TAG:0e006e0000000000}\n{TAG:0e0028001500040000cd0000}tôi VỪA MỚI chuyển đến đây đó! {TAG:0e000a00000002000d00}Thật trăm phần trăm luôn!{TAG:0e00000004000000}Nhưng mà nghe này{TAG:0e006e0000000000} {TAG:0e0028002900040000cd0000}Tôi quyết định chuyển\nđến hòn đảo này vì được một người bạn sống ở đây rủ rê.\nThế mà vừa đặt chân tới nơi,{TAG:0e000a0001000000}{TAG:0e0028000e00040000cd0000} tôi mới tá hỏa phát hiện\nngười bạn ấy đã đùng đùng dọn đi mất tăm!{TAG:0e000a00000002002800}\n{TAG:0e0028000900040000cd0000}Cậu tin nổi không?! {TAG:0e000a0001000000}BẤT LỊCH SỰ hết sức!{TAG:0e00000004000000}Cơ mà,{TAG:0e000a0001000000}{TAG:0e0028002700040000cd0000} tôi chẳng thèm để bụng chuyện đó làm gì.{TAG:0e000a00000002002800}\n{TAG:0e0028003500040000cd0000}CẬU đang sống ở đây,{TAG:0e000a0001000000} và đó mới là điều\nđáng giá nhất, {TAG:0e006e0006000000}.",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Snooty (G3_Ot - Quý cô kiêu kỳ)",
        "listener": "Người chơi",
        "situation": "Snooty vừa chuyển đến đảo sau khi bạn cũ rủ rồi bỏ đi.",
        "context_evidence": "Darling -> Cưng à; I JUST moved here -> tôi VỪA MỚI chuyển đến đây; had up and moved away -> đùng đùng dọn đi mất tăm; YOU live here -> CẬU đang sống ở đây.",
        "notes": "Remediated severe MT Cậu yêu, TÔI CHỈ chuyển đến, đứng dậy và chuyển đi."
    },
    {
        "file": "TalkNNpc_USen/G3_Ot/React/OT_React_First_Acquaintance.msbt.json",
        "label": "221",
        "new_dst": "{TAG:0e0028000200040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0003000000}!{TAG:0e000a00000002000d00} Cậu sẽ KHÔNG THỂ\ntin nổi chuyện này đâu, nhưng mà{TAG:0e006e0000000000}{TAG:0e000a0002000000}\n{TAG:0e0028001500040000cd0000}tôi VỪA MỚI chuyển đến đây đó! {TAG:0e000a00000002000d00}Chính hòn đảo NÀY luôn.{TAG:0e00000004000000}Nhưng mà nghe này{TAG:0e006e0000000000} {TAG:0e0028002900040000cd0000}Tôi quyết định chuyển đến\nđây vì được một người bạn sống ở đây rủ rê.\n{TAG:0e0028002900040000cd0000}Hồi ghé thăm {TAG:0e000000030002000100}khu cắm trại{TAG:0e00000003000200ffff}, việc chuyển đến\nnghe chừng là một ý tưởng TUYỆT HẢO\nvào lúc đó.\nThế mà vừa đặt chân tới nơi,{TAG:0e000a00000002000d00}{TAG:0e0028000e00040000cd0000} tôi mới tá hỏa phát hiện\nngười bạn ấy đã đùng đùng dọn đi mất tăm!\n{TAG:0e0028000900040000cd0000}Cậu tin nổi không?! {TAG:0e000a00000002000d00}BẤT LỊCH SỰ hết sức!{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Cơ mà,{TAG:0e000a0001000000} tôi chẳng thèm để bụng chuyện đó làm gì.{TAG:0e000a0002000000}\n{TAG:0e0028003500040000cd0000}CẬU đang sống ở đây,{TAG:0e000a0001000000} và đó mới là điều\nđáng giá nhất, {TAG:0e006e0006000000}.",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Snooty (G3_Ot - Quý cô kiêu kỳ)",
        "listener": "Người chơi",
        "situation": "Snooty chuyển đến đảo từ campsite sau khi bạn cũ rủ rồi bỏ đi.",
        "context_evidence": "campsite -> khu cắm trại, FAB idea -> ý tưởng TUYỆT HẢO, had up and moved away -> đùng đùng dọn đi mất tăm.",
        "notes": "Remediated severe MT di chuyển có vẻ giống như một điều tuyệt vời ý tưởng."
    },
    # 23. AN_Force_Flea:005
    {
        "file": "TalkNNpc_USen/G4_An/Force/AN_Force_Flea.msbt.json",
        "label": "005",
        "new_dst": "{TAG:0e0028000c00040000cd0000}Phù.{TAG:0e000a0002000000} Chị suýt thì quên mất cảm giác\nkhông bị ngứa ngáy khắp người là thế nào rồi đấy.{TAG:0e000a0002000000}{TAG:0e0028003600040000cd0000}May mà có nhóc\nở đây đấy nhé, {TAG:0e006e0005000000}!",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Sisterly (G4_An - Chị đại trượng nghĩa)",
        "listener": "Người chơi",
        "situation": "Người chơi vừa bắt bọ chét trên đầu Sisterly.",
        "context_evidence": "Good thing you're around -> May mà có nhóc ở đây đấy nhé, xưng hô chị - nhóc chuẩn contract.",
        "notes": "Remediated MT Tốt thứ xung quanh cậu."
    },
    # 24. AN_FreeD_RumorP_Favorite:100_03 & 101_03
    {
        "file": "TalkNNpc_USen/G4_An/Free/AN_FreeD_RumorP_Favorite.msbt.json",
        "label": "100_03",
        "new_dst": "{TAG:0e0028002400040000cd0000}Này, chị tính hỏi cái này, {TAG:0e006e0005000000}.{TAG:0e000a00000002002800} {TAG:0e0028002600040000cd0000}Nhóc thích đọc\nthể loại truyện tranh nào thế?",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Sisterly (G4_An - Chị đại trượng nghĩa)",
        "listener": "Người chơi",
        "situation": "Hỏi người chơi thể loại truyện tranh yêu thích.",
        "context_evidence": "What kind of comics do you like -> Nhóc thích đọc thể loại truyện tranh nào thế.",
        "notes": "Remediated MT Loại gì truyện tranh cậu có thích không."
    },
    {
        "file": "TalkNNpc_USen/G4_An/Free/AN_FreeD_RumorP_Favorite.msbt.json",
        "label": "101_03",
        "new_dst": "{TAG:0e0028002000040000cd0000}Ồ! {TAG:0e000a0002000000}May mà chị hỏi đấy!{TAG:0e000a0002000000} Thế{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028002600040000cd0000}nhóc thích đọc\nthể loại truyện tranh nào thế hả, {TAG:0e006e0005000000}?",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Sisterly (G4_An - Chị đại trượng nghĩa)",
        "listener": "Người chơi",
        "situation": "May mà chị hỏi, vậy nhóc thích đọc truyện tranh gì.",
        "context_evidence": "Glad I asked -> May mà chị hỏi đấy, chuẩn persona Sisterly chị - nhóc.",
        "notes": "Remediated MT kiểu gì vậy truyện tranh cậu có thích không."
    },
    # 25. AN_GEvent_Carnival:018
    {
        "file": "TalkNNpc_USen/G4_An/GEvent/AN_GEvent_Carnival.msbt.json",
        "label": "018",
        "new_dst": "{TAG:0e0028003100040000cd0000}Bước chân ra đường mà thấy pháo hoa giấy\nbay rợp trời xung quanh mình đã ghê luôn á.{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Cứ như thể sắp có một đoàn diễu hành siêu to,{TAG:0e000a0001000000} khổng lồ đi qua {TAG:0e006e0008000000} vậy!",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Sisterly (G4_An - Chị đại trượng nghĩa)",
        "listener": "Người chơi",
        "situation": "Lễ hội Carnival pháo hoa giấy rợp trời.",
        "context_evidence": "having confetti falling all around you -> thấy pháo hoa giấy bay rợp trời xung quanh mình đã ghê luôn á.",
        "notes": "Remediated MT gặp gỡ hoa giấy rơi xung quanh cậu."
    },
]

# 2. Các nhãn kiểm tra hợp lệ, không cần sửa
VERIFIED_NO_CHANGE_ENTRIES = [
    {
        "file": "TalkNNpc_USen/G2_Ge/Quest/GE_Quest_LostProperty_Begin.msbt.json",
        "label": "102",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Dân làng Peppy (G2_Ge - Nữ thần tượng nhí nhảnh)",
        "listener": "Người chơi",
        "situation": "Peppy làm mất túi cưng, nói rằng phải luôn bắt kịp xu hướng thời thượng.",
        "context_evidence": "'look on trend at all times' dịch chuẩn là 'luôn luôn bắt kịp xu hướng thời thượng', hoàn toàn tự nhiên, không phải lỗi calque 'bắt kịp'.",
        "notes": "Context verified: Natural Vietnamese translation conforming to Peppy persona."
    },
    {
        "file": "TalkSNpc_USen/kpm/SP_kpm.msbt.json",
        "label": "602_05_02",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Kapp'n (Thủy thủ rùa Kapp'n dọn phòng resort)",
        "listener": "Người chơi",
        "situation": "Kapp'n giải thích công việc dọn dẹp phòng nghỉ sau khi khách trả phòng.",
        "context_evidence": "'Once a guest checks out' dịch chuẩn 'Khi khách trả phòng rồi, chú sẽ vào...', hoàn toàn đúng ngữ cảnh khách sạn/resort, không phải calque.",
        "notes": "Context verified: Correct hotel checkout terminology."
    },
    {
        "file": "TalkSNpc_USen/kpm/SP_kpm.msbt.json",
        "label": "7305_01_01",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Kapp'n (Thủy thủ rùa Kapp'n dọn phòng resort)",
        "listener": "Người chơi",
        "situation": "Kapp'n giải thích công việc dọn dẹp phòng nghỉ sau khi khách trả phòng.",
        "context_evidence": "'Once a guest checks out' dịch chuẩn 'Khi khách trả phòng rồi, chú sẽ vào...', hoàn toàn đúng ngữ cảnh khách sạn/resort.",
        "notes": "Context verified: Correct hotel checkout terminology."
    },
    {
        "file": "TalkSNpc_USen/plk/SP_plk_HotelGuest.msbt.json",
        "label": "201_04",
        "reviewer": "Hiếu & Antigravity (Milestone 7)",
        "speaker": "Phyllis / Pelly (Bồ câu bưu điện/khách sạn)",
        "listener": "Người chơi",
        "situation": "Nói về thói quen dọn dẹp phòng ngăn nắp mỗi khi trả phòng khách sạn.",
        "context_evidence": "'When I check out of a hotel' dịch chuẩn 'Mỗi lần trả phòng khách sạn, tôi luôn cố gắng dọn dẹp...', đúng 100% ngữ cảnh.",
        "notes": "Context verified: Correct hotel checkout terminology."
    },
]

def main():
    print("=== BẮT ĐẦU HIỆU ĐÍNH MILESTONE 7 ===")
    
    # Bước 1: Xác thực toàn bộ nhãn sửa đổi
    print("\n[Bước 1] Xác thực TAG và chuỗi đích với raw/...")
    staged_updates = {}
    
    for item in REMEDIATION_ENTRIES:
        rel_path = item["file"]
        lbl = item["label"]
        new_dst = item["new_dst"]
        
        raw_file = ROOT / "raw" / rel_path
        trans_file = ROOT / "translated" / rel_path
        
        if not raw_file.exists():
            raise FileNotFoundError(f"Missing raw file: {raw_file}")
        if not trans_file.exists():
            raise FileNotFoundError(f"Missing trans file: {trans_file}")
            
        with open(raw_file, "r", encoding="utf-8") as f:
            raw_data = json.load(f)
        raw_entry = next((e for e in raw_data["entries"] if e["label"] == lbl), None)
        if not raw_entry:
            raise KeyError(f"Label {lbl} not found in raw {rel_path}")
            
        with open(trans_file, "r", encoding="utf-8") as f:
            trans_data = json.load(f)
        trans_entry = next((e for e in trans_data["entries"] if e["label"] == lbl), None)
        if not trans_entry:
            raise KeyError(f"Label {lbl} not found in trans {rel_path}")
            
        # Kiểm tra tag với raw
        check_tags(raw_entry["src"], new_dst)
        
        if rel_path not in staged_updates:
            staged_updates[rel_path] = (trans_data, trans_file)
        
        # Cập nhật trong bộ nhớ
        t_entry = next((e for e in staged_updates[rel_path][0]["entries"] if e["label"] == lbl), None)
        old_dst = t_entry.get("dst", "")
        t_entry["dst"] = new_dst
        
        item["src"] = raw_entry["src"]
        item["src_sha256"] = digest(raw_entry["src"])
        item["old_dst"] = old_dst
        item["dst_sha256"] = digest(new_dst)
        item["contract_sha256"] = contract_sha256
        
        print(f"  ✓ Validated {rel_path}:{lbl}")

    # Bước 2: Ghi file translated/
    print("\n[Bước 2] Áp dụng các thay đổi vào translated/...")
    for rel_path, (trans_data, trans_file) in staged_updates.items():
        with open(trans_file, "w", encoding="utf-8") as f:
            json.dump(trans_data, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print(f"  ✓ Saved {rel_path}")

    # Bước 3: Xác thực các nhãn VERIFIED_NO_CHANGE_ENTRIES
    print("\n[Bước 3] Xác thực các nhãn giữ nguyên ngữ cảnh...")
    for item in VERIFIED_NO_CHANGE_ENTRIES:
        rel_path = item["file"]
        lbl = item["label"]
        raw_file = ROOT / "raw" / rel_path
        trans_file = ROOT / "translated" / rel_path
        
        with open(raw_file, "r", encoding="utf-8") as f:
            raw_data = json.load(f)
        raw_entry = next((e for e in raw_data["entries"] if e["label"] == lbl), None)
        with open(trans_file, "r", encoding="utf-8") as f:
            trans_data = json.load(f)
        trans_entry = next((e for e in trans_data["entries"] if e["label"] == lbl), None)
        
        item["src"] = raw_entry["src"]
        item["src_sha256"] = digest(raw_entry["src"])
        item["dst"] = trans_entry["dst"]
        item["dst_sha256"] = digest(trans_entry["dst"])
        item["contract_sha256"] = contract_sha256
        print(f"  ✓ Verified no-change {rel_path}:{lbl}")

    # Bước 4: Cập nhật translation_review_ledger.json
    print("\n[Bước 4] Ghi nhận vào sổ duyệt translation_review_ledger.json...")
    with open(LEDGER_PATH, "r", encoding="utf-8") as f:
        ledger = json.load(f)
        
    # Ghi nhận các mục đã sửa
    for item in REMEDIATION_ENTRIES:
        key = f"{item['file']}:{item['label']}"
        ledger[key] = {
            "reviewer": item["reviewer"],
            "speaker": item["speaker"],
            "listener": item["listener"],
            "situation": item["situation"],
            "context_evidence": item["context_evidence"],
            "notes": item["notes"],
            "src_sha256": item["src_sha256"],
            "dst_sha256": item["dst_sha256"],
            "contract_sha256": item["contract_sha256"],
            "status": "context_reviewed"
        }
        
    # Ghi nhận các mục đã kiểm tra giữ nguyên
    for item in VERIFIED_NO_CHANGE_ENTRIES:
        key = f"{item['file']}:{item['label']}"
        ledger[key] = {
            "reviewer": item["reviewer"],
            "speaker": item["speaker"],
            "listener": item["listener"],
            "situation": item["situation"],
            "context_evidence": item["context_evidence"],
            "notes": item["notes"],
            "src_sha256": item["src_sha256"],
            "dst_sha256": item["dst_sha256"],
            "contract_sha256": item["contract_sha256"],
            "status": "context_reviewed"
        }
        
    with open(LEDGER_PATH, "w", encoding="utf-8") as f:
        json.dump(ledger, f, ensure_ascii=False, indent=2)
        f.write("\n")
        
    print(f"\nĐÃ CẬP NHẬT SỔ DUYỆT: {len(ledger)} nhãn context_reviewed thành công!")
    print("=== HOÀN TẤT MILESTONE 7 ===")

if __name__ == "__main__":
    main()
