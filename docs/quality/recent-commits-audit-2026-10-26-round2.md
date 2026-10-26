# Audit commit gần đây — lượt 2, 2026-10-26

Snapshot HEAD: `0f052d3a`. So với `3175fa43`, có 519 nhãn thay dst. Đã kiểm tag toàn bộ 519 nhãn: không lệch danh sách với raw. Đọc tập trung các nhóm Kapp’n/K.K. trong milestone 9–12 và mở nhãn lân cận cho các finding bên dưới. Chưa đọc duyệt đủ ngữ cảnh toàn bộ 519 nhãn; không nghiệm thu các milestone chỉ từ lượt này.

**Kết luận: còn lỗi cần sửa trước khi nghiệm thu.**

## Findings

### [P2] Kapp’n: thành ngữ cảm thán bị dịch thành chuyển động thật

[SP_kpp.msbt.json — 005](../../translated/TalkSNpc_USen/kpp/SP_kpp.msbt.json#L93)

Shiver me timbers là lời cảm thán; “rung chuyển cả mạn thuyền rồi” tả một việc không xảy ra. Câu sau là lời hẹn khi người chơi đổi ý.

Đề xuất: Dùng lời cảm thán hợp giọng chú, rồi giữ lời hẹn.

### [P2] Kapp’n: get your feet wet còn dịch sát chữ

[SP_kpp.msbt.json — 013](../../translated/TalkSNpc_USen/kpp/SP_kpp.msbt.json#L163)

“Tập làm quen chân” không tự nhiên và không diễn đạt rõ điều kiện đã thử tour sân bay. 012 và 013 cùng giải thích lý do chưa thể lên thuyền.

Đề xuất: “Trước hết, nhóc cần thử một chuyến tour ở sân bay để lấy kinh nghiệm…”; giữ hình ảnh cát biển nếu diễn đạt tự nhiên.

### [P2] Kapp’n: tái xuất hiện lão già ngoài persona

[SP_kpp.msbt.json — 111](../../translated/TalkSNpc_USen/kpp/SP_kpp.msbt.json#L208)

111 tự xưng “lão già này” rồi đổi sang chú. SP_kpp_02_TourIsland:013 và SP_kpp_Amiibo:101 cũng còn “lão già Kapp’n”. Lỗi persona đã báo trước vẫn chưa khép kín.

Đề xuất: Dùng chú theo từng nhãn, giữ tên Kapp’n và tag tên; không thay hàng loạt.

### [P2] K.K.: take it from the top thành chỉ dẫn quay lại

[SP_tkk_Spot_WherearenMainField.msbt.json — 002_003](../../translated/TalkSNpc_USen/tkk/SP_tkk_Spot_WherearenMainField.msbt.json#L28)

Sau khi người chơi dọn túi, K.K. tiếp tục trao quà. “Cứ quay lại từ đầu nhé” hướng người chơi đi làm lại, thay vì người nói bắt đầu lại lời cảm ơn. Nhãn trước 002_002 xác nhận quà đang bị hoãn do túi đầy.

Đề xuất: “Được rồi, ta bắt đầu lại nhé. Cảm ơn cậu…”

### [P2] K.K.: strings thành phím đàn

[SP_tkk_HotelGuest.msbt.json — 201_05](../../translated/TalkSNpc_USen/tkk/SP_tkk_HotelGuest.msbt.json#L68)

Nguồn nói rõ “swaying to my strings”; “theo từng phím đàn” đổi dây đàn thành phím. SP_tkk:021 cũng tự thêm phím đàn; HotelGuest:201_04 dùng dạo phím dù nguồn không chỉ phím.

Đề xuất: Dùng tiếng đàn/dây đàn/gảy đàn phù hợp câu; 201_04 nói nghịch giai điệu, chuẩn bị buổi diễn.

### [P2] Niko: vẫn tôi/tụi tôi trái lựa chọn đã chốt

[SP_mnc_03_WherearenOrder.msbt.json — 603](../../translated/TalkSNpc_USen/mnc/SP_mnc_03_WherearenOrder.msbt.json#L298)

SP_mnc_03_WherearenOrder:603 tự xưng tôi/tụi tôi trong hướng dẫn người chơi tìm bạn cùng nhà. Hợp đồng mnc chọn em/tớ.

Đề xuất: Xác minh chủ thể của lượt thoại rồi dùng em/tớ đúng quan hệ; không tự áp theo riêng tên file.

### [P2] K.K.: deep cut thành bài ruột

[SP_tkk.msbt.json — 027](../../translated/TalkSNpc_USen/tkk/SP_tkk.msbt.json#L298)

Deep cut chỉ bản ít được biết đến trong danh mục, không khẳng định là bài yêu thích nhất của người chơi. Câu sau hỏi tên bài.

Đề xuất: “Nói tôi nghe tên bản nhạc cậu muốn nào” hoặc giữ sắc thái bài ít người biết nếu tự nhiên.

## Đối chiếu audit trước

Đã thấy sửa câu Isabelle IslandEvaluation:021 sang mình, sea pig:07303 bỏ khẳng định “độc tố chết người”, và K.K.:001 bỏ ý chơi hết mọi bản nhạc. Kapp’n vẫn còn lão già ở các nhãn nêu trên nên chưa đóng nhóm persona. Đây là kiểm lại một phần, không đóng toàn bộ 11 nhóm lỗi cũ.

Chưa chạy build, deploy hoặc kiểm hiển thị thiết bị; tag được so với raw, chưa đối chiếu binary đích trong lượt audit này. Không sửa dst. File preaudit milestone 13 chưa commit được giữ nguyên.
