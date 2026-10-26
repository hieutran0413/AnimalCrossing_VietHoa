---
doc_type: research-register
project: "Animal Crossing New Horizons Vietnamese Localization"
status: active
last_updated: 2026-10-26
---

# Research Register

Evidence labels:

- Observed
- Primary source
- Secondary source
- Inference
- Evidence gap

| ID | Câu hỏi nghiên cứu | Bằng chứng | Phát hiện cốt lõi | Mức tin cậy | Tác động sản phẩm |
| --- | --- | --- | --- | --- | --- |
| R-001 | Vì sao người chơi vẫn thấy tiếng Anh dù game đã có file dịch tiếng Việt? | `tools/build_archive.py` dòng 69-81 in cảnh báo `Warning: Dropping invalid tag translation` | Build script tự động gán lại chuỗi tiếng Anh gốc `orig_text` khi `check_tags` báo lỗi tag | Primary source (100%) | Toàn bộ các chuỗi có lỗi tag bị loại bỏ trong file game binary, khiến game hiển thị tiếng Anh tại các khu vực đó. |
| R-002 | Các loại lỗi tag nào xuất hiện nhiều nhất gây rớt tiếng Anh? | Quét 11 archive đối chiếu với ROM gốc qua `msbt_sarc.py` | 178 nhãn thiếu thẻ đóng highlight màu cam, 128 nhãn bị chèn nhầm thẻ pause thoại, 17 nhãn đảo thứ tự thẻ ngày tháng, 39 nhãn mất glyph nút bấm Switch | Observed | DLC Happy Home Paradise, bảng tin sự kiện, và lời khuyên NookPhone bị rớt tiếng Anh trên diện rộng. |
| R-003 | Tại sao tiền tệ trong túi đồ vẫn hiện "Bells"? | `Item/STR_ItemName_90_Money.msbt` chứa 108 nhãn từ `Money_02105` đến `02212` | 108 nhãn túi tiền chưa bao giờ được dịch sang "Chuông", vẫn giữ nguyên chuỗi "X Bells" | Observed | Khi người chơi mở túi đồ, nhặt tiền hoặc gửi tiền tại ABD, tên túi tiền hiện bằng tiếng Anh. |
| R-004 | Nhãn phím hướng dẫn nào trong game còn sót tiếng Anh? | Quét toàn bộ `LayoutMsg_USen.sarc.zs` | Nhãn `KeyGuide.msbt:1811` mang giá trị `'Rotate'` | Observed | Nút bấm hướng dẫn xoay góc nhìn camera / đồ vật trong nhà hiện chữ tiếng Anh. |
| R-005 | Tại sao game bị giật nhịp khi chạy 60 FPS trên iPhone? | Phân tích file `StaticParam.pack` và các bảng `Bcsv/` trong RomFS | Logic di chuyển và animation mặc định của Switch được tính toán cho nhịp 30 FPS; nếu không có bản vá RomFS SpeedFix, game sẽ chạy ở nhịp chậm (sluggish) | Observed | Cần đồng bộ cả 3 tầng: Host (`env.txt`), RomFS (`mods/Pack/StaticParam.pack` + `Bcsv`), và RSTC (`ResourceSizeTable.srsizetable`). |

Raw recordings, frame dumps, and temporary screenshots stay in `workbench/evidence/`.
