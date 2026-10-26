#!/usr/bin/env python3
"""
tools/record_audit_remediation_ledger.py
Ghi nhận 16 nhãn đã hiệu đính từ đợt audit 2026-10-26 vào sổ duyệt translation_review_ledger.json.
Khớp chính xác contract SHA-256, src SHA-256, dst SHA-256, và thông tin ngữ cảnh người nói/nghe/tình huống.
"""

import json
import hashlib
from pathlib import Path

ROOT = Path("/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa")
CONTRACT_PATH = ROOT / "docs/design/TRANSLATION_STYLE_CONTRACT.md"
LEDGER_PATH = ROOT / "docs/quality/translation_review_ledger.json"

def digest(val: str) -> str:
    return hashlib.sha256(val.encode("utf-8")).hexdigest()

contract_sha256 = digest(CONTRACT_PATH.read_text(encoding="utf-8"))

ENTRIES_TO_RECORD = [
    # 1. Label
    {
        "file": "TalkSNpc_USen/hgc/SP_hgc.msbt.json",
        "label": "010",
        "reviewer": "Hiếu & Antigravity (Audited)",
        "speaker": "Label (Labelle - Nhà thiết kế thời trang Able Sisters)",
        "listener": "Người chơi",
        "situation": "Label giao thử thách thời trang theo chủ đề và đưa món đồ gợi ý.",
        "context_evidence": "Nhãn 009 xác nhận tag là chủ đề thời trang. Thay ton-sur-ton bằng phối hợp hài hòa để không hiểu nhầm là đơn sắc.",
        "notes": "P1 Defect remediated. Tag 14/14 khớp tuyệt đối.",
    },
    # 2. Snooty
    {
        "file": "TalkNNpc_USen/G3_Ot/Free/OT_FreeB_Furniture_Genre.msbt.json",
        "label": "033",
        "reviewer": "Hiếu & Antigravity (Audited)",
        "speaker": "Dân làng Snooty (G3_Ot - Quý cô kiêu kỳ)",
        "listener": "Người chơi",
        "situation": "Đứng gần lò sưởi/đồ tỏa nhiệt ngoài trời, sợ nóng trôi phấn nhưng sau đó cảm nhận hơi ấm dễ chịu.",
        "context_evidence": "actually, that is rather nice thể hiện cảm nhận xúc giác nhiệt độ, đổi ngắm kỹ thành cảm nhận dễ chịu.",
        "notes": "P2 Defect remediated. Tag 18/18 khớp tuyệt đối.",
    },
    # 3. Blathers
    {
        "file": "TalkSNpc_USen/owl/SP_owl_Comment_DiveFish.msbt.json",
        "label": "DiveFish_07303",
        "reviewer": "Hiếu & Antigravity (Audited)",
        "speaker": "Blathers (Viện trưởng bảo tàng Cú)",
        "listener": "Người chơi",
        "situation": "Giải thích sinh học về loài lợn biển sâu (sea pig).",
        "context_evidence": "This little piggy tastes like poison nói về vị đắng/độc xua đuổi kẻ săn mồi. Khớp tên lợn biển sâu với String_USen.",
        "notes": "P2 Defect remediated. Tag 12/12 khớp tuyệt đối.",
    },
    # 4. Kapp'n
    {
        "file": "TalkSNpc_USen/kpp/SP_kpp_Amiibo.msbt.json",
        "label": "101",
        "reviewer": "Hiếu & Antigravity (Audited)",
        "speaker": "Kapp'n (Lái thuyền rùa hát rong)",
        "listener": "Người chơi",
        "situation": "Mời Kapp'n xây nhà nghỉ dưỡng qua Amiibo.",
        "context_evidence": "Kapp'n xưng chú - nhóc/cháu. Bỏ hình ảnh sai phi thuyền và lão già.",
        "notes": "P2 Defect remediated. Tag 14/14 khớp tuyệt đối.",
    },
    # 5. Isabelle
    {
        "file": "TalkSNpc_USen/sza/SP_sza_50_IslandEvaluation.msbt.json",
        "label": "021",
        "reviewer": "Hiếu & Antigravity (Audited)",
        "speaker": "Isabelle (Thư ký Dịch vụ Dân cư)",
        "listener": "Người chơi",
        "situation": "Đánh giá cảnh quan đảo và góp ý trang hoàng.",
        "context_evidence": "Isabelle xưng mình - bạn, không xưng tôi. head to toe... or stream to sea chuyển thành khắp hòn đảo... từ suối ra tới biển.",
        "notes": "P2 Defect remediated. Tag 11/11 khớp tuyệt đối.",
    },
    # 6. Lazy
    {
        "file": "TalkNNpc_USen/B1_Bo/Select/BO_Select_General.msbt.json",
        "label": "010",
        "reviewer": "Hiếu & Antigravity (Audited)",
        "speaker": "Dân làng Lazy (B1_Bo - Háu ăn/ngây thơ)",
        "listener": "Người chơi",
        "situation": "Cảm ơn người chơi và hẹn gửi quà về nhà vì túi đồ người chơi đầy.",
        "context_evidence": "Lazy xưng tớ - cậu khi nói với người chơi, câu lân cận 100 dùng tớ. Sửa 2 lần tự xưng mình thành tớ.",
        "notes": "P2 Defect remediated. Tag 7/7 khớp tuyệt đối.",
    },
    # 7. Leap Year Birthday
    {
        "file": "TalkNNpc_USen/G3_Ot/GEvent/OT_GEvent_BirthdayP_G.msbt.json",
        "label": "016",
        "reviewer": "Hiếu & Antigravity (Audited)",
        "speaker": "Dân làng Snooty (G3_Ot - Quý cô kiêu kỳ)",
        "listener": "Người chơi sinh ngày 29/2",
        "situation": "Chúc mừng sinh nhật năm nhuận của người chơi.",
        "context_evidence": "Nhãn 015 xác nhận sinh nhật 29/2. catching up to do là ăn mừng bù cho những lần trước, không phải bù đắp tình cảm.",
        "notes": "P2 Defect remediated. Tag 8/8 khớp tuyệt đối.",
    },
    # 8. K.K. Slider
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk.msbt.json",
        "label": "001",
        "reviewer": "Hiếu & Antigravity (Audited)",
        "speaker": "K.K. Slider (Nhạc sĩ lang thang)",
        "listener": "Người chơi",
        "situation": "K.K. kết thúc buổi diễn âm nhạc cuối tuần.",
        "context_evidence": "all jammed out là diễn hết mình / diễn xong rồi, không phải chơi hết danh mục mọi bài nhạc.",
        "notes": "P2 Defect remediated. Tag 2/2 khớp tuyệt đối.",
    },
    # 9. Smug
    {
        "file": "TalkNNpc_USen/B4_Zk/Free/ZK_FreeA_ClothesP.msbt.json",
        "label": "309",
        "reviewer": "Hiếu & Antigravity (Audited)",
        "speaker": "Dân làng Smug (B4_Zk - Quý tộc sành điệu)",
        "listener": "Người chơi",
        "situation": "Khen trang phục người chơi và khoe từ lóng mới tự phát minh.",
        "context_evidence": "Nhân vật tự tạo từ NOODLING và hỏi có thích từ lóng mới đó không. Giữ từ NOODLING để tạo nét hài hước tự luyến.",
        "notes": "P2 Defect remediated. Tag 9/9 khớp tuyệt đối.",
    },
    # 10. Sisterly (7 nhãn)
    {
        "file": "TalkNNpc_USen/G4_An/Free/AN_FreeA_ClothesP.msbt.json",
        "label": "308",
        "reviewer": "Hiếu & Antigravity (Audited)",
        "speaker": "Dân làng Sisterly (G4_An - Chị đại nghĩa hiệp)",
        "listener": "Người chơi",
        "situation": "Trêu người chơi mặc đồ đấu vật và khuyên né đòn.",
        "context_evidence": "Sisterly xưng chị - em/nhóc, bỏ đại từ cưng ngoài hợp đồng.",
        "notes": "P2 Defect remediated. Tag 8/8 khớp tuyệt đối.",
    },
    {
        "file": "TalkNNpc_USen/G4_An/Free/AN_FreeA_First01.msbt.json",
        "label": "017",
        "reviewer": "Hiếu & Antigravity (Audited)",
        "speaker": "Dân làng Sisterly (G4_An - Chị đại nghĩa hiệp)",
        "listener": "Người chơi",
        "situation": "Trời mưa to, nhắc người chơi phải nói to mới nghe được.",
        "context_evidence": "Sisterly xưng chị - nhóc, bỏ cưng.",
        "notes": "P2 Defect remediated. Tag 5/5 khớp tuyệt đối.",
    },
    {
        "file": "TalkNNpc_USen/G4_An/Free/AN_FreeA_First02.msbt.json",
        "label": "017",
        "reviewer": "Hiếu & Antigravity (Audited)",
        "speaker": "Dân làng Sisterly (G4_An - Chị đại nghĩa hiệp)",
        "listener": "Người chơi",
        "situation": "Trời mưa to biến thể 2.",
        "context_evidence": "Sisterly xưng chị - nhóc, bỏ cưng.",
        "notes": "P2 Defect remediated. Tag 5/5 khớp tuyệt đối.",
    },
    {
        "file": "TalkNNpc_USen/G4_An/Game/AN_Game_HighLow.msbt.json",
        "label": "115",
        "reviewer": "Hiếu & Antigravity (Audited)",
        "speaker": "Dân làng Sisterly (G4_An - Chị đại nghĩa hiệp)",
        "listener": "Người chơi",
        "situation": "An ủi khi người chơi thua trò chơi High-Low.",
        "context_evidence": "Sisterly xưng chị - nhóc, bỏ cưng.",
        "notes": "P2 Defect remediated. Tag 5/5 khớp tuyệt đối.",
    },
    {
        "file": "TalkNNpc_USen/G4_An/OneRoom/AN_Facility_Cafe.msbt.json",
        "label": "024_01",
        "reviewer": "Hiếu & Antigravity (Audited)",
        "speaker": "Dân làng Sisterly (G4_An - Chị đại nghĩa hiệp)",
        "listener": "Người chơi",
        "situation": "Nói chuyện tại quán cà phê The Roost.",
        "context_evidence": "Sisterly xưng chị - em, bỏ cưng.",
        "notes": "P2 Defect remediated. Tag 3/3 khớp tuyệt đối.",
    },
    {
        "file": "TalkNNpc_USen/G4_An/OneRoom/AN_Spot_WherearenMainField.msbt.json",
        "label": "117_02",
        "reviewer": "Hiếu & Antigravity (Audited)",
        "speaker": "Dân làng Sisterly (G4_An - Chị đại nghĩa hiệp)",
        "listener": "Người chơi",
        "situation": "Gặp người chơi đang trong ca làm việc thiết kế đảo.",
        "context_evidence": "Sisterly xưng chị - em, bỏ cưng.",
        "notes": "P2 Defect remediated. Tag 5/5 khớp tuyệt đối.",
    },
    {
        "file": "TalkNNpc_USen/G4_An/Quest/AN_Quest_CatchFishInsect_Begin.msbt.json",
        "label": "016",
        "reviewer": "Hiếu & Antigravity (Audited)",
        "speaker": "Dân làng Sisterly (G4_An - Chị đại nghĩa hiệp)",
        "listener": "Người chơi",
        "situation": "Thông cảm khi người chơi bận bịu không nhận nhiệm vụ bắt sâu bọ.",
        "context_evidence": "Sisterly xưng chị - nhóc, bỏ cưng.",
        "notes": "P2 Defect remediated. Tag 6/6 khớp tuyệt đối.",
    },
]

