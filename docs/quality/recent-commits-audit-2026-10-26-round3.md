# Audit tiếp — thư và NPC, 2026-10-26

Snapshot: `186eb310`; dữ liệu dịch không thay đổi so với snapshot lượt 2. Lượt này đọc thêm nhóm thư và NPC ngoài K.K./Kapp’n trong diff từ `3175fa43`, mở câu lân cận cho các finding. Không tính toàn bộ 519 nhãn là đã duyệt ngữ cảnh.

**7 nhóm lỗi bổ sung, mức P2.** Không sửa dst trong audit.

## [P2] Sisterly trong thư vẫn tôi–bạn

- [MAIL_Tkk_BirthdayDemo.msbt.json — Msg_AN_03](../../translated/Mail_USen/MAIL_Tkk_BirthdayDemo.msbt.json#L293); commit gần nhất của file `f0a956d7`.
- [MAIL_AN_BirthDayN.msbt.json — 102](../../translated/Mail_USen/NNpc/G4_An/MAIL_AN_BirthDayN.msbt.json#L48); commit gần nhất của file `f0a956d7`.
- [MAIL_RND_MsgC_AN.msbt.json — 201](../../translated/Mail_USen/Rnd/MsgC/MAIL_RND_MsgC_AN.msbt.json#L63); commit gần nhất của file `f0a956d7`.

Ba nhãn Msg_AN_03, MAIL_AN_BirthDayN:102 và MAIL_RND_MsgC_AN:201 là lời Sisterly gửi người chơi, nhưng dùng tôi/bạn. Hợp đồng chốt chị–em/nhóc/cậu. Msg_AN_03 còn biến phần tự thú ngượng ngùng thành “uốn éo… sến súa”, tăng sắc thái chê bai.

Đề xuất: Viết lại từng nhãn theo chị–em/nhóc/cậu, giữ sự cảm kích và nhịp ngượng ngùng của nguồn.

## [P2] Isabelle: thông báo giao thừa còn sai persona

- [SP_PublicAnnouncement_01_Sza.msbt.json — 007_01](../../translated/TalkSNpc_USen/PublicAnnouncement/SP_PublicAnnouncement_01_Sza.msbt.json#L183); commit gần nhất của file `f0a956d7`.

007_01 lặp tôi/chúng tôi trong lời thông báo của Isabelle. Đây là lượt nói trước toàn đảo; nguồn không có người khác nói thay. Nhãn 007_02 liền sau cũng là thông báo sự kiện giao thừa.

Đề xuất: Dùng mình/em và mọi người đúng hợp đồng; diễn đạt phần ban tổ chức không ép “chúng tôi” nếu chưa được chốt.

## [P2] Redd: người anh em ngoài cách gọi đã chốt

- [SP_fox.msbt.json — 003](../../translated/TalkSNpc_USen/fox/SP_fox.msbt.json#L38); commit gần nhất của file `f0a956d7`.

SP_fox:003 lặp người anh em ba lần khi nói trực tiếp với người chơi. Hợp đồng Redd gọi chú em; cách nói thân tình chào hàng cần nhất quán.

Đề xuất: Dùng chú em theo từng vế, giữ trò giả thân thích trong tên ưu đãi.

## [P2] Gulliver: đổi khả năng thành chắc chắn, vẫn sai tự xưng

- [SP_gul.msbt.json — 023](../../translated/TalkSNpc_USen/gul/SP_gul.msbt.json#L208); commit gần nhất của file `f0a956d7`.

Should be able to fix thể hiện dự kiến có thể sửa, không cam kết chắc chắn. Bản dịch tự thêm chắc chắn và dùng tôi, trong khi hợp đồng gul cho tớ/ta. Nhãn 022 xác nhận người chơi tìm linh kiện để nhân vật thử sửa.

Đề xuất: “Nếu bạn tìm đủ…, tớ nghĩ là có thể sửa…”; chọn tớ–cậu/bạn theo mạch, giữ tag số lượng.

## [P2] Cranky: YOUR bị dịch thành nhà BẠN giữa nhóc–lão

- [MAIL_KO_ReSpecial.msbt.json — 120](../../translated/Mail_USen/NNpc/B3_Ko/MAIL_KO_ReSpecial.msbt.json#L183); commit gần nhất của file `f0a956d7`.

Nguồn nhấn mạnh tường nhà người nhận để đối lập với đồ đã treo nhà người gửi. “Nhà BẠN” đổi cách gọi ngay trong câu vốn dùng nhóc; lão cũng khác lựa chọn bác/lão già này đã chốt.

Đề xuất: Dùng “tường nhà NHÓC/CHÁU” theo quan hệ đã chọn; giữ ý quà đáp lễ và xưng hô ổn định.

## [P2] Cranky: lời đề thư “Gửi nhóc bạn” không tự nhiên

- [MAIL_KO_SendPresent.msbt.json — 006](../../translated/Mail_USen/NNpc/B3_Ko/MAIL_KO_SendPresent.msbt.json#L38); commit gần nhất của file `cff983e4`.

To my bud là lời đề thư thân tình, không có cấu trúc tương ứng “nhóc bạn”. Các nhãn 005/007 cùng file là mẫu đề thư khác, không làm cụm này hợp nghĩa.

Đề xuất: “Gửi nhóc…” hoặc “Gửi cháu…”; giữ nguyên tag tên và dấu câu.

## [P2] Sable: tự xưng em thay vì tôi

- [SP_hgs.msbt.json — 046](../../translated/TalkSNpc_USen/hgs/SP_hgs.msbt.json#L153); commit gần nhất của file `f0a956d7`.

Nguồn nhắc Mabel ở ngôi thứ ba trong mạch khách ghé tiệm (045–046–050), nên không được áp persona Mabel chỉ vì cùng nhóm Able Sisters. Bản mới “Em và Mabel” trái lựa chọn tôi của Sable trong hợp đồng.

Đề xuất: Xác minh người nói Sable bằng scene nếu cần rồi dùng “Tôi và Mabel…”; ghi bằng chứng thay vì suy riêng mã thư mục.

## Phạm vi kết luận

Các lỗi nêu trên có trong bản dịch hiện tại và thuộc các nhãn đã sửa gần đây; không kết luận chỉ từ tên thư mục với file nhiều vai. Riêng Sable, nguồn nhắc Mabel là bằng chứng phân biệt bước đầu; cần scene để đóng xác minh danh tính. Các mẫu lân cận trong JSON được dùng để hiểu loại nội dung, không mặc định là cùng nhánh chạy. Không chạy build/deploy hoặc xác nhận layout thiết bị.
