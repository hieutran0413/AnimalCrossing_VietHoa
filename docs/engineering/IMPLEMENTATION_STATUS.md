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
| **Tutorials_USen** (Màn mở đầu, Sân bay, Chọn đảo) | accepted | Khôi phục 100% xưng hô Timmy & Tommy (`em / tụi em – mình`). 0 lỗi "cháu". Lời mời bắt đầu chuẩn "chúng mình". | Đã khóa cứng, cấm regex hàng loạt | Giữ nguyên trạng | [commit 3bf54bd6](https://github.com/hieutran0413/AnimalCrossing_VietHoa/commit/3bf54bd6) | 2026-10-25 |
| **TalkSNpc_USen** (74 NPC đặc biệt, 66 thư mục) | accepted | Xóa sạch `anh cậu`, `người bạn của tôi`. Chuẩn hóa xưng hô: Timmy/Tommy (`rcm`/`rct`), Tom Nook (`rco`), Isabelle (`sza`), Orville/Wilbur (`dod`), K.K. Slider (`tkk`), Leif (`slo`), Redd (`fox`), Wardell (`man`/`wrl`), Kicks (`skk`). | Không | Duy trì ổn định | [commit b82f91d1](https://github.com/hieutran0413/AnimalCrossing_VietHoa/commit/b82f91d1) | 2026-10-25 |
| **TalkNNpc_USen** (417 dân làng, 8 nhóm tính cách) | accepted | Xóa sạch `nhóc cậu` ở G4_An (Sisterly), xóa calque thành ngữ bóng chày, dưa chuột, sô-cô-la, mùa thu. Sửa lỗi "NGƯỜI KHÁC" thành "khác". Khớp 100% thẻ tag trong các file Conv. | Không | Duy trì ổn định | [commit b82f91d1](https://github.com/hieutran0413/AnimalCrossing_VietHoa/commit/b82f91d1) | 2026-10-25 |
| **TalkObj_USen & TalkFtr_USen** (Thiết bị, Đồ đạc) | accepted | Sửa toàn bộ lỗi dịch máy tại thiết bị Amiibo, máy điện thoại khách sạn, ki-ốt thiết kế, bàn chế tạo DIY và máy chơi game. | Không | Duy trì ổn định | [commit b82f91d1](https://github.com/hieutran0413/AnimalCrossing_VietHoa/commit/b82f91d1) | 2026-10-25 |
| **String_USen** (5.506 vật phẩm, DIY, Menu) | accepted | Tên hóa thạch chuẩn (sọ, thân, đuôi ankylosaurus; loại bỏ mắt cá chân). Tên giày dép, công thức chuẩn xác. | Không | Duy trì ổn định | [STR_ItemName_34_Fossil.msbt.json](file:///Volumes/My%20Data/Development/Games/AnimalCrossing_VietHoa/translated/String_USen/Item/STR_ItemName_34_Fossil.msbt.json) | 2026-10-25 |
| **Mail_USen** (261 files thư từ) | accepted | Chuẩn hóa xưng hô trong thư gửi người chơi, thư mẹ, ngân hàng Nook Bank. | Không | Duy trì ổn định | [Mail_USen/](file:///Volumes/My%20Data/Development/Games/AnimalCrossing_VietHoa/translated/Mail_USen/) | 2026-10-25 |
| **System_USen & TalkSys_USen** (Hệ thống, NookPhone) | accepted | Thuật ngữ giao diện, châm ngôn dân làng (`SYS_Motto`), ứng dụng NookPhone chuẩn tự nhiên. | Không | Duy trì ổn định | [commit b82f91d1](https://github.com/hieutran0413/AnimalCrossing_VietHoa/commit/b82f91d1) | 2026-10-25 |
| **ResourceSizeTable (RSTC)** | accepted | Bảng cấp phát bộ nhớ RomFS được cập nhật tự động bằng `tools/patch_rstc.py` ngay sau mỗi lần build. | Không | Đảm bảo kích thước buffer luôn >= kích thước giải nén thực tế | [ResourceSizeTable.srsizetable](file:///Volumes/My%20Data/Development/Games/AnimalCrossing/01006F8002326000_build/extract/v2228224/RomFS/System/Resource/ResourceSizeTable.srsizetable) | 2026-10-25 |
| **iPhone Deployment** | accepted | Tự động đồng bộ các gói `.sarc.zs` và RSTC qua `xcrun devicectl` vào thiết bị iOS mục tiêu. | Không | Đã cập nhật bản mod mới nhất | Thiết bị: iPhone 14 Pro Max (`00008120-00111CEE22A0C01E`) | 2026-10-25 |

## Overall

| Vực phụ trách | Trạng thái hiện tại | Chi tiết / Căn cứ |
| --- | --- | --- |
| Quy chuẩn xưng hô (Personas) | accepted | Đã khóa cứng ma trận nhân vật trong `AGENTS.md`. Cấm tuyệt đối regex tìm-thay thế hàng loạt. |
| Toàn vẹn thẻ Game (Tags) | accepted | 100% không sót một thẻ tag lỗi, không lệch thẻ so với chuỗi gốc tiếng Anh. |
| Triển khai thiết bị (iPhone) | accepted | Đồng bộ hoàn tất, game khởi chạy mượt mà không crash. |
