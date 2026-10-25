---
doc_type: verified-status
project: "Animal Crossing New Horizons Vietnamese Localization"
status: active
last_updated: 2026-10-25
update_rule: verified evidence only
---

# Feature Status & Localization Progress

Bảng theo dõi tiến độ Việt hóa 100% toàn bộ game Animal Crossing: New Horizons (ACNH).

## At a glance

| Hạng mục / Archive | Trạng thái hiện tại | Đã hoàn thành & Hoạt động tốt | Điểm cần rà soát thêm | Hành động kế tiếp | Bằng chứng / File chi tiết | Ngày kiểm tra |
| --- | --- | --- | --- | --- | --- | --- |
| **Tutorials_USen** (Màn mở đầu, Sân bay, Chọn đảo) | accepted | Khôi phục 100% xưng hô Timmy & Tommy (`em / tụi em – mình`). 0 lỗi "cháu". Lời mời bắt đầu chuẩn "chúng mình". | Duy trì kiểm thử không hồi quy | Khóa cứng quy chuẩn trong audit scanner | [commit 3bf54bd6](https://github.com/hieutran0413/AnimalCrossing_VietHoa/commit/3bf54bd6) | 2026-10-25 |
| **TalkSNpc_USen** (74 NPC đặc biệt, 66 thư mục) | accepted | Chuẩn hóa xưng hô: Timmy/Tommy (`rcm`/`rct`), Tom Nook (`rco`), Isabelle (`sza`), Orville/Wilbur (`dod`), K.K. Slider (`tkk`), Leif (`slo`), Redd (`fox`), Wardell (`man`/`wrl`). Xóa sạch `anh cậu`, `người bạn của tôi`. | Rà soát các câu tiếng lóng NPC du mục hiếm gặp | Chạy quét đối chiếu câu gốc tiếng Anh đa ngữ cảnh | [commit 3bf54bd6](https://github.com/hieutran0413/AnimalCrossing_VietHoa/commit/3bf54bd6) | 2026-10-25 |
| **TalkNNpc_USen** (417 dân làng, 8 nhóm tính cách) | accepted | Xóa sạch `nhóc cậu` ở G4_An (Sisterly), xóa calque thành ngữ bóng chày, dưa chuột, sô-cô-la, mùa thu. Khớp 100% thẻ tag trong các file Conv. | Rà soát thêm các câu đối thoại ngẫu nhiên trong nhà/ngoài trời | Chạy kiểm tra ngữ cảnh trượt 3 câu | [commit 3bf54bd6](https://github.com/hieutran0413/AnimalCrossing_VietHoa/commit/3bf54bd6) | 2026-10-25 |
| **String_USen** (5.506 vật phẩm, DIY, Menu) | accepted | Tên hóa thạch chuẩn (sọ, thân, đuôi ankylosaurus; loại bỏ mắt cá chân). Tên giày dép, công thức chuẩn xác. | Đối chiếu thêm tên sinh vật biển sâu | Giữ ổn định bộ thuật ngữ DIY/Vật phẩm | [STR_ItemName_34_Fossil.msbt.json](file:///Volumes/My%20Data/Development/Games/AnimalCrossing_VietHoa/translated/String_USen/Item/STR_ItemName_34_Fossil.msbt.json) | 2026-10-25 |
| **Mail_USen** (261 files thư từ) | accepted | Chuẩn hóa xưng hô trong thư gửi người chơi, thư mẹ, ngân hàng Nook Bank. | Rà soát xưng hô thư của dân làng khó tính (B3_Ko) | Kiểm tra định dạng ngày tháng trong thư | [Mail_USen/](file:///Volumes/My%20Data/Development/Games/AnimalCrossing_VietHoa/translated/Mail_USen/) | 2026-10-25 |
| **System_USen & TalkSys_USen** (Hệ thống, NookPhone) | accepted | Thuật ngữ giao diện, ứng dụng NookPhone, bản đồ, cài đặt game chuẩn tự nhiên. | Không | Tiếp tục đóng gói kèm các archive khác | [System_USen/](file:///Volumes/My%20Data/Development/Games/AnimalCrossing_VietHoa/translated/System_USen/) | 2026-10-25 |
| **ResourceSizeTable (RSTC)** | accepted | Bảng cấp phát bộ nhớ RomFS được cập nhật tự động bằng `tools/patch_rstc.py` ngay sau mỗi lần build. | Không | Đảm bảo kích thước buffer luôn >= kích thước giải nén thực tế | [ResourceSizeTable.srsizetable](file:///Volumes/My%20Data/Development/Games/AnimalCrossing/01006F8002326000_build/extract/v2228224/RomFS/System/Resource/ResourceSizeTable.srsizetable) | 2026-10-25 |
| **iPhone Deployment** | accepted | Tự động đồng bộ các gói `.sarc.zs` và RSTC qua `xcrun devicectl` vào thiết bị iOS mục tiêu. | Không | Triển khai ngay sau mỗi milestone kiểm toán | Thiết bị: iPhone 14 Pro Max (`00008120-00111CEE22A0C01E`) | 2026-10-25 |

## Overall

| Vực phụ trách | Trạng thái hiện tại | Chi tiết / Căn cứ |
| --- | --- | --- |
| Quy chuẩn xưng hô (Personas) | accepted | Đã khóa cứng ma trận nhân vật trong `AGENTS.md`. Cấm tuyệt đối regex tìm-thay thế hàng loạt. |
| Toàn vẹn thẻ Game (Tags) | accepted | 100% không sót một thẻ tag lỗi, không lệch thẻ so với chuỗi gốc tiếng Anh. |
| Triển khai thiết bị (iPhone) | accepted | Đồng bộ hoàn tất, game khởi chạy mượt mà không crash. |
