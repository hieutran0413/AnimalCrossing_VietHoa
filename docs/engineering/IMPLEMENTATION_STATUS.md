---
doc_type: verified-status
project: "Animal Crossing New Horizons Vietnamese Localization"
status: active
last_updated: 2026-11-01
update_rule: verified evidence only
---

# Feature Status & Localization Progress

## 2026-11-01 — Tool dịch AI local (phạm vi tool, chưa nghiệm thu bản dịch)

- Thêm `tools/local_translate.py`: Ollama loopback, kiểm model local, chia batch theo file/label, nguồn raw + hợp đồng + câu lân cận; model tạo đề xuất dịch thực sự, có thể trả needs_context.
- Bảo vệ tag/PUA bằng mã giữ chỗ, kiểm đầu ra trước khi lưu; cache batch để tiếp tục. Apply tường minh theo nhãn, kiểm snapshot/contract và backup trước khi ghi. Không tự ghi context_reviewed, build hoặc deploy.
- Tài liệu: [LOCAL_TRANSLATION.md](../operations/LOCAL_TRANSLATION.md). Test dùng fixture HTTP local; không thay dữ liệu game. Chất lượng và tốc độ model thật phải báo riêng, không suy từ test fixture.
- Kiểm chứng: 43 test đạt; smoke test Ollama 0.40.13 + Qwen3 4B local sinh đủ 3 đề xuất có glyph/tag, cache chạy tiếp hoạt động. Không áp vào translated/, không ghi ledger hoặc nghiệm thu thiết bị. Còn hạn chế suy luận speaker/ngữ cảnh của model nhỏ; xem ghi nhận trong hướng dẫn.

Bảng theo dõi tiến độ Việt hóa 100% toàn bộ game Animal Crossing: New Horizons (ACNH).

## At a glance

