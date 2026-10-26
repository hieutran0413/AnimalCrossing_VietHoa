# Audit độc lập các thay đổi gần đây — 2026-10-26

**Kết luận: chưa đủ điều kiện nghiệm thu milestone 4 và bản nháp milestone 5.**

Phạm vi snapshot: 104 nhãn thay dst trong commit `a5c87ccf` so với parent; 100 nhãn thay dst trong working tree so với HEAD `a5c87ccf`. Đã đọc sàng lọc 204 cặp nguồn/bản dịch, kiểm danh sách tag của toàn bộ 204 nhãn; mở câu lân cận cho các lỗi ngữ nghĩa/ngữ cảnh được nêu chi tiết. Không coi các nhãn còn lại là đã nghiệm thu toàn bộ ngữ cảnh. Working tree có thể tiếp tục thay đổi sau snapshot.

Kết quả tag snapshot: 204/204 khớp số lượng, hex và thứ tự với raw. Chưa xác nhận raw cùng vùng với binary đích, vị trí hiển thị hợp lý, build/deploy hoặc nghiệm thu iPhone. Đây là audit chỉ đọc bản dịch; không sửa dst.

## Lỗi cần xử lý

### [P1] Label: làm sai hướng dẫn phối đồ theo chủ đề

- Vị trí: [SP_hgc.msbt.json:010](../../translated/TalkSNpc_USen/hgc/SP_hgc.msbt.json#L78); phạm vi WIP.
- Vấn đề: Nguồn yêu cầu phối một bộ trang phục thuộc chủ đề được chèn bằng tag, rồi phối hợp hài hòa từ đầu đến chân. Bản mới thành “phối [chủ đề] cho trang phục” và “ton-sur-ton”, dễ hiểu thành bắt buộc cùng tông màu. Nhãn 009 xác nhận biến là kiểu trang phục mà Label yêu cầu.
- Đề xuất: Giữ biến chủ đề bổ nghĩa cho bộ trang phục; thay “ton-sur-ton” bằng “phối hợp hài hòa”.
- Hash dst snapshot: `942b5de419a0729035a2686bb8e6f406fd164d3d42e96ac684ea804fc9c57c72`.

### [P2] Snooty: đổi cảm giác dễ chịu thành nhận xét bằng mắt

- Vị trí: [OT_FreeB_Furniture_Genre.msbt.json:033](../../translated/TalkNNpc_USen/G3_Ot/Free/OT_FreeB_Furniture_Genre.msbt.json#L173); phạm vi WIP.
- Vấn đề: Nguồn chuyển từ lo nóng/toát mồ hôi sang “actually, that’s rather nice”; bản mới tự thêm “ngắm kỹ”, đổi phản ứng cảm nhận thành đánh giá vẻ ngoài. Các tag vẫn khớp, nên kiểm tag không phát hiện được.
- Đề xuất: Dùng “mà… thật ra cũng dễ chịu đấy chứ…”; kiểm vật thể được chèn trong game trước khi nghiệm thu.
- Hash dst snapshot: `d51530ee7b22811ef91d523d7b3e34015c39c4be410154111e239e6eb6679bcf`.

### [P2] Blathers: thêm khẳng định độc tố chết người

- Vị trí: [SP_owl_Comment_DiveFish.msbt.json:DiveFish_07303](../../translated/TalkSNpc_USen/owl/SP_owl_Comment_DiveFish.msbt.json#L193); phạm vi WIP.
- Vấn đề: “This little piggy tastes like poison” nói về vị đối với kẻ săn mồi. “Chứa độc tố chết người” thêm cơ chế và mức độ gây chết mà nguồn không khẳng định.
- Đề xuất: Giữ ý vị: “Chú lợn con này có vị chẳng khác nào thuốc độc!”; đối chiếu tên sinh vật với String_USen.
- Hash dst snapshot: `2e71c146f66dbc031f47ef2681ac6d50958cc6fb4c9b8c34497a4ceef124484f`.

### [P2] Kapp’n: lệch persona và thêm hình ảnh sai

- Vị trí: [SP_kpp_Amiibo.msbt.json:101](../../translated/TalkSNpc_USen/kpp/SP_kpp_Amiibo.msbt.json#L13); phạm vi WIP.
- Vấn đề: Nhân vật tự nêu tên Kapp’n trong nguồn. Hợp đồng chốt chú–cháu/nhóc; bản mới lặp “lão/lão già”, đồng thời “giương buồm phi thuyền” không chuyển đúng “set sail and head on over”.
- Đề xuất: Dùng “chú” nhất quán và “Chú sẽ giương buồm sang đó ngay…”; không tự thêm “phi thuyền”.
- Hash dst snapshot: `3bb9ac7cd88e1160dcd412d13113dc3e14a3c044e9c846c8428e627fd0263442`.

### [P2] Isabelle: còn sai đại từ và calque

- Vị trí: [SP_sza_50_IslandEvaluation.msbt.json:021](../../translated/TalkSNpc_USen/sza/SP_sza_50_IslandEvaluation.msbt.json#L138); phạm vi WIP.
- Vấn đề: Bản mới vẫn “Và tôi tin rằng” trái mình/em đã chốt; “head to toe” tiếp tục thành “từ đầu đến chân” khi đối tượng là đảo. Câu lân cận thuộc đánh giá cảnh quan đảo.
- Đề xuất: Dùng “mình”; chuyển thành “khắp hòn đảo… từ suối ra tới biển” phù hợp tag/nhịp hiện có.
- Hash dst snapshot: `50e1f80f1a3c20d37b58af901301c9aa5334ef45daa742a5c8e2390ac1829f50`.

### [P2] Lazy: nhãn vừa sửa vẫn xưng mình

- Vị trí: [BO_Select_General.msbt.json:010](../../translated/TalkNNpc_USen/B1_Bo/Select/BO_Select_General.msbt.json#L153); phạm vi M4.
- Vấn đề: Cả đầu câu và câu gửi quà đều tự xưng “mình” trong BO_Select_General:010. Đây là NPC cảm ơn người chơi, không phải độc thoại. Câu lân cận 100 cũng dùng tớ.
- Đề xuất: Sửa hai lần tự xưng thành “tớ” theo đúng nhãn; không thay đại từ toàn file.
- Hash dst snapshot: `7a130bdc4531e0edc9c5f9f80ce11cef84cba49be7baf9fea13c91b526044a1d`.

### [P2] Sinh nhật năm nhuận: mất nghĩa ăn mừng bù

- Vị trí: [OT_GEvent_BirthdayP_G.msbt.json:016](../../translated/TalkNNpc_USen/G3_Ot/GEvent/OT_GEvent_BirthdayP_G.msbt.json#L73); phạm vi M4.
- Vấn đề: Nhãn 015 xác nhận sinh nhật 29/2. “Catching up” trong 016 là ăn mừng bù các sinh nhật đã lỡ, không phải còn nhiều chuyện “bù đắp lại cho nhau”.
- Đề xuất: Đổi vế cuối sang “Còn phải ăn mừng bù những lần trước nữa chứ.”, giữ nguyên tag.
- Hash dst snapshot: `2333428e91c28a3d465fa11ae3a4591bddcea190e1c68d34dc19d9574684752d`.

### [P2] K.K.: all jammed out thành chơi hết mọi bản nhạc

- Vị trí: [SP_tkk.msbt.json:001](../../translated/TalkSNpc_USen/tkk/SP_tkk.msbt.json#L13); phạm vi M4.
- Vấn đề: Nguồn là lời dừng diễn/hết sức diễn, không khẳng định đã chơi hết danh mục bài. “Tôi vừa chơi hết các bản nhạc rồi” tạo thông tin về repertoire không có trong nguồn.
- Đề xuất: Dùng “Hôm nay tôi diễn đến đây thôi…”; đối chiếu trigger nếu cần phân biệt hết sức với kết thúc buổi diễn.
- Hash dst snapshot: `07edf548a28f01a9430e707e299f98b02f4d11a4e54d0400eee477d11cfde5ef`.

### [P2] Smug: mất ý tự sáng tạo tiếng lóng

- Vị trí: [ZK_FreeA_ClothesP.msbt.json:309](../../translated/TalkNNpc_USen/B4_Zk/Free/ZK_FreeA_ClothesP.msbt.json#L513); phạm vi M4.
- Vấn đề: Nhân vật đang thử phát minh từ “NOODLING”. Thay bằng “CHẤT CHƠI” vốn là cách nói quen thuộc làm câu sau “cố biến nó thành tiếng lóng thịnh hành” mất hiệu quả gây cười.
- Đề xuất: Giữ từ bịa hoặc tạo cách nói mới có dụng ý, rồi lặp đúng từ đó ở câu hỏi tiếp theo; không chỉ thay bằng tiếng lóng phổ biến.
- Hash dst snapshot: `44a3a65c817c20213dc0442eb02da9adb1014088d508ed91eab092f9b8434cb2`.

### [P2] Sisterly gọi người chơi là “cưng” ngoài ma trận đã chốt

Milestone 4 đưa “cưng” vào AN_FreeA_ClothesP:308, AN_FreeA_First01:017, AN_FreeA_First02:017, AN_Game_HighLow:115, AN_Facility_Cafe:024_01, AN_Spot_WherearenMainField:117_02, AN_Quest_CatchFishInsect_Begin:016. Hợp đồng chốt em/nhóc/cậu. Cần chọn theo từng câu; không thêm biến thể rồi báo đã chuẩn persona. Các câu này nói trực tiếp với người chơi.

### [P2] Script áp dụng milestone 5 bỏ qua kiểm tra bản dịch đã thay đổi

`tools/apply_milestone_round5.py` tạo remediation_map chỉ từ file/label/new_text, không đối chiếu old_dst/old_src trong catalog với dữ liệu hiện tại, không yêu cầu reviewer/context_evidence và không ghi sổ duyệt gắn hash hợp đồng. Chạy lại catalog cũ có thể ghi đè bản mới dù tag vẫn hợp lệ. Cần dùng translation_review.py hoặc thêm chốt stale/context và bằng chứng tương đương. Kiểm tag hiện tại không thay thế được các chốt này.

## Giới hạn và hướng xử lý

- Các câu lân cận còn lỗi ngoài nhãn sửa, ví dụ OT_GEvent_BirthdayP_G:015 vẫn “đứa trẻ nhảy vọt”, ZK_Conv_FU:103 vẫn “bánh xèo” cho pancakes và :201 vẫn “bắt được sự trôi dạt”. Việc sửa một từ khóa chưa thể đóng audit cả mạch thoại.
- ZK_Conv_FU:104 gọi NPC khác là “em”: chưa kết luận chỉ từ ma trận hướng người chơi. Cần xác minh quan hệ hai nhân vật và toàn cuộc nói chuyện, không tự áp cậu theo tên thư mục.
- Bảng mapping NPC trong hợp đồng còn mơ hồ; work item đã gọi chm là Nat, chy là Flick, bey là C.J., khác tên gán trong bảng. Không dùng mapping chưa xác minh để tự sửa đại từ. Cần audit mapping riêng bằng nguồn định danh trước khi mở rộng tự động.
- Chỉ tái nghiệm thu sau khi nhận diff mới và đối chiếu lại nguồn, mạch thoại, tag; kiểm thiết bị vẫn cần bằng chứng riêng.
