# Agent Instructions for Animal Crossing: New Horizons (Vietnamese Localization)

## Quy tắc Bất Di Bất Dịch (Immutable Rules)

1. **TUYỆT ĐỐI CẤM SỬ DỤNG REGEX TÌM KIẾM - THAY THẾ HÀNG LOẠT (NO BLIND REGEX / BULK SCRIPT REPLACEMENTS)**
   - Tuyệt đối không bao giờ dùng các script tự động regex hàng loạt để thay thế đại từ xưng hô trên nhiều file (như bài học xương máu từ `tools/clean_timmy_tommy_master.py`).
   - Mọi chỉnh sửa xưng hô phải bám sát ma trận nhân vật và kiểm tra ngữ cảnh câu/người nghe.

2. **MA TRẬN XƯNG HÔ CHUẨN ĐỘC BẢN TOÀN GAME (DEFINITIVE PERSONA MATRIX)**:
   - **Timmy (`rcm`) & Tommy (`rct`)**: Tự xưng `em / tụi em / chúng em`, gọi người chơi là `mình / quý khách` (Tommy kèm tiếng vang `...ạ!`). TUYỆT ĐỐI KHÔNG xưng `cháu / tụi cháu` với người chơi.
   - **Tom Nook (`rco`)**: `tôi / chúng tôi – cậu` (Câu cửa miệng: *"Vâng, vâng!"*).
   - **Isabelle (`sza`)**: `mình / em – mọi người / bạn`.
   - **Orville (`dod`)**: `em / Dodo Airlines – mình / quý khách`.
   - **Wilbur (`dod`)**: `tôi – cậu / đồng chí`.
   - **K.K. Slider (`tkk`)**: `tôi – người anh em / bạn hiền / cậu`. CẤM dùng `anh cậu`.
   - **Leif (`slo`)**: `tớ – cậu / bạn hiền`. CẤM dùng `anh cậu`.
   - **Redd (`fox`)**: `tôi / ông anh họ này – chú em`.
   - **Wardell (`man`/`wrl`)**: `tôi – bạn hiền / cậu`. CẤM dùng cụm dịch máy cứng nhắc `người bạn của tôi`.
   - **Dân làng theo 8 nhóm tính cách (`TalkNNpc_USen`)**:
     - `B1_Bo` (Lazy - Ngây thơ, háu ăn): `tớ – cậu`.
     - `B2_Ha` (Jock - Thể thao, năng động): `tớ – cậu`.
     - `B3_Ko` (Cranky - Bác già càu nhàu nhưng ấm áp): `bác / lão già này – cháu / nhóc`.
     - `B4_Zk` (Smug - Quý tộc, phong lưu): `tôi – cậu`.
     - `G1_Fu` (Normal - Dịu dàng, nhã nhặn): `mình – bạn / cậu`.
     - `G2_Ge` (Peppy - Nhí nhảnh, ước mơ làm Pop Idol): `tớ – cậu`.
     - `G3_Ot` (Snooty - Quý cô kiêu kỳ, sang trọng): `tôi – bạn / cậu` mặc định. Dùng `chị – cưng` khi lời thoại với người chơi có sắc thái thân mật hoặc trêu nhẹ theo mục Snooty trong hợp đồng phong cách.
     - `G4_An` (Sisterly - Chị đại cá tính, nghĩa hiệp): `chị – em / nhóc / cậu`. CẤM dùng cụm từ quái dị `nhóc cậu`.

3. **BẢO TOÀN THẺ ĐIỀU KHIỂN GAME 100% (BINARY TAG INTEGRITY)**:
   - Toàn bộ chuỗi `{TAG:...}` phải được bảo toàn chính xác về số lượng, mã hex và thứ tự logic hiển thị. Không được tự ý xóa, gộp hoặc thay đổi vị trí thẻ.

4. **LOẠI BỎ TRIỆT ĐỂ DỊCH MÁY NGUYÊN NGHĨA (NO MACHINE TRANSLATION CALQUES / IDIOMS)**:
   - Dịch thoát nghĩa tự nhiên theo văn phong tiếng Việt (ví dụ: *"Lay it on me"* -> *"Kể tôi nghe nào"*, *"take it from a cat who's been on the road"* -> *"cứ tin lời một kẻ lãng du từng trải như tôi đi"*, *"dark cousin"* -> *"bản sao u tối"*).

5. **QUY TRÌNH PERSIST VÀ KIỂM TRA ĐỊNH KỲ**:
   - Chạy kiểm thử chất lượng 2 vòng ($n+1$ và $n+2$) đảm bảo Delta = 0 trước khi đóng gói.
   - Luôn cập nhật [IMPLEMENTATION_STATUS.md](file:///Volumes/My%20Data/Development/Games/AnimalCrossing_VietHoa/docs/engineering/IMPLEMENTATION_STATUS.md) khi đạt milestone.
   - Biên dịch lại 11 file `.sarc.zs` qua `tools/build_archive.py`.
   - Cập nhật bảng cấp phát bộ nhớ [ResourceSizeTable.srsizetable](file:///Volumes/My%20Data/Development/Games/AnimalCrossing/01006F8002326000_build/extract/v2228224/RomFS/System/Resource/ResourceSizeTable.srsizetable) qua `tools/patch_rstc.py`.
   - Nạp vào iPhone qua `tools/deploy_to_iphone.py`.
   - Commit và push Git rõ ràng.
