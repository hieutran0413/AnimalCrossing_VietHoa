import json
import hashlib
import os

CONTRACT_SHA256 = "3846cc6c7b558e69bba55b45dd3ab06a56baf1777f1f19901fa328294b613819"

FIXES_INFO = [
    {
        "file": "TalkSNpc_USen/kpp/SP_kpp.msbt.json",
        "label": "005",
        "speaker": "Kapp'n (Lái thuyền hát rong)",
        "listener": "Người chơi",
        "situation": "Người chơi đổi ý không đi tour thuyền.",
        "context_evidence": "Shiver me timbers là câu cảm thán thủy thủ, sửa thành 'Chà chà, trời đất ơi' hợp giọng chú, tránh dịch sát chữ thành sự kiện vật lý mạn thuyền.",
        "notes": "Remediated Round 2 audit finding. Persona chú - nhóc chuẩn contract."
    },
    {
        "file": "TalkSNpc_USen/kpp/SP_kpp.msbt.json",
        "label": "013",
        "speaker": "Kapp'n (Lái thuyền hát rong)",
        "listener": "Người chơi",
        "situation": "Kapp'n giải thích lý do từ chối chở người chơi vì chưa có kinh nghiệm đi tour sân bay.",
        "context_evidence": "get your feet wet là thành ngữ lấy kinh nghiệm trải nghiệm thực tế, sửa thành 'thử một chuyến tour ở sân bay để lấy kinh nghiệm' và giữ hình ảnh phong trần cát biển mộc mạc.",
        "notes": "Remediated Round 2 audit finding. 10/10 tags khớp tuyệt đối."
    },
    {
        "file": "TalkSNpc_USen/kpp/SP_kpp.msbt.json",
        "label": "111",
        "speaker": "Kapp'n (Lái thuyền hát rong)",
        "listener": "Người chơi",
        "situation": "Kapp'n tặng quà vé khách sạn cho người chơi.",
        "context_evidence": "Loại bỏ triệt để 'lão già này', thống nhất xưng 'chú' với người chơi ('món quà nhỏ từ tấm lòng của chú').",
        "notes": "Remediated Round 2 audit finding. Persona chú - nhóc 100% nhất quán."
    },
    {
        "file": "TalkSNpc_USen/kpp/SP_kpp_02_TourIsland.msbt.json",
        "label": "013",
        "speaker": "Kapp'n (Lái thuyền hát rong)",
        "listener": "Người chơi",
        "situation": "Kapp'n trên đảo hoang sẵn sàng hỗ trợ người chơi.",
        "context_evidence": "Sửa 'lão già Kapp'n này' thành 'chú Kapp'n này', khép kín toàn bộ vi phạm persona ngoài ma trận.",
        "notes": "Remediated Round 2 audit finding. 5/5 tags khớp."
    },
    {
        "file": "TalkSNpc_USen/kpp/SP_kpp_Amiibo.msbt.json",
        "label": "101",
        "speaker": "Kapp'n (Lái thuyền hát rong)",
        "listener": "Người chơi",
        "situation": "Mời Kapp'n thiết kế nhà nghỉ dưỡng qua Amiibo.",
        "context_evidence": "Sửa 'lão già Kapp'n' thành 'chú Kapp'n', giữ trọn chi tiết 3 thế hệ gia đình và dưa chuột.",
        "notes": "Remediated Round 2 audit finding. 17/17 tags khớp."
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Spot_WherearenMainField.msbt.json",
        "label": "002_003",
        "speaker": "K.K. Slider (Nhạc sĩ lãng tử)",
        "listener": "Người chơi",
        "situation": "Sau khi người chơi dọn túi đồ, K.K. tiếp tục trao quà đĩa nhạc.",
        "context_evidence": "take it from the top trong ngữ cảnh âm nhạc/thoại là 'bắt đầu lại nhé', không phải hướng dẫn người chơi quay lại từ đầu.",
        "notes": "Remediated Round 2 audit finding. Xưng tôi - bạn tôi lãng tử chuẩn mực."
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_HotelGuest.msbt.json",
        "label": "201_04",
        "speaker": "K.K. Slider (Nhạc sĩ lãng tử)",
        "listener": "Người chơi",
        "situation": "K.K. Slider nghỉ ngơi tại khách sạn nghỉ dưỡng.",
        "context_evidence": "noodle out the next gig là thuật ngữ nghệ sĩ ngẫu hứng thử nhạc chuẩn bị diễn, sửa thành 'so dây ngẫu hứng' chuẩn phong thái guitar acoustic.",
        "notes": "Remediated Round 2 audit finding. 6/6 tags khớp."
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_HotelGuest.msbt.json",
        "label": "201_05",
        "speaker": "K.K. Slider (Nhạc sĩ lãng tử)",
        "listener": "Người chơi",
        "situation": "K.K. tâm sự về niềm hạnh phúc khi làm nhạc sĩ.",
        "context_evidence": "swaying to my strings là đung đưa theo tiếng đàn guitar, sửa 'phím đàn' thành 'tiếng đàn' chính xác nhạc cụ K.K. chơi.",
        "notes": "Remediated Round 2 audit finding. 4/4 tags khớp."
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk.msbt.json",
        "label": "021",
        "speaker": "K.K. Slider (Nhạc sĩ lãng tử)",
        "listener": "Người chơi",
        "situation": "K.K. chào người chơi vào tối thứ 7 trước khi biểu diễn.",
        "context_evidence": "you ready for me to wail: sửa 'phiêu hết mình trên phím đàn' thành 'phiêu hết mình cùng cây đàn'.",
        "notes": "Remediated Round 2 audit finding. 4/4 tags khớp."
    },
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk.msbt.json",
        "label": "027",
        "speaker": "K.K. Slider (Nhạc sĩ lãng tử)",
        "listener": "Người chơi",
        "situation": "Người chơi chọn yêu cầu một bài hát cụ thể theo tên.",
        "context_evidence": "hit me with that deep cut là thuật ngữ âm nhạc chỉ một bản nhạc hiếm ít người biết, sửa 'bản nhạc ruột' thành 'bản nhạc hiếm ít người biết'. Loại bỏ tag thừa ở đầu chuỗi.",
        "notes": "Remediated Round 2 audit finding. 2/2 tags khớp tuyệt đối với raw."
    },
    {
        "file": "TalkSNpc_USen/mnc/SP_mnc_03_WherearenOrder.msbt.json",
        "label": "601",
        "speaker": "Niko (Thợ mộc lemur Paradise Planning)",
        "listener": "Khách hàng villager",
        "situation": "Niko bảo khách chờ trong giây lát.",
        "context_evidence": "Sửa lỗi dịch máy 'đồ ngốc' thành câu chào lịch sự 'xin vui lòng đợi một chút nhé'.",
        "notes": "Hiệu đính ngữ cảnh toàn chuỗi mnc_03."
    },
    {
        "file": "TalkSNpc_USen/mnc/SP_mnc_03_WherearenOrder.msbt.json",
        "label": "602",
        "speaker": "Niko (Thợ mộc lemur Paradise Planning)",
        "listener": "Người chơi (đồng nghiệp)",
        "situation": "Niko giao nhiệm vụ tìm bạn cùng phòng cho khách.",
        "context_evidence": "Sửa lỗi dịch máy câu cú lủng củng, chuyển thành lời dặn dò thân mật giữa đồng nghiệp.",
        "notes": "Hiệu đính ngữ cảnh toàn chuỗi mnc_03."
    },
    {
        "file": "TalkSNpc_USen/mnc/SP_mnc_03_WherearenOrder.msbt.json",
        "label": "603",
        "speaker": "Niko (Thợ mộc lemur Paradise Planning)",
        "listener": "Người chơi (đồng nghiệp)",
        "situation": "Niko hướng dẫn cách gọi điện cho khách đã có nhà nghỉ dưỡng.",
        "context_evidence": "Loại bỏ tôi/tụi tôi, dùng 'tớ/tụi tớ' - 'cậu' đúng hợp đồng mnc với đồng nghiệp.",
        "notes": "Remediated Round 2 audit finding. 6/6 tags khớp."
    },
    {
        "file": "Mail_USen/MAIL_Tkk_BirthdayDemo.msbt.json",
        "label": "Msg_AN_03",
        "speaker": "Sisterly (Dân làng cá tính mạnh mẽ)",
        "listener": "Người chơi",
        "situation": "Thư chúc mừng sinh nhật gửi người chơi.",
        "context_evidence": "Loại bỏ 'uốn éo văn hoa sến súa', dùng chị - em/nhóc, giữ nét ngượng ngùng mộc mạc của tính cách Sisterly.",
        "notes": "Remediated Round 3 audit finding."
    },
    {
        "file": "Mail_USen/NNpc/G4_An/MAIL_AN_BirthDayN.msbt.json",
        "label": "102",
        "speaker": "Sisterly (Dân làng cá tính mạnh mẽ)",
        "listener": "Người chơi",
        "situation": "Thư cảm ơn quà sinh nhật.",
        "context_evidence": "Đổi tôi - bạn thành chị - nhóc/em, giữ trọn cảm xúc xúc động cay sống mũi của người chị chí cốt.",
        "notes": "Remediated Round 3 audit finding."
    },
    {
        "file": "Mail_USen/Rnd/MsgC/MAIL_RND_MsgC_AN.msbt.json",
        "label": "201",
        "speaker": "Sisterly (Dân làng cá tính mạnh mẽ)",
        "listener": "Người chơi",
        "situation": "Thư hồi đáp nhanh.",
        "context_evidence": "Đổi tôi - bạn thành chị - nhóc, thể hiện sự sốt sắng hồi âm ngay lập tức.",
        "notes": "Remediated Round 3 audit finding."
    },
    {
        "file": "TalkSNpc_USen/PublicAnnouncement/SP_PublicAnnouncement_01_Sza.msbt.json",
        "label": "007_01",
        "speaker": "Isabelle (Thư ký đảo)",
        "listener": "Cư dân toàn đảo",
        "situation": "Phát thanh buổi sáng ngày 31 tháng 12 thông báo sự kiện Countdown Giao Thừa.",
        "context_evidence": "Bỏ tôi/chúng tôi, dùng 'mình - mọi người' đúng hợp đồng sza khi nói trước toàn thể cư dân đảo.",
        "notes": "Remediated Round 3 audit finding. 19/19 tags khớp."
    },
    {
        "file": "TalkSNpc_USen/PublicAnnouncement/SP_PublicAnnouncement_01_Sza.msbt.json",
        "label": "007_02",
        "speaker": "Isabelle (Thư ký đảo)",
        "listener": "Cư dân toàn đảo",
        "situation": "Phát thanh tối nhắc nhở sắp tới giờ đếm ngược.",
        "context_evidence": "Viết lại câu thoại tiếng Việt lưu loát tự nhiên, gửi tới mọi người trên đảo.",
        "notes": "Remediated Round 3 audit finding. 9/9 tags khớp."
    },
    {
        "file": "TalkSNpc_USen/fox/SP_fox.msbt.json",
        "label": "003",
        "speaker": "Redd (Cáo thương buôn Jolly Redd)",
        "listener": "Người chơi",
        "situation": "Người chơi tìm thấy Redd lang thang trên đảo hoặc trên thuyền.",
        "context_evidence": "Sửa 'người anh em' lặp 3 lần thành 'chú em' và tên ưu đãi 'Mức Giá Ưu Đãi Chỗ Người Nhà' đúng bản chất giả lả thân tộc chào hàng.",
        "notes": "Remediated Round 3 audit finding. 9/9 tags khớp."
    },
    {
        "file": "TalkSNpc_USen/gul/SP_gul.msbt.json",
        "label": "023",
        "speaker": "Gulliver (Hải âu dạt bờ)",
        "listener": "Người chơi",
        "situation": "Gulliver nhờ người chơi đào linh kiện máy liên lạc.",
        "context_evidence": "Should be able to fix sửa thành 'tớ nghĩ là có thể sửa', bỏ khẳng định chắc chắn sai nghĩa nguồn, dùng tớ - cậu hợp đồng gul.",
        "notes": "Remediated Round 3 audit finding. 7/7 tags khớp."
    },
    {
        "file": "Mail_USen/NNpc/B3_Ko/MAIL_KO_ReSpecial.msbt.json",
        "label": "120",
        "speaker": "Cranky (Dân làng khó tính già dặn)",
        "listener": "Người chơi",
        "situation": "Thư đáp lễ món quà treo tường.",
        "context_evidence": "Nguồn nhấn mạnh YOUR wall đối lập với nhà người gửi. Sửa 'nhà BẠN' thành 'nhà CHÁU', giữ xưng hô bác - cháu ổn định.",
        "notes": "Remediated Round 3 audit finding."
    },
    {
        "file": "Mail_USen/NNpc/B3_Ko/MAIL_KO_SendPresent.msbt.json",
        "label": "006",
        "speaker": "Cranky (Dân làng khó tính già dặn)",
        "listener": "Người chơi",
        "situation": "Lời đề tặng đầu thư.",
        "context_evidence": "To my bud sửa thành 'Gửi nhóc {TAG}', bỏ cấu trúc dịch thô 'nhóc bạn'.",
        "notes": "Remediated Round 3 audit finding. 1/1 tag khớp."
    },
    {
        "file": "TalkSNpc_USen/hgs/SP_hgs.msbt.json",
        "label": "046",
        "speaker": "Sable (Chị cả Able Sisters trầm lắng)",
        "listener": "Người chơi",
        "situation": "Sable cảm kích khi khách quen ghé thăm tiệm may.",
        "context_evidence": "Nguồn nhắc Mabel ở ngôi thứ ba, xác minh người nói là Sable (chị cả), sửa 'Em và Mabel' thành 'Tôi và Mabel' chuẩn hợp đồng sza/hgs tôi - bạn.",
        "notes": "Remediated Round 3 audit finding. 5/5 tags khớp."
    }
]

