import json
import re
import os

FIXES = [
    # --- ROUND 2 FINDINGS ---
    # 1. Kapp'n SP_kpp:005 (Shiver me timbers -> Cảm thán hợp giọng chú)
    {
        "file": "TalkSNpc_USen/kpp/SP_kpp.msbt.json",
        "label": "005",
        "dst": "{TAG:0e0028002000040000cd0000}Chà chà, trời đất ơi.{TAG:0e0028000000040000cd0000} Khi nào nhóc đổi ý\nthì cứ quay lại bảo chú một tiếng nhé."
    },
    # 2. Kapp'n SP_kpp:013 (get your feet wet -> thử một chuyến tour ở sân bay để lấy kinh nghiệm)
    {
        "file": "TalkSNpc_USen/kpp/SP_kpp.msbt.json",
        "label": "013",
        "dst": "{TAG:0e0028000800040000cd0000}Các chuyến tour của chú chỉ dành cho dân dạn dày kinh nghiệm\nvì ta sẽ phải cưỡi trên những con sóng dữ dội.{TAG:0e000a00000002002800}{TAG:0e0028002700040000cd0000} Không thể để một\ntay mơ chưa qua thử thách lên thuyền được!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Ít nhất thì,{TAG:0e000a0001000000}{TAG:0e0028002500040000cd0000} nhóc cũng cần\nthử một chuyến tour ở {TAG:0e000000030002000100}sân bay{TAG:0e00000003000200ffff} để lấy kinh nghiệm trước đã nhé.\n{TAG:0e0028003600040000cd0000}Hãy quay lại gặp chú một khi đôi chân nhóc\nđã dạn dày thêm chút phong trần cát biển nhé!"
    },
    # 3. Kapp'n SP_kpp:111 (lão già này -> chú)
    {
        "file": "TalkSNpc_USen/kpp/SP_kpp.msbt.json",
        "label": "111",
        "dst": "{TAG:0e0028003600040000cd0000}Đây là một món quà nhỏ từ tấm lòng của chú\ngửi tặng nhóc, {TAG:0e006e0001000000}.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Chú tặng nhóc {TAG:0e000000030002000100}{TAG:0e005a002e00020000cd} {TAG:0e00000003000200ffff}để\nnhóc có thể dùng tại {TAG:0e000000030002000100}khách sạn nghỉ dưỡng{TAG:0e00000003000200ffff} nhé!"
    },
    # 4. Kapp'n SP_kpp_02_TourIsland:013 (lão già Kapp'n -> chú Kapp'n)
    {
        "file": "TalkSNpc_USen/kpp/SP_kpp_02_TourIsland.msbt.json",
        "label": "013",
        "dst": "{TAG:0e0028002000040000cd0000}Ồ.{TAG:0e000a00000002002800}{TAG:0e0028000000040000cd0000} Cứ báo cho chú nếu nhóc cần bất cứ thứ gì,\nvà chú {TAG:0e000000030002000300}Kapp'n{TAG:0e00000003000200ffff} này sẽ lo liệu được hết nhé."
    },
    # 5. Kapp'n SP_kpp_Amiibo:101 (lão già Kapp'n -> chú Kapp'n)
    {
        "file": "TalkSNpc_USen/kpp/SP_kpp_Amiibo.msbt.json",
        "label": "101",
        "dst": "{TAG:0e0028000200040000cd0000}Hè hè,{TAG:0e000a0002000000}{TAG:0e0028002400040000cd0000} nhóc có việc gì cần tới chú\n{TAG:0e000000030002000300}Kapp'n{TAG:0e00000003000200ffff} này thế?{TAG:0e000a00000002002800}{TAG:0e000a0002000000}{TAG:0e0028001d00040000cd0000} Hả? Nhà nghỉ dưỡng á?{TAG:0e000a0002000000} Nghe còn bùi tai\nhơn cả kho báu chôn giấu ấy chứ{TAG:0e006e0000000000}\n{TAG:0e0028002500040000cd0000}Chú tham gia một tay luôn.{TAG:0e000a00000002002800}{TAG:0e0028002900040000cd0000} Nhưng nhóc phải\nthiết kế nó thành một chốn nghỉ ngơi bề thế đủ chỗ\ncho cả ba thế hệ nhà chú cùng hưởng đấy nhé!{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Chú sẽ giương buồm sang đó ngay để\nnghe chuyện của nhóc đây.{TAG:0e000a00000002002800}{TAG:0e0028000200040000cd0000} Căn nhà này chắc chắn phải trữ sẵn thật nhiều dưa leo đấy, đúng không nào?"
    },
    # 6. K.K. SP_tkk_Spot_WherearenMainField:002_003 (take it from the top -> bắt đầu lại nhé)
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_Spot_WherearenMainField.msbt.json",
        "label": "002_003",
        "dst": "{TAG:0e0028002400040000cd0000}Cậu đã dọn bớt đồ trong túi rồi sao?{TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000} Được rồi,\nta bắt đầu lại nhé. {TAG:0e000a0002000000}Cảm ơn cậu\nmột lần nữa vì căn nhà tuyệt đẹp nhé, bạn tôi."
    },
    # 7. K.K. SP_tkk_HotelGuest:201_04 (dạo phím -> so dây ngẫu hứng)
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_HotelGuest.msbt.json",
        "label": "201_04",
        "dst": "{TAG:0e0028002500040000cd0000}Cuộc sống là một khúc nhịp điệu, và tôi thích cách căn phòng\nnày làm nó lắng dịu lại.{TAG:0e000a0002000000} Đã qua vài khuông nhạc\nrồi tôi mới lại cảm thấy thư thái đến thế.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Không gì sánh bằng chút thời gian so dây ngẫu hứng\ncho buổi diễn kế tiếp.{TAG:0e000a00000002002800} {TAG:0e0028002400040000cd0000}Người hâm mộ của tôi cứ chuẩn bị\nđón chờ điều đặc biệt nhé."
    },
    # 8. K.K. SP_tkk_HotelGuest:201_05 (phím đàn -> tiếng đàn)
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk_HotelGuest.msbt.json",
        "label": "201_05",
        "dst": "{TAG:0e0028002500040000cd0000}Làm một người nghệ sĩ giúp tôi gặp gỡ biết bao chàng trai,\ncô gái sành điệu và đủ mọi nét cá tính trên đời.{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Không gì tuyệt vời bằng việc ngắm nhìn biển nụ cười\nđung đưa theo từng tiếng đàn của tôi.{TAG:0e000a0002000000} Đó chính là điều\nkhiến thế giới của tôi luôn tràn đầy ý nghĩa."
    },
    # 9. K.K. SP_tkk:021 (phím đàn -> cây đàn)
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk.msbt.json",
        "label": "021",
        "dst": "Chẳng phải người bạn sành điệu luôn truyền\ncảm hứng cho từng bước chân của tôi đây sao. {TAG:0e00320003000000}{TAG:0e006e0001000000},{TAG:0e000a0002000000}{TAG:0e002d000600040000cd0000}\ncậu đã sẵn sàng để tôi phiêu hết mình cùng cây đàn chưa?"
    },
    # 10. K.K. SP_tkk:027 (deep cut -> bản nhạc hiếm ít người biết)
    {
        "file": "TalkSNpc_USen/tkk/SP_tkk.msbt.json",
        "label": "027",
        "dst": "Được rồi, một bản nhạc hiếm ít người biết đúng không.{TAG:0e000a0002000000}\n{TAG:0e002d000600040000cd0000}Nói tôi nghe tên bản nhạc cậu muốn nào?"
    },
    # 11. Niko SP_mnc_03_WherearenOrder:601 (đồ ngốc -> câu chào lịch sự)
    {
        "file": "TalkSNpc_USen/mnc/SP_mnc_03_WherearenOrder.msbt.json",
        "label": "601",
        "dst": "{TAG:0e0028000600040000cd0000}Được rồi, xin vui lòng đợi một chút nhé,\n{TAG:0e0073000100020000cd}."
    },
    # 12. Niko SP_mnc_03_WherearenOrder:602 (chuẩn ngữ cảnh)
    {
        "file": "TalkSNpc_USen/mnc/SP_mnc_03_WherearenOrder.msbt.json",
        "label": "602",
        "dst": "{TAG:0e0028002500040000cd0000}Được rồi.{TAG:0e000a0001000000} Thế nhé.{TAG:0e000a0001000000} Cậu sẽ đi tìm bạn cùng phòng cho khách hàng\ncủa tụi mình, đúng không nào {TAG:0e006e0001000000}?{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Một vị khách du lịch trên đảo thật hợp tính\nvới {TAG:0e0073000100020000cd} ấy?{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Hãy tìm họ, giải thích tường tận mọi chuyện,\nrồi dẫn họ về lối này nhé!"
    },
    # 13. Niko SP_mnc_03_WherearenOrder:603 (tôi/tụi tôi -> tớ/tụi tớ)
    {
        "file": "TalkSNpc_USen/mnc/SP_mnc_03_WherearenOrder.msbt.json",
        "label": "603",
        "dst": "{TAG:0e0028002000040000cd0000}Hoặc nếu cậu muốn trao đổi với vị khách\nđã sở hữu nhà nghỉ dưỡng rồi,{TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000}\ncứ ngồi xuống ghế nhé,{TAG:0e000a00000002002800}{TAG:0e0028000600040000cd0000} để tớ gọi điện liên hệ cho họ.\n{TAG:0e0028002200040000cd0000}Được rồi, tụi tớ trông cậy cả vào cậu đấy!"
    },

    # --- ROUND 3 FINDINGS ---
    # 14. Sisterly MAIL_Tkk_BirthdayDemo:Msg_AN_03 (chị - em/nhóc, ngượng ngùng dễ thương)
    {
        "file": "Mail_USen/MAIL_Tkk_BirthdayDemo.msbt.json",
        "label": "Msg_AN_03",
        "dst": "Cầu chúc em một ngày sinh nhật ngập tràn niềm vui... Thôi dẹp đi, chị chẳng tài nào mở miệng nói mấy câu hoa mỹ thế này được. Nói ngắn gọn thì, CHÚC MỪNG SINH NHẬT NHÉ! Cảm ơn nhóc vì đã làm đứa em chí cốt của chị. Chị quý nhóc lắm đấy. Đang hóng xem chị em mình sắp tới sẽ quậy tưng bừng trò gì đây!"
    },
    # 15. Sisterly MAIL_AN_BirthDayN:102 (chị - em/nhóc)
    {
        "file": "Mail_USen/NNpc/G4_An/MAIL_AN_BirthDayN.msbt.json",
        "label": "102",
        "dst": "Chị nói thật lòng thế này nhé—món quà của nhóc tuyệt đến mức khiến sống mũi chị cay cay. Chắc hẳn kiếp này chị đã làm được điều gì đó tốt đẹp lắm nên mới có được đứa em chí cốt như nhóc. Chị cảm kích vô cùng, nên có chút quà mọn này gửi tặng lại nhóc đây."
    },
    # 16. Sisterly MAIL_RND_MsgC_AN:201 (chị - nhóc)
    {
        "file": "Mail_USen/Rnd/MsgC/MAIL_RND_MsgC_AN.msbt.json",
        "label": "201",
        "dst": "Chị phải viết thư hồi âm ngay tắp lự để nhóc biết chị cảm kích nhường nào. Chắc chắn là chị chẳng thể chờ thêm giây nào để nói điều đó với nhóc rồi."
    },
    # 17. Isabelle SP_PublicAnnouncement_01_Sza:007_01 (mình - mọi người, bỏ tôi/chúng tôi)
    {
        "file": "TalkSNpc_USen/PublicAnnouncement/SP_PublicAnnouncement_01_Sza.msbt.json",
        "label": "007_01",
        "dst": "{TAG:0e0028001a00040000cd0000}Mọi người có tin nổi không?{TAG:0e000a0002000000}\nHôm nay đã là ngày cuối cùng của năm {TAG:0e005a001b000000} rồi đấy!{TAG:0e000a0002000000}\n{TAG:0e0028001000040000cd0000}Một năm vừa qua thực sự mang lại biết bao kỷ niệm quý giá cho mình{TAG:0e006e0000000000}\n{TAG:0e0028002000040000cd0000}Ôi chao!{TAG:0e000a0003000000}{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Mình phải đổi đề tài ngay thôi kẻo nước mắt\nrơi ướt sũng cả micro bây giờ.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Để chào đón đêm Giao Thừa,{TAG:0e000a0001000000}\ntrên đảo sẽ tổ chức một sự kiện {TAG:0e000000030002000100}Đếm Ngược{TAG:0e00000003000200ffff}\nhoành tráng ngay tại quảng trường.\n{TAG:0e0028000200040000cd0000}Sẽ có quầy bán và phát quà lưu niệm\nsuốt cả ngày,{TAG:0e000a0001000000} {TAG:0e0028002500040000cd0000}vì thế mọi người nhớ ghé qua\nchung vui cùng lễ hội nhé!\n{TAG:0e0028000300040000cd0000}Mình thực sự rất nóng lòng được cùng tất cả mọi người trên đảo đón chào năm mới!"
    },
    # 18. Isabelle SP_PublicAnnouncement_01_Sza:007_02 (mọi người)
    {
        "file": "TalkSNpc_USen/PublicAnnouncement/SP_PublicAnnouncement_01_Sza.msbt.json",
        "label": "007_02",
        "dst": "{TAG:0e0028000200040000cd0000}Chào buổi tối mọi người!{TAG:0e000a0003000000} Sự kiện {TAG:0e000000030002000100}Đếm Ngược\n{TAG:0e00000003000200ffff}chào đón Giao Thừa đang diễn ra tại quảng trường\nngay lúc này rồi đấy!{TAG:0e000a0007000400d2000000}{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Chỉ còn ít phút nữa thôi là sang năm mới rồi,\nmọi người hãy nhanh chân ra quảng trường nhé.\n{TAG:0e0028002200040000cd0000}Hẹn gặp lại mọi người ở đó nha!{TAG:0e000a0007000400d2000000}"
    },
    # 19. Redd SP_fox:003 (chú em, Mức Giá Ưu Đãi Chỗ Người Nhà)
    {
        "file": "TalkSNpc_USen/fox/SP_fox.msbt.json",
        "label": "003",
        "dst": "{TAG:0e0028001b00040000cd0000}{TAG:0e000a00000002002800}Trông kìa!{TAG:0e000a0002000000} {TAG:0e00320003000000}{TAG:0e006e0001000000}!\nChú em tìm thấy tôi rồi nhé!{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Chú em cất công ghé thăm làm tôi cảm kích ghê gớm.{TAG:0e000a0002000000}\nTôi đã nói qua về Mức Giá Ưu Đãi Chỗ Người Nhà\nchưa nhỉ? {TAG:0e0028000300040000cd0000}Vì chú em chắc chắn sẽ được hưởng mức giá đó đấy!"
    },
    # 20. Gulliver SP_gul:023 (tớ nghĩ là có thể sửa... tớ - cậu)
    {
        "file": "TalkSNpc_USen/gul/SP_gul.msbt.json",
        "label": "023",
        "dst": "{TAG:0e0028000000040000cd0000}Nếu cậu tìm đủ {TAG:0e000000030002000100}{TAG:0e005a00000002000000} {TAG:0e0032000800240000000a0070006100720074007300080070006100720074000a0070006100720074007300}{TAG:0e00000003000200ffff}, tớ nghĩ là\ncó thể sửa lại được máy liên lạc đấy.{TAG:0e000a00000002002800}\n{TAG:0e0028000700040000cd0000}Tớ trông cậy cả vào cậu đấy, thuyền trưởng!"
    },
    # 21. Cranky MAIL_KO_ReSpecial:120 (tường nhà CHÁU, bác - cháu)
    {
        "file": "Mail_USen/NNpc/B3_Ko/MAIL_KO_ReSpecial.msbt.json",
        "label": "120",
        "dst": "Nói thật lòng thì, bác đã có sẵn một cái đồ treo tường kiểu cách y hệt cái cháu gửi tặng rồi. Nhưng cái này trông mới hơn cái cũ của bác, nên bác đã treo phắt nó lên tường rồi! Giờ thì, cháu cứ cầm lấy món này mà treo lên tường nhà CHÁU nhé... nếu thấy hợp lý và vừa mắt."
    },
    # 22. Cranky MAIL_KO_SendPresent:006 (Gửi nhóc {TAG})
    {
        "file": "Mail_USen/NNpc/B3_Ko/MAIL_KO_SendPresent.msbt.json",
        "label": "006",
        "dst": "Gửi nhóc {TAG:0e006e0003000000},"
    },
    # 23. Sable SP_hgs:046 (Tôi và Mabel)
    {
        "file": "TalkSNpc_USen/hgs/SP_hgs.msbt.json",
        "label": "046",
        "dst": "{TAG:0e0014000200020006cd}{TAG:0e0028000600040000cd0000}Tôi và {TAG:0e000000030002000300}Mabel {TAG:0e00000003000200ffff}cảm kích vô cùng\nkhi bạn luôn dành thời gian ghé qua tiệm,\n{TAG:0e006e0001000000}."
    }
]

