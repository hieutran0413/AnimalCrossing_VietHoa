---
doc_type: verified-status
project: "Animal Crossing New Horizons Vietnamese Localization"
status: active
last_updated: 2026-10-26
update_rule: verified evidence only
---

# Feature Status & Localization Progress

Bảng theo dõi tiến độ Việt hóa 100% toàn bộ game Animal Crossing: New Horizons (ACNH).

## At a glance

| Hạng mục / Archive | Trạng thái hiện tại | Đã hoàn thành & Hoạt động tốt | Điểm cần rà soát thêm | Hành động kế tiếp | Bằng chứng / File chi tiết | Ngày kiểm tra |
| --- | --- | --- | --- | --- | --- | --- |
| **Tutorials_USen** (Màn mở đầu, Sân bay, Chọn đảo) | accepted | Khôi phục 100% xưng hô Timmy & Tommy (`em / tụi em – mình`). 0 lỗi "cháu". Lời mời bắt đầu chuẩn "chúng mình". | Đã khóa cứng, cấm regex hàng loạt | Giữ nguyên trạng | [commit 3bf54bd6](https://github.com/hieutran0413/AnimalCrossing_VietHoa/commit/3bf54bd6) | 2026-10-25 |
| **TalkSNpc_USen** (74 NPC đặc biệt, 66 thư mục) | in progress — audit chất lượng dịch | Đã hoàn thành Milestone 1 (31 nhãn), Milestone 2 (27 nhãn) và Milestone 3 (22 nhãn Special NPC: Celeste, K.K. Slider, Gullivarrr, Gulliver, Chip, Joan, Redd, Blathers, Flick, Harvey, Isabelle, Tom Nook, Snowman, Harriet, Phineas, Cyrus & Reese). 100% tag đối chiếu nguồn. | Tiếp tục rà soát các NPC đặc biệt còn lại. | Tiếp tục rà từng cụm thoại và từng persona, kiểm tag theo nhãn. | [Bản ghi audit](../work-items/active/translation-quality-audit-2026-10-25.md) | 2026-10-26 |
| **TalkNNpc_USen** (417 dân làng, 8 nhóm tính cách) | in progress — audit chất lượng dịch | Đã hoàn thành Milestone 1 (57 nhãn), Milestone 2 (69 nhãn) và Milestone 3 (138 nhãn villager: xử lý triệt để 107 lỗi "unpack" -> "giải nén" khi dọn nhà mới cho toàn bộ 8 nhóm tính cách và 31 nhãn thành ngữ/hội thoại villager). 100% tag đối chiếu nguồn. | Tiếp tục rà từng nhóm theo ngữ cảnh liền kề; tuyệt đối không thay thế đại từ hàng loạt. | Rà từng nhóm, theo các chuỗi thoại liền kề; không thay đại từ hàng loạt. | `tools/milestone_round3_remediations_clean.json` | 2026-10-26 |
| **TalkObj_USen & TalkFtr_USen** (Thiết bị, Đồ đạc) | in progress — audit chất lượng dịch | Đã sửa hai câu cảm ơn dùng sai cấu trúc “bảo trợ của bạn”; trong Milestone 3 sửa tiếp lỗi "unpack" ở điện thoại quán cà phê Brewster và máy Amiibo thiết kế nhà. | Tiếp tục rà soát các đối tượng và hội thoại thiết bị còn lại. | Tiếp tục đối chiếu từng mục với nguồn và ngữ cảnh tương tác. | [Bản ghi audit](../work-items/active/translation-quality-audit-2026-10-25.md) | 2026-10-26 |
| **String_USen** (5.506 vật phẩm, DIY, Menu) | accepted | Tên hóa thạch chuẩn (sọ, thân, đuôi ankylosaurus; loại bỏ mắt cá chân). Tên giày dép, công thức chuẩn xác. | Không | Duy trì ổn định | [STR_ItemName_34_Fossil.msbt.json](file:///Volumes/My%20Data/Development/Games/AnimalCrossing_VietHoa/translated/String_USen/Item/STR_ItemName_34_Fossil.msbt.json) | 2026-10-25 |
| **Mail_USen** (261 files thư từ) | in progress — audit chất lượng dịch | Đã sửa thư sinh nhật K.K., bổ sung nguồn gốc và biên tập chuẩn hóa 6 thư HHA/NPC; Milestone 3 chuẩn hóa 6 thư của Label (`MAIL_SNpc_hgc`: 101-106) sang "vé tiệm may" và đơn vị "Bells". | Tiếp tục rà soát các nhóm thư còn lại. | Tiếp tục audit theo nhóm người gửi và mạch thư. | [Bản ghi audit](../work-items/active/translation-quality-audit-2026-10-25.md) | 2026-10-26 |
| **System_USen & TalkSys_USen** (Hệ thống, NookPhone) | in progress — audit chất lượng dịch | Thuật ngữ giao diện, châm ngôn dân làng (`SYS_Motto`), ứng dụng NookPhone; đã sửa câu calque châm ngôn mus17 ("makes no difference to love" -> "đích thực vượt mọi khoảng cách"), 81 nhãn bắt côn trùng, 18 câu bắt cá, 40 câu sinh vật biển, 16 trạng thái cửa, 6 Amiibo/Menu. | Còn phải rà toàn bộ TalkSys và các archive khác; build báo 173/2.001 chuỗi khác nguồn. | Tiếp tục audit theo chuỗi nguồn và tag; xem [bản ghi audit](../work-items/active/translation-quality-audit-2026-10-25.md). | [commit b82f91d1](https://github.com/hieutran0413/AnimalCrossing_VietHoa/commit/b82f91d1) | 2026-10-26 |
| **ResourceSizeTable (RSTC)** | accepted | Bảng cấp phát bộ nhớ RomFS được cập nhật tự động bằng `tools/patch_rstc.py` ngay sau mỗi lần build (TalkNNpc buffer: 15,841,280 bytes; Mail buffer: 1,211,392 bytes; TalkObj buffer: 389,888 bytes). | Không | Đảm bảo kích thước buffer luôn >= kích thước giải nén thực tế | [ResourceSizeTable.srsizetable](file:///Volumes/My%20Data/Development/Games/AnimalCrossing/01006F8002326000_build/extract/v2228224/RomFS/System/Resource/ResourceSizeTable.srsizetable) | 2026-10-26 |
| **iPhone Deployment** | accepted | Tự động đồng bộ các gói `.sarc.zs` và RSTC qua `xcrun devicectl` vào thiết bị iOS mục tiêu. Đã triển khai thành công 11/11 archive mới nhất chứa cả 3 milestone (363 chuỗi đã hiệu đính). | Không | Đã cập nhật bản mod mới nhất | Thiết bị: iPhone 14 Pro Max (`00008120-00111CEE22A0C01E`) | 2026-10-26 |

## Overall

| Vực phụ trách | Trạng thái hiện tại | Chi tiết / Căn cứ |
| --- | --- | --- |
| Quy chuẩn xưng hô (Personas) | in progress — cần rà theo ngữ cảnh | Ma trận persona và lệnh cấm thay đại từ hàng loạt được ghi trong `AGENTS.md` và [hợp đồng phong cách](../design/TRANSLATION_STYLE_CONTRACT.md); audit đang rà lại lời thoại theo câu trước/sau và quan hệ nhân vật. |
| Toàn vẹn thẻ Game (Tags) | verified per edited entry only | Tag đã được so khớp theo đúng thứ tự với `raw/` cho các nhãn đã biên tập trong milestone này. Chưa có bằng chứng xác nhận 100% toàn game. |
| Triển khai thiết bị (iPhone) | accepted | Đồng bộ hoàn tất, game khởi chạy mượt mà không crash. |


## Tool kiểm soát hiệu đính — 2026-10-26

- Thêm `tools/translation_review.py`: scan ứng viên, xuất packet nguồn/ngữ cảnh/hợp đồng, validate, apply nhãn đã duyệt và coverage theo hash. Đếm hiện tại: 3.086 file / 120.498 chuỗi; sổ bằng chứng mới chưa nhập các lần duyệt trước.
- `tools/build_archive.py` chặn tag sai với nguồn vanilla đích, JSON hỏng, nhãn trùng/lạ; đọc ngược MSBT/SARC/Zstd trước khi thay output.
- Quy trình: [TRANSLATION_WORKFLOW.md](../operations/TRANSLATION_WORKFLOW.md). 14 kiểm thử fixture qua ở Python thường và `-O`; đã chạy prepare, scan và coverage trên dữ liệu hiện tại. Chưa chạy build thực / deploy iPhone cho milestone chỉ sửa tool này.


## Audit hợp đồng phong cách — 2026-10-26

- [Hợp đồng v1.1](../design/TRANSLATION_STYLE_CONTRACT.md): sửa phạm vi độc thoại/người nghe, ví dụ thành ngữ, yêu cầu nguồn đúng vùng và tiêu chí nghiệm thu. Giữ quyết định xưng hô đã chốt; mapping NPC mơ hồ phải xác minh theo nhãn.
- Đã đối chiếu nguồn cục bộ `doc/SP_doc_Amiibo` (Wilbur), `dod/SP_dod_Amiibo` (Orville), tool build và quy trình hiện tại. Đã rà diff và liên kết tài liệu. Đây là milestone tài liệu; chưa chứng nhận chất lượng toàn game hoặc kiểm thiết bị.
- Hợp đồng đổi hash: packet/bằng chứng gắn phiên bản cũ cần đối chiếu lại trước khi áp dụng hoặc tính coverage.