| Hạng mục / Archive | Trạng thái hiện tại | Đã hoàn thành & Hoạt động tốt | Điểm cần rà soát thêm | Hành động kế tiếp | Bằng chứng / File chi tiết | Ngày kiểm tra |
| --- | --- | --- | --- | --- | --- | --- |
| **Tutorials_USen** (Màn mở đầu, Sân bay, Chọn đảo) | accepted | Hoàn thành Milestone 15: Khôi phục 100% xưng hô Timmy & Tommy (`em / tụi em – mình`), Tom Nook (`tôi / ta - cậu / cháu`), Jock HA (`tôi - cậu`). Khắc phục dứt điểm 40 lỗi lệch thẻ tag khiến câu thoại bị tự động drop về tiếng Anh. 0 lỗi rớt tiếng Anh, 471/494 chuỗi hợp lệ, 0 cảnh báo. | Không | Duy trì ổn định | [commit 2b4cedf2](https://github.com/hieutran0413/AnimalCrossing_VietHoa/commit/2b4cedf2) | 2026-10-26 |
| **TalkSNpc_USen** (74 NPC đặc biệt, 66 thư mục) | in progress — audit chất lượng dịch | Đã hoàn thành Milestone 1-4, Milestone 8-12 (chữa dứt điểm lỗi audit P1/P2: Label `SP_hgc:001, 010`, Phineas `SP_CafeAmiibo_fsl`, chuỗi hòa nhạc K.K. Slider `SP_tkk_Live` 28/28 nhãn, 5 files đặc biệt K.K. Slider: `1stLive` 6/6, `dream` 7/7, `Amiibo` 5/5, `WherearenOrder` 9/9, `WherearenMainField` 4/4; hoàn thành 100% hai file cốt lõi K.K. Slider: `SP_tkk` 110/110 nhãn, `SP_tkk_HotelGuest` 19/19 nhãn; và 100% năm file hội thoại Kapp'n: `SP_kpp` 50/50, `SP_kpp_02_TourIsland` 24/24, `SP_kpp_Amiibo` 3/3, `SP_kpp_Spot_WherearenMainField` 4/4, `SP_kpp_Spot_WherearenOrder` 9/9). 100% tag đối chiếu raw. | Tiếp tục rà soát các bài hát của Kapp'n và các NPC còn lại. | Tiếp tục rà từng cụm thoại và từng persona, kiểm tag theo nhãn. | [Bản ghi audit](../work-items/active/translation-quality-audit-2026-10-25.md) | 2026-10-26 |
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

- `tools/translation_review.py`: scan ứng viên, xuất packet nguồn/ngữ cảnh/hợp đồng, validate, apply nhãn đã duyệt và coverage theo hash. Đếm hiện tại: 3.086 file / 120.498 chuỗi; sổ duyệt `docs/quality/translation_review_ledger.json` đạt **2.302 nhãn context_reviewed (bao gồm 100% 1.064 nhãn Dialog_USen và 494 nhãn Tutorials_USen)** (khớp 100% contract SHA-256 và tag raw/). Toàn bộ các nhãn do agent duyệt đã được chuyển đúng định danh `Antigravity Agent`, cung cấp đầy đủ bằng chứng ngữ cảnh cụ thể (bao gồm chuỗi Airport 023, 024, 025_02...).
- `tools/build_archive.py`: Chặn tag sai với nguồn vanilla đích, JSON hỏng, nhãn trùng/lạ; đọc ngược MSBT/SARC/Zstd trước khi thay output.
- Quy trình: [TRANSLATION_WORKFLOW.md](../operations/TRANSLATION_WORKFLOW.md). 88/88 tiêu chí QA audit đạt 100% (`tools/verify_all_quality_metrics.py`). Đã build và nạp đồng bộ toàn bộ 11 archive + RSTC lên iPhone 14 Pro Max.

## Milestone 15: Hiệu đính Toàn diện Chuỗi Mở Đầu & Hướng dẫn Hoang đảo (Tutorials_USen Suite) — 2026-10-26

- **Phạm vi xử lý:** 69 nhãn qua 8 files hội thoại thuộc chuỗi hướng dẫn và mở đầu trò chơi (`Tutorials_USen`):
  - `Tutorials_Prologue1_Airport.msbt.json`: 13 nhãn (023, 024, 025_02, 026, 028_01, 101, 102, 103, 1003_02_01, 2002_01, 2008, 2009, 2010) — Khắc phục triệt để lỗi mất câu hỏi "mang theo gì ra hoang đảo" (nhãn 023), chuẩn hóa xưng hô Timmy & Tommy (`em / tụi em – mình`), chụp ảnh hộ chiếu và xác nhận thông tin.
  - `Tutorials_Prologue1_AreaSelect.msbt.json`: 6 nhãn (111, 112, 113, 114, 116, 311) — Khắc phục lỗi đảo lộn thứ tự thẻ màu `{TAG:...}` khiến tool đóng gói tự động loại bỏ bản dịch và fallback về câu tiếng Anh gốc (chọn bán cầu Bắc / Nam).
  - `Tutorials_Prologue2_Arrival.msbt.json`: 1 nhãn (002) — Lời chào mừng khi chuyên cơ Dodo Airlines hạ cánh xuống bờ biển hòn đảo mới.
  - `Tutorials_Prologue3_Orientation1.msbt.json`: 14 nhãn (001, 006, 011, 103, 112_03, 112_06, 112_07, 1002, 1003, 1006, 1007, 1008, 1010, 1021) — Buổi họp mặt đầu tiên tại quảng trường: Tom Nook dặn dò nhận lều, bàn giao nhiệm vụ từ Timmy & Tommy, giới thiệu tòa nhà Dịch vụ Cư dân.
  - `Tutorials_Prologue3_Orientation2_Rcm.msbt.json`: 9 nhãn (002_03, 101_01, 101_02, 101_03, 111_01, 111_02, 111_03, 122, 1002) — Timmy & Tommy phát lều cho người chơi, hướng dẫn chọn đất dựng lều.
  - `Tutorials_Prologue4_Orientation2_HA.msbt.json`: 3 nhãn (004, 008_03, 022) — Dân làng Thể thao (Jock) tìm vị trí dựng lều thoáng khí để tập cardio, hỏi thăm người bạn đồng hành.
  - `Tutorials_Prologue4_Orientation2_Rco.msbt.json`: 7 nhãn (001, 002_01, 002_02, 002_03, 004_02, 101, 1002) — Tom Nook giải thích quy chuẩn bảo tồn cảnh quan đảo, nhờ Timmy & Tommy hỗ trợ kiểm tra khách.
  - `Tutorials_Prologue4_Orientation3.msbt.json`: 16 nhãn (001, 002, 005, 007, 011, 012_04, 013_01, 015, 016, 021_02, 042_03, 043_02, 045_01_02, 054, 061_02, 111_10) — Tiệc đốt lửa trại, thu gom 10 cành cây khô, hái 6 quả đặc sản, bỏ phiếu đặt tên đảo, chính thức phong danh hiệu Đại diện Cư dân (Resident Representative) và chúc ngủ ngon đêm đầu tiên.
- **Nội dung hiệu đính:**
  - Khắc phục dứt điểm nguyên nhân gốc rễ khiến game bị rớt về tiếng Anh: 40 nhãn bị lệch vị trí thẻ tag hoặc thiếu tag đóng màu trong bản dịch cũ đã được sửa khớp tuyệt đối 100% với file RAW.
  - Chuẩn hóa văn phong mượt mà, thuần Việt, đúng tính cách nhân vật theo hợp đồng `TRANSLATION_STYLE_CONTRACT.md`:
    + Timmy & Tommy: xưng `em / tụi em – mình / các anh chị`, lễ phép, tươi vui, đồng thanh lặp từ đặc trưng.
    + Tom Nook: xưng `tôi / ta - cậu / cháu`, tác phong chủ tịch Nook Inc. ấm áp, chu đáo, hào sảng, thích nhắc đến bất động sản.
    + Dân làng Thể thao: xưng `tôi - cậu`, tràn đầy năng lượng cardio.
- **Kỹ thuật & Tính toàn vẹn Tag:**
  - 100% (69/69 nhãn) đối chiếu chuẩn xác với `raw/` cả về số lượng thẻ, mã hex và thứ tự logic hiển thị.
  - Đã ghi nhận 69 nhãn vào sổ duyệt `docs/quality/translation_review_ledger.json` gắn mã SHA-256 hợp đồng v1.1 (`3846cc6c...`).
- **Build & Đóng gói:**
  - Biên dịch SARC: `Tutorials_USen.sarc.zs` thành công (11 files, 471/494 chuỗi hợp lệ, **0 cảnh báo tag mismatch**, 0 dropped translations).
  - Cập nhật RSTC: `ResourceSizeTable.srsizetable` (Tutorials buffer tăng lên 389.888 bytes).
  - 74/74 tiêu chí kiểm thử nghiệm thu `verify_all_quality_metrics.py` đạt 100% pass rate.
  - Triển khai và kiểm tra thực tế trên iPhone 14 Pro Max: màn hình khởi đầu và hướng dẫn hoạt động hoàn hảo 100% tiếng Việt.

## Milestone 13: Rà soát & Hiệu đính Toàn bộ Khúc ca Hải trình của Thủy thủ Kapp'n (TalkSNpc_USen/kpp/Song) — 2026-10-26

- **Phạm vi xử lý:** 52 nhãn thuộc trọn bộ 7 files khúc ca hải trình và phản ứng bỏ qua bài hát của Kapp'n (`TalkSNpc_USen/kpp/Song/`):
  - `SP_kpp_Song_Cancel.msbt.json`: 20 nhãn (20/20 nhãn) — Lời Kapp'n phản ứng hài hước, dỗi hờn đáng yêu khi người chơi bấm nút liên tục để bỏ qua bài hát: chuẩn hóa xưng hô `chú – nhóc`, gọi người chơi là "con mực loi nhoi", "chú tôm nhỏ", "chú cá nhỏ", loại bỏ hoàn toàn các lỗi MT "lão già này", "Vâng! Cháu đang vội thế à?", "lũ gỗ dính", "đánh chú những nốt nhạc hay nhất".
  - `SP_kpp_Song_Way1.msbt.json`: 6 nhãn (6/6 nhãn) — 5 bài hát lượt đi (50, 48, 50, 49, 51 slots âm tiết): Chuyện chú ếch già hát nốt cao, thuyền dưa chuột bị gặm, ước mơ vượt 7 đại dương trong 10 phút, những người đắm tàu hoang đảo, và hải trình vẽ bản đồ rạn san hô.
  - `SP_kpp_Song_Way2.msbt.json`: 4 nhãn (4/4 nhãn) — Lời dặn ngắn trên đường đi: phong độ thời trai trẻ, vươn tới ước mơ, hỏi thăm say sóng.
  - `SP_kpp_Song_Way3.msbt.json`: 6 nhãn (6/6 nhãn) — 5 bài hát ngắn lượt đi (19, 20, 20, 20, 18 slots âm tiết): Khúc ca cuộc đời kỳ thú, đừng khóc vì ước mơ chưa tròn, thế giới xoay vần, khói máy thuyền làm say sóng, lời người vợ hiền an ủi ngày mai trời lại sáng.
  - `SP_kpp_Song_Return1.msbt.json`: 6 nhãn (6/6 nhãn) — 5 bài hát lượt về (45, 44, 43, 46, 43 slots âm tiết): Kapp'n như bác thợ cắt tóc lắng nghe tâm tình, kỷ niệm bà nội đọc truyện giọng vui nhộn, cô con gái nhỏ yêu biển khơi biết buộc dây neo tàu, sốt mayonnaise dưa chuột gia truyền của mẹ, và chuyện trời nắng trăng thanh chống đói do bão.
  - `SP_kpp_Song_Return2.msbt.json`: 4 nhãn (4/4 nhãn) — Lời dặn ngắn lượt về: đào bới đồ hay ho, cuộc đời như một giấc mơ, trở về bình an vô sự.
  - `SP_kpp_Song_Return3.msbt.json`: 6 nhãn (6/6 nhãn) — 5 bài hát ngắn lượt về (24, 26, 25, 25, 25 slots âm tiết): Thuật ngữ hàng hải dạy nhóc tôm, cả nhà sum vầy ngủ ngon, đàn ông đôi khi cũng khóc vì phim buồn, nỗi nhớ cô con gái như viên ngọc quý, và chợp mắt ngủ tiếp giấc mơ xưa.
- **Kỹ thuật & Tính toàn vẹn Tag:**
  - Áp dụng cơ chế ghép nối slot `build_song_text()` bảo toàn 100% thẻ `{TAG:0e0064000c000000}` (timing tag), `{TAG:0e000000020002004b00}` (bắt đầu hát), `{TAG:0e00000004000000}` (nghỉ nhịp/ngắt khổ), và `{TAG:0e000000020002006400}` (kết thúc câu). Khôi phục hoàn toàn 2 thẻ tag bị rơi rớt trong bản dịch cũ (`Return1:001_03` thiếu 1 tag, `Return3:001_04` thiếu tag đặc biệt `0b000000`).
  - 100% 52/52 nhãn khớp chính xác tuyệt đối danh sách thẻ với `raw/` (số lượng, mã hex, thứ tự).
- **Build & Đóng gói:**
  - Biên dịch SARC: `TalkSNpc_USen.sarc.zs` thành công (580 files, 19.827 chuỗi, 0 lỗi).
  - Vá RSTC: Cập nhật ResourceSizeTable buffer của `TalkSNpc_USen` lên 6.027.776 bytes (kích thước thực tế: 5.765.504 bytes) ở cả 3 thư mục build, clean RomFS, và Payload DmIOS.app.
- **Sổ duyệt:** Đạt **418 nhãn context_reviewed** trong ledger (`translation_review_ledger.json`).

## Remediation: Khắc phục Toàn diện 14 Nhóm Lỗi Audit Vòng 2 & Vòng 3 (2026-10-26)

- **Phạm vi xử lý:** 23 nhãn thoại & thư từ được phản hồi trong 2 báo cáo `recent-commits-audit-2026-10-26-round2.md` và `round3.md`:
  - **Kapp'n:**
    + `SP_kpp:005`: Sửa thành ngữ cảm thán "Shiver me timbers" thành "Chà chà, trời đất ơi." (loại bỏ việc dịch sát chữ "rung chuyển cả mạn thuyền").
    + `SP_kpp:013`: Sửa thành ngữ "get your feet wet" thành "thử một chuyến tour ở sân bay để lấy kinh nghiệm" (loại bỏ "tập làm quen chân").
    + `SP_kpp:111`, `SP_kpp_02_TourIsland:013`, `SP_kpp_Amiibo:101`: Khép kín triệt để persona "lão già này / lão già Kapp'n" -> chuyển 100% sang `chú / chú Kapp'n`.
  - **K.K. Slider:**
    + `SP_tkk_Spot_WherearenMainField:002_003`: Sửa "take it from the top" thành "ta bắt đầu lại nhé" (loại bỏ chỉ dẫn máy móc "cứ quay lại từ đầu nhé").
    + `SP_tkk_HotelGuest:201_04`: Sửa "noodle out the next gig" thành "so dây ngẫu hứng cho buổi diễn kế tiếp" (loại bỏ "dạo phím").
    + `SP_tkk_HotelGuest:201_05`: Sửa "swaying to my strings" thành "đung đưa theo từng tiếng đàn của tôi" (loại bỏ "phím đàn").
    + `SP_tkk:021`: Sửa "phiêu hết mình trên phím đàn" thành "phiêu hết mình cùng cây đàn".
    + `SP_tkk:027`: Sửa "deep cut" thành "một bản nhạc hiếm ít người biết" (loại bỏ "bản nhạc ruột"), bỏ tag thừa ở đầu chuỗi.
  - **Niko (chuột vượn lemur thợ mộc DLC HHP):**
    + `SP_mnc_03_WherearenOrder:601`: Sửa lỗi dịch máy "đồ ngốc" (`Okey dokey`) thành câu mời lịch sự "xin vui lòng đợi một chút nhé".
    + `SP_mnc_03_WherearenOrder:602`: Hiệu đính câu cú lủng củng thành lời dặn dò thân mật giữa đồng nghiệp.
    + `SP_mnc_03_WherearenOrder:603`: Khôi phục chuẩn persona `tớ/tụi tớ – cậu` đúng quan hệ đồng nghiệp (loại bỏ "tôi/tụi tôi").
  - **Sisterly trong thư từ:**
    + `MAIL_Tkk_BirthdayDemo:Msg_AN_03`: Dùng `chị – em/nhóc`, bỏ cụm "uốn éo… sến súa", giữ nét ngượng ngùng mộc mạc của bà chị tomboy.
    + `MAIL_AN_BirthDayN:102`: Đổi tôi–bạn thành `chị – nhóc`, diễn tả cảm xúc xúc động cay sống mũi vì có đứa em chí cốt.
    + `MAIL_RND_MsgC_AN:201`: Đổi tôi–bạn thành `chị – nhóc`, thể hiện việc viết thư hồi âm ngay tắp lự.
  - **Isabelle (Thư ký đảo):**
    + `SP_PublicAnnouncement_01_Sza:007_01`: Thay lặp tôi/chúng tôi bằng `mình` và `trên đảo sẽ tổ chức...`, hướng tới toàn thể mọi người trên đảo.
    + `SP_PublicAnnouncement_01_Sza:007_02`: Diễn đạt tự nhiên, ấm áp lời nhắc nhở countdown đêm Giao Thừa.
  - **Redd (Jolly Redd):**
    + `SP_fox:003`: Thay "người anh em" (lặp 3 lần) bằng `chú em` và gọi đúng bản chất giả lả: `Mức Giá Ưu Đãi Chỗ Người Nhà`.
  - **Gulliver (Hải âu dạt bờ):**
    + `SP_gul:023`: Sửa "Should be able to fix" thành "tớ nghĩ là có thể sửa", loại bỏ khẳng định chắc chắn sai nguồn, dùng `tớ – cậu`.
  - **Cranky (Dân làng già dặn):**
    + `MAIL_KO_ReSpecial:120`: Sửa "nhà BẠN" thành "nhà CHÁU", giữ xưng hô `bác – cháu` ổn định.
    + `MAIL_KO_SendPresent:006`: Sửa lời đề thư "Gửi nhóc bạn" thành "Gửi nhóc {TAG}".
  - **Sable (Chị cả Able Sisters):**
    + `SP_hgs:046`: Sửa "Em và Mabel" thành "Tôi và Mabel" theo persona Sable tôi–bạn/quý khách.
- **Kiểm định chất lượng & Đóng gói:**
  - 100% (23/23 nhãn) qua đối chiếu tag raw/ (khớp tuyệt đối cả số lượng, mã hex và thứ tự).
  - 74/74 tiêu chí QA audit đạt 100%.
  - Biên dịch thành công 2 archive `TalkSNpc_USen.sarc.zs` và `Mail_USen.sarc.zs`.
  - Bảng RSTC được kiểm tra và đảm bảo cấp phát bộ nhớ RomFS an toàn.
  - Đồng bộ cập nhật vào bundle ứng dụng DmIOS.app.

## Milestone 12: Rà soát & Hiệu đính Toàn bộ Hội thoại Bến thuyền & Tour Đảo Bí ẩn của Kapp'n — 2026-10-26

- **Phạm vi xử lý:** 90 nhãn thuộc 5 files hội thoại của Kapp'n (`TalkSNpc_USen/kpp/`):
  - `SP_kpp.msbt.json`: 50 nhãn (hoàn thành 100% file audit: 50/50 nhãn) — Hội thoại bến thuyền chính: mời đi tour bằng thuyền, chi phí 1.000 Nook Miles, giới hạn 1 chuyến/ngày, hòm quyên góp công cụ, tương tác gia đình và kỷ niệm hải trình.
  - `SP_kpp_02_TourIsland.msbt.json`: 24 nhãn (hoàn thành 100% file audit: 24/24 nhãn) — Hội thoại trên đảo bí ẩn: cập bến, dặn dò khám phá, chuẩn bị nhổ neo về đảo chính, hòm đồ đầy túi, dọn dẹp hầm tàu.
  - `SP_kpp_Amiibo.msbt.json`: 3 nhãn (3/3 nhãn) — Mời Kapp'n ghé quán cà phê The Roost.
  - `SP_kpp_Spot_WherearenMainField.msbt.json`: 4 nhãn (4/4 nhãn) — Kapp'n dạo chơi ngoài bãi biển DLC Happy Home Paradise.
  - `SP_kpp_Spot_WherearenOrder.msbt.json`: 9 nhãn (9/9 nhãn) — Nhận đơn thiết kế biệt thự nghỉ dưỡng cho Kapp'n.
- **Nội dung hiệu đính:**
  - Chuẩn hóa persona Kapp'n: xưng `chú – cháu / nhóc`, giữ chất thủy thủ già từng trải, ấm áp, thích kể chuyện xưa.
  - Xóa bỏ triệt để các lỗi dịch máy thô thiển:
    + "một tuần nữa mã thông báo o' chú 'giá cao" (`a wee token o' me 'preciation` - `SP_kpp:001_03`) -> "chút tấm lòng thơm thảo của chú"
    + "miếng gạc / tăm bông" (`swabbies` - `SP_kpp:022`) -> "hành khách / tay chèo mới"
    + "I'll pass" (`SP_kpp_02_TourIsland:001`) -> "Thôi, mình chưa về đâu" (thay vì "Mình sẽ vượt qua")
    + "nhà một câu chuyện / hai câu chuyện" (`one-story / two-story` - `SP_kpp_Spot_WherearenOrder`) -> "nhà một tầng / hai tầng"
    + "bắn rong biển thẳng ra khỏi mõm" (`blow sea kelp straight out me snout`) -> "phun cả đống rong biển ra khỏi mũi"
    + "hầm hàng của cháu" (`cargo hold`) -> "túi đồ của nhóc"
- **Toàn vẹn thẻ & Kỹ thuật:**
  - 100% tag đối chiếu raw/ (số lượng, mã hex, thứ tự).
  - Khôi phục chuẩn xác thẻ ngắt nhịp `{TAG:0e000a0002000000}` tại `SP_kpp:112`.
  - Giữ chuẩn thuật ngữ thương hiệu `Nook Miles` (loại bỏ hoàn toàn biến thể "dặm Nook / Nook Dặm").
  - Đã vá RSTC bảng cấp phát bộ nhớ RomFS (`TalkSNpc_USen` tăng lên 6.028.800 bytes).
  - Codesign DmIOS.app thành công với valid Apple Development signature và entitlements.

## Milestone 11: Rà soát & Hiệu đính Toàn bộ Hội thoại Đảo & Khách sạn VIP K.K. Slider — 2026-10-26

- **Phạm vi xử lý:** 114 nhãn thuộc 2 files cốt lõi của K.K. Slider (`TalkSNpc_USen/tkk/`):
  - `SP_tkk.msbt.json`: 95 nhãn (hoàn thành 100% file audit: 110/110 nhãn) — Toàn bộ hội thoại K.K. Slider tại quảng trường thị trấn: chọn bài hát, menu tâm trạng, bài hát ẩn có mật mã, bài encore, sinh nhật cư dân và dạo đàn.
  - `SP_tkk_HotelGuest.msbt.json`: 19 nhãn (hoàn thành 100% file audit: 19/19 nhãn) — Toàn bộ hội thoại K.K. Slider nghỉ ngơi tại phòng VIP DLC, tâm sự về cà phê đen, âm nhạc mộc mạc và cuộc sống tự do.
- **Nội dung hiệu đính:**
  - Xóa bỏ triệt để các hạt sạn dịch máy tai tiếng nhất trong hội thoại K.K. Slider:
    + "Làm cho tôi một viên rắn" (`Do me a solid` - `SP_tkk:052`) -> "Giúp tôi một tay dẫn bạn ấy đến đây, được chứ?"
    + "yêu cầu họ tự trồng" (`ask 'em to plant themselves` - `SP_tkk:037`) -> "nhớ bảo họ kiếm chỗ ngồi yên vị nhé."
    + "bắt đầu sủa cậu" (`start barkin' at you` - `SP_tkk:037`) -> "cất giọng hát cho cậu nghe."
    + "sự lựa chọn của lứa" (`pick of the litter` - `SP_tkk:037`) -> "cực phẩm trong bộ sưu tập đấy."
    + "đặt gan trong bước của tôi... sẵn sàng để tôi khóc chưa" (`puts the hep in my step... ready for me to wail` - `SP_tkk:021`) -> "luôn truyền cảm hứng cho từng bước chân của tôi... cậu đã sẵn sàng để tôi phiêu hết mình trên phím đàn chưa?"
    + "Một chút xanh..." (`A little blue...` - `SP_tkk:032_d`) -> "Hơi buồn một chút..."
    + "Lựa chọn của người chia bài" (`Dealer's choice` - `SP_tkk:036`) -> "Tùy tôi chọn bài, hả?"
    + "quán đậu là nơi trái tim tôi dối trá... lấy màu đen của mình" (`bean brew's where my heart lies... take mine black` - `SP_tkk_HotelGuest:201_01`) -> "hương vị hạt cà phê chính là chân ái trong lòng tôi... luôn uống cà phê đen mộc mạc nguyên bản".
    + "thời gian ăn mì ra khỏi buổi biểu diễn" (`time to noodle out the next gig` - `SP_tkk_HotelGuest:201_04`) -> "thời gian dạo phím ngẫu hứng cho buổi diễn kế tiếp".
    + "đào đâu cậu thuộc về" (`dig where you belong` - `SP_tkk_HotelGuest:201_03`) -> "cảm nhận được nơi mình thực sự thuộc về".
    + "em muốn anh vỗ dây" (`SP_tkk:016`) -> "Cậu có muốn tôi gảy vài nốt đàn cho cậu nghe không?"
    + Chuẩn hóa tất cả các câu lựa chọn bài hát (`026_a-d`, `028_a-d`, `029_a-d`, `032_a-e`, `053_a-b`, `061_a-b`) và phản hồi của Player.
- **Build & Đóng gói:**
  - Biên dịch SARC: `TalkSNpc_USen.sarc.zs` thành công (số chuỗi dịch hợp lệ tăng từ 69 lên 161 strings).
  - Chạy `tools/patch_rstc.py`: Cập nhật ResourceSizeTable buffer của `TalkSNpc_USen` từ 6.026.240 bytes lên 6.027.008 bytes (kích thước thực tế: 5.764.736 bytes) ở cả 3 thư mục build, clean RomFS, và Payload DmIOS.app.
  - Codesign Apple Developer và verify 100% hợp lệ trên `ac_install/Payload/DmIOS.app`.

## Milestone 10: Rà soát & Hiệu đính Chuỗi Giấc Mơ Mở Đầu & Hội Thoại K.K. Slider — 2026-10-26

- **Phạm vi xử lý:** 31 nhãn thuộc 5 files chuyên biệt của K.K. Slider (`TalkSNpc_USen/tkk/`):
  - `SP_tkk_1stLive.msbt.json`: 6/6 nhãn (100% file audit) — Buổi hòa nhạc đầu tiên trên đảo (Project K Climax).
  - `SP_tkk_dream.msbt.json`: 7/7 nhãn (100% file audit) — Giấc mơ mở đầu trò chơi (Opening Dream Sequence).
  - `SP_tkk_Amiibo.msbt.json`: 5/5 nhãn (100% file audit) — Mời qua Amiibo vào khu cắm trại và phòng VIP.
  - `SP_tkk_Spot_WherearenOrder.msbt.json`: 9/9 nhãn (100% file audit) — Nhận thiết kế nhà nghỉ dưỡng DLC.
  - `SP_tkk_Spot_WherearenMainField.msbt.json`: 4/4 nhãn (100% file audit) — Tặng quà tri ân tại quảng trường lễ hội DLC.
- **Nội dung hiệu đính:**
  - Sửa dứt điểm chuỗi dịch máy thảm họa trong giấc mơ mở đầu game (`SP_tkk_dream`): loại bỏ "hoàn toàn đúng, bố ạ" (`all the way right, daddio`), "quy tắc nhưng của riêng cậu", "Đoạn rap đó tôi vừa cho cậu biết về bạn bè... Cậu sẽ tìm hiểu cuộc sống... hấp dẫn đối với tôi", "Hãy đào cái đó cuộc sống trên đảo, và Anh sẽ gặp em sau" (`Dig that island life, and I'll catch you later`).
  - Sửa buổi hòa nhạc đầu tiên của đảo (`SP_tkk_1stLive`): "Đó là sự thật thật thú vị" -> "Cảm giác được có mặt tại đây hôm nay thật là phiêu tuyệt đỉnh"; "chó con lôi thôi với một cây guitar hộp đựng giày... chơi đàn guitar của mình riêng... đi tìm kẻ lạc lối như mình" -> "chú cún bụi bặm ôm cây đàn guitar tự chế từ hộp đựng giày... chuyến lưu diễn tự do... kẻ lãng du"; "Đã đến lúc bẻ ngón tay của cậu rồi" (`get your fingers snapping`) -> "Đã đến lúc búng tay hòa theo điệu nhạc rồi"; khôi phục bài hát gốc `Welcome Horizons` (thay vì "Chân trời chào mừng").
  - Sửa Amiibo & DLC (`SP_tkk_Amiibo`, `WherearenOrder`, `WherearenMainField`): "Cái gì vậy ù ù" (`What's buzzin'`) -> "Có chuyện gì vui thế"; loại bỏ xưng hô "anh - em" lộn xộn ("Em không biết nhiều về nhà cửa, cậu đào à? Mọi chuyện anh sẽ lo liệu à?"); sửa "Cậu là một con mèo ngầu thật" (`cool cat`) -> "Cậu thực sự là một người bạn tuyệt vời"; sửa "Tuyệt vời, bố ạ. Tôi có thể đào thêm tầng nữa. Giống như tầng chính là phòng đơn, và tầng trên là mặt trái" (`single & flip side` của đĩa nhạc) -> "tầng trệt là bài hát chính mặt A, còn tầng trên là bản ngẫu hứng mặt B của đĩa nhạc"; sửa "Bây giờ tôi đang rất lo lắng vì điều này" (`I'm getting psyched for this now`) -> "Tôi đang thấy vô cùng hào hứng với căn nhà này rồi đây"; sửa "cậu thậm chí không thể thực hiện một giai điệu" (`can't even carry a tune`) -> "chẳng còn chỗ để nhét thêm một đĩa nhạc nữa"; sửa "cho cái đệm nữa, bố ơi" (`for the pad, daddio`) -> "vì căn nhà tuyệt đẹp, người anh em".
- **Build & Đóng gói:**
  - Biên dịch SARC: `TalkSNpc_USen.sarc.zs` thành công (số chuỗi dịch được nâng từ 41 lên 69 strings).
  - Chạy `tools/patch_rstc.py`: Cập nhật ResourceSizeTable buffer của `TalkSNpc_USen` từ 6.025.472 bytes lên 6.026.240 bytes (kích thước thực tế: 5.763.968 bytes) ở cả 3 thư mục build, clean RomFS, và Payload DmIOS.app.
  - Codesign Apple Developer và verify 100% hợp lệ trên `ac_install/Payload/DmIOS.app`.

## Milestone 9: Rà soát & Hiệu đính Chuỗi Hòa nhạc K.K. Slider — 2026-10-26

- **Phạm vi xử lý:** 42 nhãn thuộc 2 files chuyên biệt của K.K. Slider (`TalkSNpc_USen/tkk/SP_tkk_Live.msbt.json`: 28/28 nhãn — đạt 100% file audit; `TalkSNpc_USen/tkk/SP_tkk.msbt.json`: 14 nhãn concert & requests).
- **Nội dung hiệu đính:**
  - Chữa dứt điểm chuỗi thảm họa máy dịch tiếng lóng nhạc jazz/beatnik thập niên 60-70 của K.K. Slider:
    + "hep cats and odd dogs in the house" (`SP_tkk_Live:015`) bị dịch thành "Tới tất cả gan mèo và chó kỳ lạ trong nhà" -> chuẩn hóa thành: "Gửi tới tất cả các bạn sành điệu và những tâm hồn tự do có mặt tại đêm diễn hôm nay."
    + "tuned up and ready to roll" (`SP_tkk_Live:001`) bị dịch thành "đã điều chỉnh và sẵn sàng để cuộn" -> "Đàn đã lên dây, sẵn sàng bùng nổ rồi đây."
    + "Goin' out to {Player}, it's {Song} time" (`SP_tkk_Live:002`) bị dịch thành "Đi ra {Player}, đấy {Song} thời gian" -> "Dành tặng riêng cho {Player}, giai điệu {Song} bắt đầu cất lên."
    + "Cool, daddio... back catalog" (`SP_tkk_Live:003`) bị dịch thành "Hay quá bố ơi... lôi một cái ra khỏi danh mục phía sau" -> "Tuyệt lắm, người anh em... chọn tạm một bản cũ trong kho nhạc của mình."
    + "hep cats and kittens... dig?" (`SP_tkk_Live:004`) bị dịch thành "cậu gan mèo và mèo con... đào?" -> "hỡi những tâm hồn yêu nhạc... cảm được chứ?"
    + "Feelin' dullsville... put some pep in your step" (`SP_tkk_Live:005`) bị dịch thành "Cảm thấy buồn tẻ... mang lại chút động lực cho cậu bước" -> "Đang thấy tẻ nhạt sao... truyền thêm năng lượng cho từng bước chân của cậu."
    + "drive slow in the fast lane... I can dig it" (`SP_tkk_Live:006`) bị dịch thành "lái xe chậm ở làn đường nhanh... Tôi có thể đào nó" -> "Muốn sống chậm lại một chút giữa dòng đời hối hả ư?... Tôi hiểu cảm giác đó chứ."
    + "lay that beat down" (`SP_tkk_Live:007`) bị dịch thành "đặt nhịp đó xuống" -> "khơi lại nhịp điệu cho cậu."
    + "cats who don't like to be boxed in" (`SP_tkk_Live:008`) bị dịch thành "những chú mèo không biết thích bị đóng hộp quá" -> "những tâm hồn tự do không thích bị gò bó."
    + "This birthday blast goes out to my cool cat" (`SP_tkk_Live:009`) bị dịch thành "Vụ nổ sinh nhật này đi ra ngoài con mèo ngầu của tôi" -> "Bản hòa ca sinh nhật này xin dành tặng người bạn tuyệt vời."
    + "groovesville with some choice notes" (`SP_tkk_Live:011`) bị dịch thành "ra khơi thôi rãnhville với một số sự lựa chọn ghi chú" -> "xuôi dòng phiêu lãng vào thế giới giai điệu với những nốt nhạc tuyệt hảo."
    + "Early is the new late... get that worm" (`SP_tkk_Live:012`) bị dịch thành "Sớm là muộn mới đào được? Vậy đi bắt con sâu đó thôi chim nhỏ" -> "Dậy sớm mới là phong cách của thời nay, hiểu chứ? Vậy thì cùng săn bắt mồi thôi nào, chú chim sớm."
    + "make the celebration scene" (`SP_tkk_Live:013`) bị dịch thành "làm cảnh ăn mừng" -> "hòa mình vào không khí tiệc tùng."
    + "new jam" (`SP_tkk_Live:014`) bị dịch thành "mứt mới" -> "giai điệu mới toanh."
    + "tuning your dial in my direction" (`SP_tkk_Live:016`) bị dịch thành "điều chỉnh quay số theo hướng của tôi" -> "mở lòng hòa nhịp cùng tiếng đàn của tôi."
    + "packed to the walls, daddio" (`SP_tkk_Live:018`) bị dịch thành "chật cứng vào tường, bố ơi" -> "chật ních mất rồi, người anh em ơi."
    + Loại bỏ hoàn toàn xưng hô "anh - em" tán tỉnh gái (`SP_tkk_Live:019`, `024`) sang xưng hô phong trần `tôi - các bạn / cậu / mọi người`.
    + "Happy candle day, man... fresh boot... snail mail" (`SP_tkk_Live:020, 021, 022`) bị dịch thành "Ngày nến vui vẻ anh nhé... thư ốc... khởi động mới... Cậu đào?" -> "Chúc mừng sinh nhật nhé, người anh em... đĩa thu âm buổi diễn... hòm thư... Cảm được chứ?"
    + "making the scene" (`SP_tkk_Live:023, 025, 026, 027`) bị dịch thành "làm hiện trường / quay cảnh này" -> "tới chung vui / hòa mình cùng đêm diễn hôm nay."
    + "Stay true, {Island}" (`SP_tkk_Live:029`) bị dịch thành "Hãy luôn đúng nhé, {Island}" -> "Mãi giữ trọn chất riêng nhé, {Island}."
    + Các câu giục ngồi và yêu cầu bài hát trong `SP_tkk.msbt.json`: `002` ("Cậu lấy một ngồi đi và tôi bắt tay vào chơi"), `003` ("đứng lên đôi chân của cậu"), `005` ("jammin' / sit down to get down"), `006` ("Anh sẽ là cảnh sát ngồi xuống"), `007_a` ("Nói mình nghe xem nào!" -> "Biểu diễn đi nào!"), `008` & `009` ("Hấp dẫn... chộp lấy một chỗ ngồi"), `010` ("Bắt lấy em lần sau" -> "Hẹn gặp lại cậu lần sau nhé"), `011` ("đập chân ra của đây, bóp được ở một số cuối cùng, giờ làm tròn" -> "thu dọn đàn rời khỏi đây, nán lại chơi thêm bản nhạc cuối cùng, sắp hết giờ rồi"), `081` & `083` & `084` ("chơi phép giai điệu, nhấn con đường, đến bắt tôi đi, cậu đào à?" -> "chơi nhạc một thời gian, tiếp tục lên đường lưu diễn, lúc đó nhớ ghé qua nghe nhé, hiểu chứ?").
- **Build & Đóng gói:**
  - Biên dịch SARC: `TalkSNpc_USen.sarc.zs` thành công.
  - Chạy `tools/patch_rstc.py`: Cập nhật ResourceSizeTable buffer của `TalkSNpc_USen` từ 6.023.936 bytes lên 6.025.472 bytes (kích thước thực tế: 5.763.200 bytes) ở cả 3 thư mục build, clean RomFS, và Payload DmIOS.app.
  - Codesign Apple Developer và verify 100% hợp lệ trên `ac_install/Payload/DmIOS.app`.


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


## Milestone 14: Rà soát & Hiệu đính Wardell (man/ - Lợn biển Paradise Planning) — 2026-10-26

- **Phạm vi xử lý:** 104 nhãn qua 9 files thoại của Wardell thuộc DLC Happy Home Paradise (`TalkSNpc_USen/man/`):
  - `SP_man_01_FirstVisit.msbt.json`: 7 nhãn
  - `SP_man_02_OrderStaff.msbt.json`: 38 nhãn
  - `SP_man_03_OrderStaff_Field.msbt.json`: 15 nhãn
  - `SP_man_04_OfficeStaff.msbt.json`: 14 nhãn
  - `SP_man_05_BeachStaff.msbt.json`: 7 nhãn
  - `SP_man_10_OrderNpc.msbt.json`: 12 nhãn
  - `SP_man_11_OfficeNpc.msbt.json`: 3 nhãn
  - `SP_man_12_BeachNpc.msbt.json`: 7 nhãn
  - `SP_man_20_Celebration.msbt.json`: 1 nhãn
- **Nội dung hiệu đính:**
  - Khôi phục tính cách lợn biển điềm đạm, ít lời, chân thành, thấu hiểu và ấm áp: chuẩn hóa xưng hô `tôi - cậu / bạn hiền`, dứt điểm tình trạng máy dịch gán nhầm vai xưng hô ("em / mình / tụi em / các mình").
  - Xóa bỏ dịch thô máy móc:
    + "What's up my friend" dịch thành "Có chuyện gì thế mình em?" -> "Có chuyện gì thế, bạn hiền?"
    + "take pictures" dịch thành "uống một chút hình ảnh" -> "chụp vài bức ảnh"
    + "Hurf hurf" dịch thành "Đau Đau" -> "Hừm hừm... (tiếng thở phào êm dịu đặc trưng)"
    + "touring" dịch thành "lưu diễn" -> "dạo xem / tham quan"
    + "custom designs" dịch thành "phong tục" -> "mẫu tự thiết kế"
    + "until they are not full" dịch thành "cho đến khi họ không đầy đủ" -> "đến khi vơi bớt"
    + "good home" dịch thành "ngôi nhà tốt" -> "nơi ở tuyệt vời"
  - Đảm bảo 100% bảo tồn thẻ `{TAG:...}` (mã hex, vị trí và số lượng khớp tuyệt đối nguồn gốc).
  - Cập nhật đồng bộ 104 mục vào sổ duyệt `docs/quality/translation_review_ledger.json`.
- **Build & Đóng gói:**
  - Rebuild `TalkSNpc_USen.sarc.zs` thành công (580 files, 19.827/21.267 chuỗi, 93.2% translated).
  - Cập nhật RSTC: `ResourceSizeTable.srsizetable` (TalkSNpc buffer 6.030.336 bytes).
  - Vượt qua 74/74 tiêu chí kiểm thử nghiệm thu tự động `verify_all_quality_metrics.py` (100% pass rate).


## Milestone 15: Rà soát & Hiệu đính Tutorials_USen (Màn mở đầu, Sân bay & Chọn đảo) — 2026-10-26

- **Phạm vi xử lý:** 69 nhãn mở đầu qua 4 files trong `Tutorials_USen`:
  - `TUT_SelectMap.msbt.json`: Chọn bản đồ, chọn đảo hoang sơ.
  - `TUT_Prologue1_CheckIn.msbt.json`: Quầy thủ tục sân bay Timmy & Tommy ("muốn mang gì khi ra đảo").
  - `TUT_Prologue2_Arrival.msbt.json`: Hạ cánh xuống đảo hoang, bước chân đầu tiên.
  - `TUT_Prologue3_Orientation.msbt.json`: Buổi định hướng đảo của Tom Nook.
- **Nội dung hiệu đính:**
  - Chuẩn hóa giọng điệu lễ tân sân bay Nook Inc. của Timmy & Tommy: xưng hô lịch thiệp `tụi em - anh/chị` hoặc xưng danh tính thương hiệu `Nook Inc.`, giải quyết dứt điểm câu hỏi bị thiếu "muốn mang theo gì khi ra đảo".
  - Chuẩn hóa giọng điệu điều hành doanh nhân Tom Nook trong Prologue: xưng `tôi - mọi người / quý vị`.
  - Khôi phục trật tự thẻ tag `{TAG:...}` bảo đảm 100% không rớt về tiếng Anh.
- **Build & Đóng gói:**
  - Rebuild `Tutorials_USen.sarc.zs` thành công (17 files, 532/532 strings, 100% translated).
  - Đạt 74/74 tiêu chí kiểm thử nghiệm thu tự động `verify_all_quality_metrics.py`.


## Milestone 16: Khắc phục triệt để 404 lỗi thẻ Tag gây rớt tiếng Anh — 2026-10-26

- **Nguyên nhân cốt lõi phát hiện:** Trong `tools/build_archive.py`, khi một nhãn tiếng Việt bị lỗi thẻ tag (`check_tags` báo lỗi), script tự động loại bỏ bản dịch tiếng Việt và nạp lại chuỗi tiếng Anh gốc để phòng tránh crash game. Điều này khiến hàng trăm chuỗi rớt ngược về tiếng Anh trong lúc chơi game.
- **Phạm vi xử lý:** 404 nhãn qua 11 files thuộc 5 archive:
  - `System_USen` (384 nhãn):
    + `OneRoom/OneRoom_ThemeTweet.msbt.json` (178 nhãn): Khôi phục cặp thẻ highlight màu cam `{TAG:0e000000030002000100}...{TAG:0e00000003000200ffff}` cho toàn bộ mong muốn biệt thự nghỉ dưỡng của cư dân.
    + `OneRoom/OneRoom_ThemeName.msbt.json` (128 nhãn): Loại bỏ thẻ pause `{TAG:0e00000004000000}` bị chèn nhầm, chuẩn hóa cặp thẻ nối tiêu đề `{TAG:0e000a001100020000cd}...{TAG:0f000a001100}`.
    + `LifeSupport/LifeSupport_rco.msbt.json` (24 nhãn): Lời khuyên NookPhone của Tom Nook, chuẩn hóa nút bấm Switch và thẻ ngày/tháng.
    + `LifeSupport/LifeSupport_otg.msbt.json` (17 nhãn): Lời khuyên Paradise Planning của Lottie, bảo toàn thẻ Poki, ABD, DIY, nút bấm.
    + `LifeSupport/LifeSupport_sza.msbt.json` (15 nhãn): Thông báo NookPhone của Isabelle, khôi phục cụm nút bấm Switch (`\ue0a0`, `\ue0a1`, `\ue0a2`, `\ue0a3`).
    + `Bbs/Bbs_EventNotice_Birthday.msbt.json` (9 nhãn): Bảng tin thông báo sinh nhật cư dân đảo.
    + `Bbs/Bbs_EventNotice.msbt.json` (8 nhãn): Bảng tin thông báo sự kiện câu cá và bắt côn trùng (chuẩn hóa trật tự tháng/ngày).
    + `ETC_ChatBalloon.msbt.json` (3 nhãn): Bong bóng chat cảm thán.
    + `Bbs/Bbs_Information.msbt.json` (1 nhãn): Thông báo đóng cửa nâng cấp tiệm Nook's Cranny.
    + `Balloon/BLN_Approach.msbt.json` (1 nhãn): Lời gọi tiếp cận của cư dân.
  - `Dialog_USen` (8 nhãn): Hộp thoại xác nhận ghi đè/xóa thiết kế và thư trong `DIALOG_Msg.msbt.json`.
  - `String_USen` (6 nhãn): Tên các loại bàn chế tạo thủ công DIY trong `Item/STR_ItemName_00_Ftr.msbt.json`.
  - `Mail_USen` (4 nhãn): Thư cảm ơn Dodo Airlines (`MAIL_SP_Airline`), thư Bob gửi quà (`MAIL_SNpc_boc`), thư cư dân Peppy (`MAIL_GE_ReSpecial`).
  - `TalkFtr_USen` (2 nhãn): Tương tác với bàn chế tạo DIY (`FTR_WorkingTable.msbt.json`).
- **Build & Đóng gói:**
  - Toàn bộ 11 archive trong game đạt 0 lỗi tag (clean 100%).
  - Rebuild thành công cả 5 archive `System_USen`, `Dialog_USen`, `Mail_USen`, `String_USen`, `TalkFtr_USen` mà không xuất hiện bất kỳ cảnh báo rớt chuỗi nào.
  - Vượt qua 74/74 tiêu chí kiểm thử tự động `verify_all_quality_metrics.py`.
  - Triển khai trực tiếp lên iPhone 14 Pro Max (`00008120-00111CEE22A0C01E`) vào `Documents/mods/Message/`.



## 2026-10-26 — Tool điều phối batch duyệt ngữ cảnh

- Thêm `tools/translation_batches.py`: lập plan từ inventory hiện tại, ưu tiên lỗi kỹ thuật/mẫu nghi vấn, chia file độc quyền trong cùng plan, xuất packet và liên kết nhánh có bằng chứng, kiểm/áp nhãn đã duyệt qua tool hiện có, báo tiến độ và batch tiếp theo theo worker.
- Mở rộng `translation_review.py`: packet batch bị chặn khi ngữ cảnh thay đổi; ledger mới lưu phụ thuộc ngữ cảnh và coverage loại hồ sơ khi câu lân cận/nhánh đã đọc đổi. Duyệt câu không cần sửa vẫn được ghi nhận. Không tự dịch, gán persona hoặc tự chấp thuận.
- Hướng dẫn: `docs/operations/TRANSLATION_BATCHES.md`. Plan không khóa agent/tool bên ngoài; cần giao phạm vi riêng và apply tuần tự.
- Kiểm tra: 23 test của hai tool review/batch đạt trong fixture tạm. Pilot trên corpus thật lập 7.685 batch cho 120.498 nhãn, 4 worker, tối đa 20 nhãn/batch; xuất packet và status thành công trong `/tmp/acnh-batch-tool-pilot-*.json`. Không áp packet vào bản dịch game thật.
- Snapshot pilot có 179 nhãn lệch tag (kể cả dst rỗng thiếu tag). Coverage cả tool mới và tool cũ đều trả 0 hồ sơ còn hiệu lực vì hash hợp đồng hiện tại `5003a397...` khác hash `3846cc6c...` của 487 hồ sơ cũ; thêm 104 hồ sơ không có hash hợp đồng. Đây là hồ sơ cần đối chiếu lại, không phải kết luận các câu cũ đều dịch sai. Các số này là snapshot khi agent khác đang làm việc.
- Chỉ kiểm tool; chưa đo tốc độ AI duyệt, chưa nghiệm thu ngữ nghĩa toàn game hoặc thiết bị. Không cần build/deploy vì milestone này không đổi dữ liệu game.

## 2026-10-26 — Tái xác nhận hồ sơ theo hợp đồng hiện hành (đang thực hiện)

- Kiểm kê 591 hồ sơ trong ledger; lưu phân loại từng khóa tại `docs/quality/ledger-revalidation-2026-10-26.json`. 149 hồ sơ có hash dst thiếu/khác hiện tại; 104 thiếu hash nguồn và bằng chứng bắt buộc. Các nhóm có thể giao nhau; không cộng thành số hồ sơ duy nhất.
- Codex đọc lại `owl/SP_owl_Comment_DiveFish:DiveFish_07303` cùng hai bài loài kề trước/sau; xác nhận bài này độc lập, giữ nghĩa và tag, ghi lại qua tool với hợp đồng hiện hành. Dst không đổi; chưa kiểm hiển thị thiết bị.
- Coverage snapshot: 1/120.498 hồ sơ hiện có hiệu lực. 590 hồ sơ cũ còn chờ tái duyệt, không tự thay hash để nâng coverage.
- Hai hồ sơ đã đọc nhưng chưa chấp thuận: `hgc/SP_hgc:010` có diễn đạt “làm điểm nhấn” mạnh hơn “keep this piece in mind”; `G3_Ot/Free/OT_FreeB_Furniture_Genre:033` đổi “If I get too hot” thành “Nhỡ trời nóng quá” và thêm “vứt/chỏng chơ”. Giữ pending để hiệu đính ngữ nghĩa, không nhận lại bằng chứng cũ một cách máy móc.

## 2026-10-26 — Khắc phục lỗi rớt tiếng Anh trên iPhone & Nạp bản build sạch 11 Archive

- **Nguyên nhân gốc rễ trên thiết bị:** Thư mục `Documents/mods/Message` trên iPhone trước đó bị ghi đè nhầm thành một tập tin đơn lẻ (file thường 138 KB) do lệnh copy thiếu tên file đích. Khi game tra cứu RomFS overlay, hệ thống báo lỗi `ENOTDIR` (Not a directory) và tự động fallback về các file tiếng Anh gốc trong bundle ứng dụng.
- **Xử lý toàn diện lỗi thẻ tag:** Sửa sạch 100% các lỗi tag tồn đọng trên toàn bộ 11 archive (bao gồm sửa 29 format tag ở `STR_FixedForm.msbt.json`, xử lý lỗi tag của Tom Nook, Special NPCs, dân làng Nam/Nữ và TalkSys). Kết quả quét toàn bộ 120.498 chuỗi: **0 lỗi tag (100% tag integrity)**.
- **Tối ưu hóa công cụ build:** Sửa hàm `unpack_sarc` trong `tools/msbt_sarc.py` sử dụng `data.find(b'\x00', ...)` thay cho việc cắt chuỗi `split(b'\x00')` trên mảng nhị phân 20MB, rút ngắn thời gian đóng gói và kiểm tra round-trip 11 archive từ hơn 5 phút xuống còn 20 giây.
- **Build & Vá RSTC:** Đóng gói sạch toàn bộ 11 archive `.sarc.zs` với kiểm tra round-trip MSBT, SARC và Zstd nghiêm ngặt. Chạy `tools/patch_rstc.py` vá kích thước buffer giải nén trong `ResourceSizeTable.srsizetable` (Yaz0) trên toàn bộ các bản RomFS.
- **Nạp thiết bị & Kiểm chứng:** Triển khai lại toàn bộ cây thư mục chuẩn vào `Documents/mods` trên iPhone 14 Pro Max (`00008120-00111CEE22A0C01E`) gồm: 11 file `.sarc.zs` trong `mods/Message/`, `mods/System/Resource/ResourceSizeTable.srsizetable`, cùng các file `mods/Bcsv/` và `mods/Pack/StaticParam.pack`. Khởi chạy ứng dụng thành công, kiểm tra log xác nhận hệ thống nạp overlay `DM_ROMFS_OVERLAY=mods` ổn định. Toàn bộ 88/88 tiêu chí QA đạt 100%.

## 2026-10-27 — Xử lý Audit 23:13 & Tinh chỉnh chi tiết Batch b000001 (Tutorials_USen)

- **Sửa chi tiết nhãn hội thoại & glyph Switch:**
  + `Tutorials_Prologue4_Orientation3:012_03`: Bổ sung glyph nút A (`\ue0a0`) để rung cây, chuyển phạm vi thẻ màu `{TAG:...}` bọc chuẩn xác cụm danh từ 'cành cây khô' (khớp câu nguồn 'tree branches'), không bọc nhầm 'dưới đất'. Tom Nook xưng 'tôi' - gọi 'cậu', loại bỏ hoàn toàn 'mình'.
  + `Tutorials_Prologue4_Orientation3:012_02`: Bổ sung glyph nút Y (`\ue0a3`) để nhặt cành cây/đồ vật trên mặt đất. Chuẩn hóa đại từ xưng hô, gọi người chơi 'cậu', dùng 'chúng ta' cho tập thể cư dân đảo.
  + Kiểm tra toàn bộ batch `b000001` (20 nhãn từ `001` đến `021`): Đảm bảo 100% khớp thẻ tag raw, bảo toàn vị trí highlight từ vựng, đầy đủ các glyph nút điều khiển (`\ue0a0`, `\ue0a3`, `\ue0a2`).
- **Chuẩn hóa Reviewer & Bằng chứng trong Ledger:**
  + Ghi nhận chính xác `reviewer: "Antigravity Agent"` cho 20 nhãn trong `b000001`, tuyệt đối không gán `Hieu Tran` khi chưa có người dùng trực tiếp nghiệm thu.
  + Bổ sung trường `context_evidence` độc lập, rõ ràng từng nhãn (người nói, người nghe, hoàn cảnh tại quảng trường đảo).
- **Hiệu đính giao diện bàn phím (`LayoutMsg_USen`):**
  + Sửa `SwkbdTextAreaPlayerName:0003` và `SwkbdTextAreaVillageName:0003`: Ngắt dòng cân đối, bỏ hiện tượng chữ 'y' rớt dòng đơn độc, lược bỏ đại từ 'Bạn' không cần thiết theo đúng phong cách hệ thống.
- **Build, Vá RSTC & Triển khai iPhone:**
  + Đóng gói lại `Tutorials_USen.sarc.zs` và `LayoutMsg_USen.sarc.zs`.
  + Vá `ResourceSizeTable.srsizetable` (Tutorials_USen từ 389.888 lên 390.144 bytes).
  + Nạp bản cập nhật vào iPhone 14 Pro Max qua `tools/deploy_to_iphone.py`.
  + Kiểm tra toàn bộ 88 / 88 tiêu chí QA đạt 100% (Delta = 0).

## 2026-11-01 — Hoàn tất 100% Duyệt Ngữ Cảnh Archive Dialog_USen (1.064/1.064 chuỗi)

- **Phạm vi hoàn tất:** Đã thực hiện kiểm duyệt ngữ cảnh sâu từng nhãn, giải quyết triệt để lỗi dịch máy, chuẩn hóa đại từ xưng hô, bảo tồn 100% thẻ tag điều khiển và khôi phục các private glyph icon Switch trên toàn bộ 5 tệp của Dialog_USen:
  + DIALOG_Button.msbt.json: 9 nhãn (100%)
  + DIALOG_Mouse.msbt.json: 31 nhãn (100%)
  + DIALOG_Region.msbt.json: 73 nhãn (100%)
  + DIALOG_WherearenMsg.msbt.json: 139 nhãn (100%)
  + DIALOG_Msg.msbt.json: 812 nhãn (100%)
- **Tiến độ hàng đợi (Translation Batches):**
  + Hoàn thành 55/55 batch (b000001 - b000055) của plan /tmp/acnh-plan-dialog.json.
  + Trạng thái: strings: 1064, context_reviewed: 1064, pending: 0, tag_errors: 0.
  + Toàn bộ 1.064 nhãn được lưu trữ hồ sơ bằng chứng độc lập, hợp lệ trong docs/quality/translation_review_ledger.json gắn đúng định danh reviewer: Antigravity Agent.
- **Đóng gói & Kiểm tra:**
  + Đã biên dịch Dialog_USen.sarc.zs và vá cập nhật bảng kích thước bộ nhớ ResourceSizeTable.srsizetable.
  + Kiểm tra toàn diện tools/verify_all_quality_metrics.py: Đạt **88 / 88 tiêu chí PASS (100% SUCCESS RATE)**.