def main():
    ledger = json.loads(LEDGER_PATH.read_text(encoding="utf-8")) if LEDGER_PATH.exists() else {}
    
    for item in ENTRIES_TO_RECORD:
        rel = item["file"]
        lbl = item["label"]
        key = f"{rel}:{lbl}"
        
        raw_path = ROOT / "raw" / rel
        trans_path = ROOT / "translated" / rel
        
        raw_data = json.loads(raw_path.read_text(encoding="utf-8"))
        trans_data = json.loads(trans_path.read_text(encoding="utf-8"))
        
        raw_entry = next(e for e in raw_data["entries"] if e["label"] == lbl)
        trans_entry = next(e for e in trans_data["entries"] if e["label"] == lbl)
        
        src_hash = digest(raw_entry["src"])
        dst_hash = digest(trans_entry["dst"])
        
        ledger[key] = {
            "reviewer": item["reviewer"],
            "speaker": item["speaker"],
            "listener": item["listener"],
            "situation": item["situation"],
            "context_evidence": item["context_evidence"],
            "notes": item["notes"],
            "src_sha256": src_hash,
            "dst_sha256": dst_hash,
            "contract_sha256": contract_sha256,
            "status": "context_reviewed"
        }
        print(f"Recorded in ledger: {key}")
        
    LEDGER_PATH.parent.mkdir(parents=True, exist_ok=True)
    LEDGER_PATH.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"\n🎉 Saved {len(ledger)} reviewed items to {LEDGER_PATH}")

if __name__ == "__main__":
    main()
