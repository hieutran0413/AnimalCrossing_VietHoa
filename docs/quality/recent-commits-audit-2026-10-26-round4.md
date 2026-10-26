# Audit mới — milestone 13–16, 2026-10-26

Snapshot HEAD: `c09fc09c`. Diff dịch từ `f4fe03c7` có 751 nhãn thay dst; kiểm danh sách tag với raw cho 751/751 nhãn không có lệch. Chỉ đọc sâu các nhóm Tutorials, Wardell và mẫu System nêu dưới; không chứng nhận toàn bộ 751 nhãn đã duyệt ngữ cảnh. Không sửa dst.

## Findings

### [P2] Tom Nook vẫn ta–cháu trong Tutorials

[Tutorials_Prologue3_Orientation1.msbt.json — 103](../../translated/Tutorials_USen/Tutorials_Prologue3_Orientation1.msbt.json#L83)

103 tự xưng ta gọi cháu; mạch Orientation3:007,011,012_04,013_01,015,016,021_02,043_02,045_01_02,054,061_02,111_10 cũng dùng ta/cháu. Nguồn 103 định danh Tom Nook, hợp đồng chốt tôi–cậu.

Đề xuất: Duyệt và sửa từng nhãn cùng các lượt nối, giữ tôi–cậu.

### [P2] Timmy gọi người chơi là bạn trong phần vừa hiệu đính

[Tutorials_Prologue3_Orientation2_Rcm.msbt.json — 002_03](../../translated/Tutorials_USen/Tutorials_Prologue3_Orientation2_Rcm.msbt.json#L43)

Orientation2_Rcm:002_03,101_01,101_02,101_03,111_01,111_02,111_03,122,1002 đều gọi bạn. Airport:023,024,101,102 và các nhãn chuyển máy cũng có biến thể này. Chuẩn chốt là em/tụi em–mình/quý khách.

Đề xuất: Duyệt riêng từng lượt, chọn mình/quý khách; không gán persona người nói cho lời phát thanh hoặc đáp án.

### [P2] Jock mở đầu vẫn xưng tôi

[Tutorials_Prologue4_Orientation2_HA.msbt.json — 004](../../translated/Tutorials_USen/Tutorials_Prologue4_Orientation2_HA.msbt.json#L28)

Orientation2_HA:004,008_03,022 xưng tôi, trái tớ–cậu. 004 và lựa chọn kế tiếp xác nhận NPC đang bàn vị trí dựng lều với người chơi.

Đề xuất: Dùng tớ, đồng thời giữ giọng năng động mà không tự thêm tần suất mỗi ngày nếu nguồn không nêu.

### [P1] Hướng dẫn sử dụng đồ bị đổi thành đặt đồ

[Tutorials_Prologue4_Orientation3.msbt.json — 061_02](../../translated/Tutorials_USen/Tutorials_Prologue4_Orientation3.msbt.json#L408)

061_01 hướng dẫn mở gói; 061_02 tiếp tục hướng dẫn tương tác đồ đã có trước mặt bằng nút A; 061_03 là lên giường. Bản Việt 061_02 thêm “đặt một món đồ nội thất” làm sai hành động thao tác.

Đề xuất: “Để sử dụng đồ dùng mới hoặc một món nội thất, hãy đứng trước nó rồi nhấn…”; giữ icon nút.

### [P2] Tiêu đề chủ đề sau sửa tag vẫn hỏng câu

[OneRoom_ThemeName.msbt.json — 0132](../../translated/System_USen/OneRoom/OneRoom_ThemeName.msbt.json#L673)

0132 còn “Âm thanh s của Phố”. 0080 còn “Mảnh Mì Ý Của Tôi Thiên Đường”; 0294 còn “Một Ngôi nhà ở Gồ ghề”; 0008 trong diff milestone16 còn “Luôn trên cái Di chuyển”. Đây là nhãn đã thay đổi trong commit sửa tag, không phải nội dung được nghiệm thu.

Đề xuất: Hiệu đính cả tiêu đề theo nghĩa rồi đặt tag đúng phạm vi; không chỉ giữ đúng danh sách tag.

### [P1] Tiêu đề vẫn có NUL và rác biên tập

[OneRoom_ThemeName.msbt.json — 0373](../../translated/System_USen/OneRoom/OneRoom_ThemeName.msbt.json#L1878)

6 nhãn đã thay đổi còn U+0000 giữa câu: 0084,0109,0162,0266,0288,0373. 0162 còn [4] và dấu ba chấm rời rạc. Bộ mã hóa hiện ghi từng ký tự nên NUL đi vào nhị phân; chưa có bằng chứng game xử lý an toàn ký tự này.

Đề xuất: Loại NUL/rác theo từng nhãn sau đối chiếu nguồn; thêm chốt phát hiện control character ngoài nguồn. Kiểm binary và hiển thị; chưa kết luận crash hoặc cắt câu khi chưa kiểm thiết bị.

### [P2] Thuật ngữ đánh giá đảo còn dịch máy

[LifeSupport_sza.msbt.json — 054](../../translated/System_USen/LifeSupport/LifeSupport_sza.msbt.json#L83)

LifeSupport_sza:054 dùng “đánh giá hình ảnh cao nhất” cho highest image rating, trong ngữ cảnh hoa linh lan và xếp hạng đảo. Đây không phải điểm của ảnh chụp.

Đề xuất: Dùng đánh giá đảo/xếp hạng đảo cao nhất, nhất quán glossary và màn đánh giá đảo.

### [P1] Build vẫn bỏ bản Việt sai tag và xuất tiếng Anh thay vì chặn

`tools/build_archive.py:70` bắt ValueError từ check_tags rồi chỉ in warning; câu đó không vào trans_map, sau đó nhánh fallback lấy orig_text. Build vẫn có thể thành công khi bản Việt bị loại. Hành vi này mâu thuẫn chốt chặn trong hợp đồng v1.1 và làm các milestone build thành công không đủ chứng minh giữ toàn bộ bản dịch. Cần trả lỗi và dừng trước khi công bố artifact; không xử lý bằng cách chỉ sửa hết số warning hiện tại.

Đã chạy 14 test hiện có: đều OK nhưng có warning dropping invalid tag. Test build_blocks_tag_error chỉ chờ bất kỳ ValueError nào; mock round-trip có thể tạo ValueError sau khi tag bị bỏ, nên chưa chứng minh chốt tag thật sự dừng build. Cần kiểm đúng lỗi tag, không gọi pack/compress và không xuất artifact khi sai tag.

## Trạng thái audit trước và giới hạn

Diff mới đã thấy khắc phục các nhãn thư Sisterly, Redd, Gulliver và Niko từng báo. Lượt này chưa tái nghiệm thu toàn bộ mọi nhóm audit cũ. Chưa build game thật, deploy hoặc kiểm thiết bị. Giữ nguyên các tệp chưa commit của agent khác.