base_raw = "raw/"
base_tr = "translated/"
ledger_p = "docs/quality/translation_review_ledger.json"

with open(ledger_p) as f:
    ledger = json.load(f)

for item in FIXES_INFO:
    rel_p = item["file"]
    lbl = item["label"]
    key = f"{rel_p}:{lbl}"
    
    with open(os.path.join(base_raw, rel_p)) as f:
        raw_e = next(e for e in json.load(f)["entries"] if e["label"] == lbl)
    with open(os.path.join(base_tr, rel_p)) as f:
        tr_e = next(e for e in json.load(f)["entries"] if e["label"] == lbl)
        
    src_text = raw_e.get("src", "")
    dst_text = tr_e.get("dst", "")
    
    src_h = hashlib.sha256(src_text.encode("utf-8")).hexdigest()
    dst_h = hashlib.sha256(dst_text.encode("utf-8")).hexdigest()
    
    ledger[key] = {
        "reviewer": "Hiếu & Antigravity (Audited R2+R3)",
        "speaker": item["speaker"],
        "listener": item["listener"],
        "situation": item["situation"],
        "context_evidence": item["context_evidence"],
        "notes": item["notes"],
        "src_sha256": src_h,
        "dst_sha256": dst_h,
        "contract_sha256": CONTRACT_SHA256,
        "status": "context_reviewed"
    }

with open(ledger_p, "w", encoding="utf-8") as f:
    json.dump(ledger, f, ensure_ascii=False, indent=2)
    f.write("\n")

print(f"Đã cập nhật thành công {len(FIXES_INFO)} nhãn vào ledger! Tổng số nhãn trong ledger hiện tại: {len(ledger)}")
