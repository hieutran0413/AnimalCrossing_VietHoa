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
| **TalkSNpc_USen** (74 NPC đặc biệt, 66 thư mục) | in progress — audit chất lượng dịch | Đã hoàn thành Milestone 1-4, khắc phục 5 lỗi audit P1/P2 (Label `SP_hgc:010`, Blathers `SP_owl:DiveFish_07303`, Kapp'n `SP_kpp:101`, Isabelle `SP_sza:021`, K.K. Slider `SP_tkk:001`). 100% tag đối chiếu raw. | Tiếp tục rà soát các NPC đặc biệt còn lại. | Tiếp tục rà từng cụm thoại và từng persona, kiểm tag theo nhãn. | [Bản ghi audit](../work-items/active/translation-quality-audit-2026-10-25.md) | 2026-10-26 |
| **TalkNNpc_USen** (417 dân làng, 8 nhóm tính cách) | in progress — audit chất lượng dịch | Đã hoàn thành Milestone 1-4, khắc phục 6 lỗi audit P2 (Snooty `OT_FreeB:033`, Lazy `BO_Select:010`, Leap Birthday `OT_GEvent:016`, Smug `ZK_FreeA:309`, 7 nhãn Sisterly loại bỏ "cưng"). 100% tag đối chiếu raw. | Tiếp tục rà từng nhóm theo ngữ cảnh liền kề; tuyệt đối không thay thế đại từ hàng loạt. | Rà từng nhóm, theo các chuỗi thoại liền kề; không thay đại từ hàng loạt. | [Bản ghi audit](../work-items/active/translation-quality-audit-2026-10-25.md) | 2026-10-26 |
| **TalkObj_USen & TalkFtr_USen** (Thiết bị, Đồ đạc) | in progress — audit chất lượng dịch | Đã sửa hai câu cảm ơn dùng sai cấu trúc “bảo trợ của bạn”; trong Milestone 3 sửa tiếp lỗi "unpack" ở điện thoại quán cà phê Brewster và máy Amiibo thiết kế nhà. | Tiếp tục rà soát các đối tượng và hội thoại thiết bị còn lại. | Tiếp tục đối chiếu từng mục với nguồn và ngữ cảnh tương tác. | [Bản ghi audit](../work-items/active/translation-quality-audit-2026-10-25.md) | 2026-10-26 |
| **String_USen** (5.506 vật phẩm, DIY, Menu) | accepted | Tên hóa thạch chuẩn (sọ, thân, đuôi ankylosaurus; loại bỏ mắt cá chân). Tên giày dép, công thức chuẩn xác. | Không | Duy trì ổn định | [STR_ItemName_34_Fossil.msbt.json](file:///Volumes/My%20Data/Development/Games/AnimalCrossing_VietHoa/translated/String_USen/Item/STR_ItemName_34_Fossil.msbt.json) | 2026-10-25 |
| **Mail_USen** (261 files thư từ) | in progress — audit chất lượng dịch | Đã hoàn thành Milestone 7: sửa lời mở đầu thư Cranky (`MAIL_KO_*`) sang "Gửi nhóc {Name}", Smug (`MAIL_ZK_*`) sang "Gửi người bạn / bạn hiền", cảm thán Cranky (`MAIL_RND_MsgC_KO`) từ thô tục sang "Rõ khổ / Bực cả mình", chuẩn hóa bánh pie; đã build archive mới. | Tiếp tục rà soát các nhóm thư còn lại. | Tiếp tục audit theo nhóm người gửi và mạch thư. | [Bản ghi audit](../work-items/active/translation-quality-audit-2026-10-25.md) | 2026-10-26 |
| **System_USen & TalkSys_USen** (Hệ thống, NookPhone) | in progress — audit chất lượng dịch | Thuật ngữ giao diện, châm ngôn dân làng (`SYS_Motto`), ứng dụng NookPhone; trong Milestone 4 sửa bia đá Rosetta Ai Cập chữ Demotic `SYS_Museum_Art`. | Còn phải rà toàn bộ TalkSys và các archive khác. | Tiếp tục audit theo chuỗi nguồn và tag; xem [bản ghi audit](../work-items/active/translation-quality-audit-2026-10-25.md). | [Bản ghi audit](../work-items/active/translation-quality-audit-2026-10-25.md) | 2026-10-26 |
| **ResourceSizeTable (RSTC)** | accepted | Bảng cấp phát bộ nhớ RomFS được cập nhật tự động bằng `tools/patch_rstc.py` ngay sau mỗi lần build (TalkNNpc buffer: 15,841,280 bytes; Mail buffer: 1,211,392 bytes; TalkObj buffer: 389,888 bytes). | Không | Đảm bảo kích thước buffer luôn >= kích thước giải nén thực tế | [ResourceSizeTable.srsizetable](file:///Volumes/My%20Data/Development/Games/AnimalCrossing/01006F8002326000_build/extract/v2228224/RomFS/System/Resource/ResourceSizeTable.srsizetable) | 2026-10-26 |
| **iPhone Deployment** | accepted | Tự động đồng bộ các gói `.sarc.zs` và RSTC qua `xcrun devicectl` vào thiết bị iOS mục tiêu. Đã triển khai thành công 11/11 archive mới nhất chứa cả 3 milestone (363 chuỗi đã hiệu đính). | Không | Đã cập nhật bản mod mới nhất | Thiết bị: iPhone 14 Pro Max (`00008120-00111CEE22A0C01E`) | 2026-10-26 |

## Overall

| Vực phụ trách | Trạng thái hiện tại | Chi tiết / Căn cứ |
| --- | --- | --- |
| Quy chuẩn xưng hô (Personas) | in progress — cần rà theo ngữ cảnh | Ma trận persona và lệnh cấm thay đại từ hàng loạt được ghi trong `AGENTS.md` và [hợp đồng phong cách](../design/TRANSLATION_STYLE_CONTRACT.md); audit đang rà lại lời thoại theo câu trước/sau và quan hệ nhân vật. |
| Toàn vẹn thẻ Game (Tags) | verified per edited entry only | Tag đã được so khớp theo đúng thứ tự với `raw/` cho các nhãn đã biên tập trong milestone này. Chưa có bằng chứng xác nhận 100% toàn game. |
| Triển khai thiết bị (iPhone) | accepted | Đồng bộ hoàn tất, game khởi chạy mượt mà không crash. |


## Tool kiểm soát hiệu đính & Tiến độ Sổ duyệt — 2026-10-26

- `tools/translation_review.py`: scan ứng viên, xuất packet nguồn/ngữ cảnh/hợp đồng, validate, apply nhãn đã duyệt và coverage theo hash. Đếm hiện tại: 3.086 file / 120.498 chuỗi; sổ duyệt `docs/quality/translation_review_ledger.json` đạt **78 nhãn context_reviewed** (16 nhãn từ Audit remediation + 37 nhãn từ Milestone 7 + 25 nhãn từ Milestone 8) khớp 100% contract SHA-256 (`3846cc6c...`) và tag raw/.
- `tools/build_archive.py`: Chặn tag sai với nguồn vanilla đích, JSON hỏng, nhãn trùng/lạ; đọc ngược MSBT/SARC/Zstd trước khi thay output.
- Quy trình: [TRANSLATION_WORKFLOW.md](../operations/TRANSLATION_WORKFLOW.md). 14 kiểm thử fixture qua ở Python thường và `-O`. 74/74 tiêu chí QA audit đạt 100%.

## Milestone 8: Rà soát & Hiệu đính MT Calques, Interjections & Persona — 2026-10-26

- **Phạm vi xử lý:** 25 nhãn thuộc 16 files (`TalkSNpc_USen`, `TalkNNpc_USen`).
- **Nội dung hiệu đính:**
  - Chữa dứt điểm chuỗi thảm họa máy dịch cảm thán "Why, ..." bị dịch thành "Tại sao vậy, xin chào" / "Tại sao, chào buổi tối": Label (`SP_hgc:001`), Phineas (`SP_CafeAmiibo_fsl:001_01`), Snooty (`OT_Spot_WherearenAmiibo:203`, `OT_HotelGuest:001_02`, `OT_React_FirstV_Stranger:001_01, 001_02, 002_01`, `OT_React_First_Stranger:002_01, 101, 502_03`, `OT_Greet_Field1:004`), Cranky (`KO_Dream_Room:001_02`, `KO_React_First_Stranger:302_01, 312`, `KO_Select_Present:401`).
  - Sửa lỗi thành ngữ "cleaner" lau kính bị dịch thành "người dọn dẹp": Cranky (`KO_FreeA_AlwaysA:033_04`).
  - Sửa lỗi "some joker... talks me into movin' in... huckster up and moved away" dịch thành "một trò đùa... đứng dậy và chuyển đi... chàng trai chỉ có thể hy vọng": Cranky (`KO_React_First_Acquaintance:222`) và Snooty (`OT_React_First_Acquaintance:321`).
  - Vá lỗi tag legacy nghiêm trọng ở `KO_React_First_Acquaintance:301_01` (tag mở màu bị đẩy xuống cuối câu, đóng màu bị lặp) và khôi phục văn phong tự nhiên khi bác Cranky dọn tới đảo từ khu cắm trại.
  - Sửa thành ngữ "on display perks me up" dịch thành "trên màn hình mình dậy": Normal villager (`FU_FreeC_FurnitureN_Genre:041`).
  - Sửa chùm quà tặng của bác Cranky (`KO_Select_Present:401, 403, 405`): loại bỏ "chàng trai hoa mỹ" (`flowery kinda guy`), "ngôi nhà trong bụng bác" (`good home in my belly`), và nuôi thú cưng nhỏ.
  - Sửa chùm selfie và quản lý thời gian của quý cô Snooty (`OT_FreeA_AlwaysA:022_01, 022_03`, `OT_FreeA_Questions:006`): loại bỏ "tách trà của tôi" (`not my cup of tea`), "lấy ảnh của chính bạn", "thân yêu của tôi" (`my dear`), "ăn cắp ý tưởng của bạn" (`steal your idea`).
- **Build & Đóng gói:**
  - Biên dịch SARC: `TalkNNpc_USen.sarc.zs` và `TalkSNpc_USen.sarc.zs` thành công.
  - Chạy `tools/patch_rstc.py`: Cập nhật ResourceSizeTable ở cả 3 thư mục build, clean RomFS, và Payload DmIOS.app.
  - Codesign Apple Developer và xác thực hợp lệ trên `ac_install/Payload/DmIOS.app`.


## Audit hợp đồng phong cách — 2026-10-26

- [Hợp đồng v1.1](../design/TRANSLATION_STYLE_CONTRACT.md): sửa phạm vi độc thoại/người nghe, ví dụ thành ngữ, yêu cầu nguồn đúng vùng và tiêu chí nghiệm thu. Giữ quyết định xưng hô đã chốt; mapping NPC mơ hồ phải xác minh theo nhãn.
- Đã đối chiếu nguồn cục bộ `doc/SP_doc_Amiibo` (Wilbur), `dod/SP_dod_Amiibo` (Orville), tool build và quy trình hiện tại. Đã rà diff và liên kết tài liệu. Đây là milestone tài liệu; chưa chứng nhận chất lượng toàn game hoặc kiểm thiết bị.
- Hợp đồng đổi hash: packet/bằng chứng gắn phiên bản cũ cần đối chiếu lại trước khi áp dụng hoặc tính coverage.
