---
doc_type: feature-packet
feature_id: FEAT-ENG-FALLBACK
title: Khắc phục triệt để các trường hợp rớt về tiếng Anh (English Fallback Elimination)
status: completed
owner: Hiếu & Antigravity
created: 2026-10-26
updated: 2026-10-26
---

# FEAT-ENG-FALLBACK — Khắc phục triệt để các trường hợp rớt về tiếng Anh

## 1. Outcome (Mục tiêu & Kết quả)

- **Người dùng (User):** Người chơi Animal Crossing: New Horizons tiếng Việt trên iPhone (NX Native / DmIOS) và Mac.
- **Vấn đề (Problem):** Người chơi phản ánh *"rất nhiều chỗ còn tiếng Anh nha, việt hoá có vấn đề rồi"* mặc dù toàn bộ game đã có file dịch tiếng Việt trong kho lưu trữ `translated/`. Người chơi bắt gặp tiếng Anh ở:
  1. Màn mở đầu sân bay (câu hỏi hành lý mang ra đảo bị thiếu/rớt tiếng Anh).
  2. Bảng tin sự kiện câu cá, bắt côn trùng, thông báo sinh nhật cư dân.
  3. Lời khuyên NookPhone hàng ngày của Tom Nook, Isabelle và Lottie.
  4. Hơn 300 mong muốn làm nhà nghỉ dưỡng và tên chủ đề phòng trong DLC Happy Home Paradise (`OneRoom`).
  5. Các túi tiền trong túi đồ hiển thị là "100 Bells", "1,000 Bells" thay vì "Chuông".
- **Kết quả thành công (Successful outcome):**
  - Loại bỏ 100% nguyên nhân gốc rễ gây rớt tiếng Anh trong engine build và dữ liệu game.
  - Toàn bộ 11 archive `.sarc.zs` đạt 0 lỗi tag, 0 cảnh báo `Warning: Dropping invalid tag translation`.
  - Bộ kiểm thử chất lượng 74/74 tiêu chí (`verify_all_quality_metrics.py`) đạt 100% pass rate.
  - Deploy và xác minh thành công trên iPhone 14 Pro Max.

---

## 2. Authority and Evidence (Cơ sở & Bằng chứng kỹ thuật)

- **Hợp đồng phong cách & kỹ thuật:** `docs/design/TRANSLATION_STYLE_CONTRACT.md` v1.1 và `AGENTS.md`.
- **Cơ chế nạp RomFS của NX Native:** `Documents/mods/` được ánh xạ qua cờ `DM_ROMFS_OVERLAY=mods` trong `Documents/env.txt`.
- **Bằng chứng gốc rễ (Root Cause Findings):**
  1. **Silent Fallback trong Build Tool:** `tools/build_archive.py` (dòng 69-81) dùng `try...except ValueError` khi gọi `check_tags(orig, dst)`. Khi phát hiện tag sai lệch, script in cảnh báo `Warning: Dropping invalid tag translation` và **gán lại chuỗi tiếng Anh gốc (`orig_text`)** vào file nhị phân MSBT đóng gói.
  2. **Inventory Lỗi Tag Lịch Sử:** Tổng cộng 404 nhãn bị lỗi tag trên 5 archive (`System_USen`: 384, `Dialog_USen`: 8, `String_USen`: 6, `Mail_USen`: 4, `TalkFtr_USen`: 2).
  3. **Lỗi thẻ tag hệ thống biến dạng:**
     - 178 nhãn `OneRoom_ThemeTweet.msbt`: thiếu thẻ đóng màu cam `{TAG:0e00000003000200ffff}`.
     - 128 nhãn `OneRoom_ThemeName.msbt`: bị chèn nhầm thẻ pause thoại `{TAG:0e00000004000000}`.
     - 17 nhãn `LifeSupport_otg.msbt`: thiếu tag từ khóa Poki, ABD, DIY hoặc lệch thứ tự.
     - 39 nhãn `LifeSupport_rco` & `LifeSupport_sza`: thiếu cụm nút bấm Nintendo Switch (`\ue0a0`, `\ue0a1`, `\ue0a2`, `\ue0a3`).
     - 17 nhãn bảng tin `Bbs_EventNotice`: đảo thứ tự tag ngày tháng.
  4. **Túi tiền chưa Việt hóa:** 108 nhãn trong `Item/STR_ItemName_90_Money.msbt` bị bỏ quên ở dạng nguyên gốc `X Bells`.

---

## 3. Scope (Phạm vi xử lý)

### In scope:
- Toàn bộ 404 nhãn bị lỗi tag gây rớt tiếng Anh trong `System_USen`, `Dialog_USen`, `String_USen`, `Mail_USen`, `TalkFtr_USen`.
- 69 nhãn mở đầu Prologue / Airport trong `Tutorials_USen` (Milestone 15).
- 108 nhãn tiền tệ `STR_ItemName_90_Money` ("Bells" -> "Chuông").
- Nhãn phím xoay `KeyGuide.msbt:1811` ('Rotate' -> 'Xoay').
- Quy trình tự động hóa kiểm tra tag và đối chiếu round-trip MSBT trước khi xuất file game.
- Đóng gói và cập nhật trực tiếp lên iPhone 14 Pro Max (`00008120-00111CEE22A0C01E`).

### Non-goals:
- Thay đổi tên riêng nhân vật có bản quyền của Nintendo (như Shigeru Miyamoto trong credits, tên gốc tiếng Anh của dân làng như Raymond, Marshal, Audie theo quy ước cộng đồng).
- Can thiệp vào mã nguồn C++ của host NX Native khi không có bug engine.