base_raw = "raw/"
base_tr = "translated/"
tag_re = re.compile(r"\{TAG:[0-9a-fA-F]+\}")

def main():
    print("=== BẮT ĐẦU KIỂM TRA VÀ APPLY CÁC BỔ SUNG AUDIT ROUND 2 & ROUND 3 ===")
    
    # 1. Validation pass
    for item in FIXES:
        raw_p = os.path.join(base_raw, item["file"])
        with open(raw_p) as f:
            raw_entries = {e["label"]: e for e in json.load(f).get("entries", [])}
        raw_entry = raw_entries.get(item["label"])
        assert raw_entry is not None, f"Label {item['label']} not in {raw_p}"
        raw_tags = tag_re.findall(raw_entry["src"] or "")
        dst_tags = tag_re.findall(item["dst"] or "")
        assert raw_tags == dst_tags, f"Tag mismatch in {item['file']}:{item['label']}: {raw_tags} vs {dst_tags}"

    print(f"-> 100% kiểm tra tags thành công trên toàn bộ {len(FIXES)} nhãn.")

    # 2. Apply to translated/
    file_map = {}
    for item in FIXES:
        file_map.setdefault(item["file"], []).append(item)

    for rel_path, items in file_map.items():
        tr_p = os.path.join(base_tr, rel_path)
        with open(tr_p) as f:
            tr_data = json.load(f)
        entry_dict = {e["label"]: e for e in tr_data.get("entries", [])}
        for it in items:
            lbl = it["label"]
            assert lbl in entry_dict, f"Label {lbl} not in {tr_p}"
            entry_dict[lbl]["dst"] = it["dst"]
        with open(tr_p, "w", encoding="utf-8") as f:
            json.dump(tr_data, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print(f"Đã cập nhật {len(items)} nhãn trong {rel_path}")

    print(f"\n-> Đã apply thành công {len(FIXES)} nhãn vào translated/!")

if __name__ == "__main__":
    main()
