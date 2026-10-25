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
| **TalkSNpc_USen** (74 NPC đặc biệt, 66 thư mục) | in progress — audit chất lượng dịch | Đã sửa các câu Isabelle thông báo Toy Day, tin nâng cấp Nook's Cranny, Harriet/Harv, và lời bình Blathers về cá, ve sầu, Triceratops; chi tiết ở [bản ghi audit](../work-items/active/translation-quality-audit-2026-10-25.md). | Chưa rà hết 74 NPC; còn lỗi dịch máy, ngữ cảnh và giọng nhân vật cần tìm theo mạch thoại trước/sau. | Tiếp tục rà từng cụm thoại và từng persona, kiểm tag theo nhãn. | [Bản ghi audit](../work-items/active/translation-quality-audit-2026-10-25.md) | 2026-10-25 |
| **TalkNNpc_USen** (417 dân làng, 8 nhóm tính cách) | in progress — chờ audit sâu | Trước đây đã xử lý một số calque và persona theo các commit cũ. | Chưa có bằng chứng cho thấy toàn bộ thoại đã được đối chiếu lại theo ngữ cảnh và 8 nhóm tính cách. | Rà từng nhóm, theo các chuỗi thoại liền kề; không thay đại từ hàng loạt. | `translated/TalkNNpc_USen/` | 2026-10-25 |
| **TalkObj_USen & TalkFtr_USen** (Thiết bị, Đồ đạc) | in progress — audit chất lượng dịch | Đã sửa hai câu cảm ơn dùng sai cấu trúc “bảo trợ của bạn” thành lời cảm ơn dịch vụ tự nhiên. | Chưa rà hết các đối tượng và hội thoại thiết bị. | Tiếp tục đối chiếu từng mục với nguồn và ngữ cảnh tương tác. | [Bản ghi audit](../work-items/active/translation-quality-audit-2026-10-25.md) | 2026-10-25 |
| **String_USen** (5.506 vật phẩm, DIY, Menu) | accepted | Tên hóa thạch chuẩn (sọ, thân, đuôi ankylosaurus; loại bỏ mắt cá chân). Tên giày dép, công thức chuẩn xác. | Không | Duy trì ổn định | [STR_ItemName_34_Fossil.msbt.json](file:///Volumes/My%20Data/Development/Games/AnimalCrossing_VietHoa/translated/String_USen/Item/STR_ItemName_34_Fossil.msbt.json) | 2026-10-25 |
| **Mail_USen** (261 files thư từ) | in progress — audit chất lượng dịch | Đã biên tập lại câu đùa Dodo Airlines trong thư sinh nhật K.K. Slider để giữ ý và chơi chữ của nguồn. | Chưa rà toàn bộ thư theo ngữ cảnh và giọng người gửi. | Tiếp tục audit theo nhóm người gửi và mạch thư. | [Bản ghi audit](../work-items/active/translation-quality-audit-2026-10-25.md) | 2026-10-25 |
| **System_USen & TalkSys_USen** (Hệ thống, NookPhone) | in progress — audit chất lượng dịch | Thuật ngữ giao diện, châm ngôn dân làng (`SYS_Motto`), ứng dụng NookPhone; đã biên tập 81 nhãn bắt côn trùng, 18 câu bắt cá và 40 câu sinh vật biển, 12 câu bộ sưu tập/phần thưởng và 16 trạng thái ngủ/vắng theo 8 persona trong SYS_Door và 6 câu đóng menu/Amiibo theo nguồn/ngữ cảnh (tên loài, chơi chữ, độc thoại `mình`), giữ nguyên tag từng nhãn. | Còn phải rà toàn bộ TalkSys và các archive khác; build báo 172/2.001 chuỗi khác nguồn; bộ kiểm tra cố định 74/74 ở hai lượt nhưng không chứng minh audit toàn bộ, chưa thể kết luận hoàn tất. | Tiếp tục audit theo chuỗi nguồn và tag; xem [bản ghi audit](../work-items/active/translation-quality-audit-2026-10-25.md). | [commit b82f91d1](https://github.com/hieutran0413/AnimalCrossing_VietHoa/commit/b82f91d1) | 2026-10-25 |
| **ResourceSizeTable (RSTC)** | accepted | Bảng cấp phát bộ nhớ RomFS được cập nhật tự động bằng `tools/patch_rstc.py` ngay sau mỗi lần build. | Không | Đảm bảo kích thước buffer luôn >= kích thước giải nén thực tế | [ResourceSizeTable.srsizetable](file:///Volumes/My%20Data/Development/Games/AnimalCrossing/01006F8002326000_build/extract/v2228224/RomFS/System/Resource/ResourceSizeTable.srsizetable) | 2026-10-25 |
| **iPhone Deployment** | accepted | Tự động đồng bộ các gói `.sarc.zs` và RSTC qua `xcrun devicectl` vào thiết bị iOS mục tiêu. | Không | Đã cập nhật bản mod mới nhất | Thiết bị: iPhone 14 Pro Max (`00008120-00111CEE22A0C01E`) | 2026-10-25 |

## Overall

| Vực phụ trách | Trạng thái hiện tại | Chi tiết / Căn cứ |
| --- | --- | --- |
| Quy chuẩn xưng hô (Personas) | in progress — cần rà theo ngữ cảnh | Ma trận persona và lệnh cấm thay đại từ hàng loạt được ghi trong `AGENTS.md` và [hợp đồng phong cách](../design/TRANSLATION_STYLE_CONTRACT.md); audit đang rà lại lời thoại theo câu trước/sau và quan hệ nhân vật. |
| Toàn vẹn thẻ Game (Tags) | verified per edited entry only | Tag đã được so khớp theo đúng thứ tự với `raw/` cho các nhãn đã biên tập trong milestone này. Chưa có bằng chứng xác nhận 100% toàn game. |
| Triển khai thiết bị (iPhone) | accepted | Đồng bộ hoàn tất, game khởi chạy mượt mà không crash. |