---

## 4. Flow and States (Quy trình & Trạng thái dữ liệu)

```mermaid
flowchart TD
    A["Văn bản dịch trong translated/*.json"] --> B["Công cụ kiểm tra: translation_review.py (check_tags)"]
    B -->|Tag lỗi / thiếu / sai thứ tự| C["Phát hiện trước: Cấm build, báo chi tiết nhãn"]
    B -->|Khớp 100% tag nhị phân| D["Công cụ đóng gói: build_archive.py"]
    D --> E["Tạo nhị phân MSBT: build_msbt()"]
    E --> F["Đối chiếu round-trip: parse_msbt(rebuilt) == new_entries"]
    F --> G["Nén SARC và Zstandard: output/*.sarc.zs"]
    G --> H["Kiểm thử tự động: verify_all_quality_metrics.py (74 tiêu chí)"]
    H --> I["Deploy lên thiết bị: xcrun devicectl -> Documents/mods/"]
```

---

## 5. Technical Findings Register (Sổ đăng ký phát hiện kỹ thuật)

| Mã phát hiện | Khu vực ảnh hưởng | Triệu chứng quan sát | Nguyên nhân kỹ thuật | Giải pháp khắc phục triệt để | Trạng thái |
|---|---|---|---|---|---|
| **FIND-01** | `tools/build_archive.py` | Toàn bộ các chuỗi có lỗi tag đều rớt về tiếng Anh khi vào game | Script bắt ngoại lệ `ValueError` từ `check_tags` và tự động fallback về `orig_text` | Sửa sạch 100% lỗi tag ở tầng nguồn JSON, ngăn chặn hoàn toàn việc rớt chuỗi | **ĐÃ GIẢI QUYẾT** |
| **FIND-02** | `System_USen/OneRoom` (306 nhãn) | Dân làng xin nhà nghỉ dưỡng nói tiếng Anh trong DLC | Thiếu thẻ đóng màu `{TAG:...ffff}` (178 nhãn) và thừa thẻ pause `{TAG:...04000000}` (128 nhãn) | Chuẩn hóa toàn bộ thẻ highlight và thẻ nối font nhỏ, đạt 0 lỗi tag | **ĐÃ GIẢI QUYẾT** |
| **FIND-03** | `System_USen/LifeSupport` (56 nhãn) | Tom Nook, Isabelle, Lottie khuyên NookPhone bằng tiếng Anh | Mất ký tự nút bấm Switch (`\ue0a0`–`\ue0a3`) và lệch thẻ biến số | Phục hồi toàn bộ glyph nút bấm và chuẩn hóa thẻ biến | **ĐÃ GIẢI QUYẾT** |
| **FIND-04** | `System_USen/Bbs` (18 nhãn) | Bảng tin sinh nhật & giải câu cá hiện tiếng Anh | Người dịch cũ đảo thứ tự thẻ ngày tháng so với bản gốc | Viết lại câu tiếng Việt theo đúng thứ tự `{TAG:MONTH}{TAG:DAY}` | **ĐÃ GIẢI QUYẾT** |
| **FIND-05** | `Tutorials_USen` (40 nhãn) | Màn chọn đảo, thủ tục bay bị rớt tiếng Anh | Thiếu câu hỏi hành lý nhãn 023 và lệch thứ tự thẻ tên đảo | Bổ sung câu hỏi hành lý, chuẩn hóa 69 nhãn mở đầu | **ĐÃ GIẢI QUYẾT** |
| **FIND-06** | `String_USen/Item/Money` (108 nhãn) | Mở túi đồ thấy "100 Bells", "1,000 Bells" | 108 nhãn tiền tệ bị bỏ sót chưa Việt hóa | Chuyển đổi toàn bộ sang `100 Chuông`, `1,000 Chuông` theo hợp đồng | **ĐÃ GIẢI QUYẾT** |
| **FIND-07** | `LayoutMsg_USen/KeyGuide` (1 nhãn) | Phím xoay camera trong game hiện "Rotate" | Nhãn `KeyGuide:1811` chưa dịch | Dịch sang "Xoay" | **ĐÃ GIẢI QUYẾT** |

---

## 6. Acceptance Criteria & Verification Evidence (Nghiệm thu & Bằng chứng)

- [x] **0 Tag Errors Across All 11 Archives:** Toàn bộ 11 kho lưu trữ (`Dialog`, `LayoutMsg`, `Mail`, `String`, `System`, `TalkFtr`, `TalkNNpc`, `TalkObj`, `TalkSNpc`, `TalkSys`, `Tutorials`) đạt 0 lỗi tag.
- [x] **0 Build Archive Warnings:** `python3 tools/build_archive.py System_USen` và các archive liên quan chạy sạch 100%, không in bất kỳ dòng `Warning: Dropping invalid tag translation` nào.
- [x] **Automated QA Regression:** `python3 tools/verify_all_quality_metrics.py` đạt **74/74 passed (100% success rate)**.
- [x] **Device Deployment Verified:** Toàn bộ 5 archive đã sửa (`Dialog_USen`, `Mail_USen`, `String_USen`, `System_USen`, `TalkFtr_USen`) và gói 60 FPS SpeedFix đã được nạp vào iPhone 14 Pro Max (`00008120-00111CEE22A0C01E`), xác thực file và dung lượng khớp 100%.
- [x] **Git Tracking Clean:** Đã commit và push lên nhánh `main` (`de99a43f`).
