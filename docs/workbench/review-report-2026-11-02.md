# Kiểm duyệt đề xuất dịch — 2026-11-02

## Phạm vi và cách đọc kết quả

Đã kiểm tra 80 nhãn trong bốn packet, tập trung vào 33 nhãn có `proposal` khác `before`. Đây là kiểm duyệt nội dung và bằng chứng trong packet; **không áp thay đổi vào `translated/`, không build, không commit/push**. Các trường `approved` sẵn có trong packet là trạng thái do người lập packet ghi, không được xem là kết luận của lần kiểm duyệt này.

`translation_review.py validate` trả về `20 exact labels passed` cho cả bốn packet. Điều đó xác nhận nhãn và snapshot đầu vào của packet còn khớp; nó không xác minh nghĩa, quan hệ runtime, nguồn vanilla đúng vùng hay hiển thị trên thiết bị. Nguồn tutorial ghi metadata `Tutorials_EUen`, trong khi đường dẫn packet là `Tutorials_USen`; cần đối chiếu nhị phân vanilla đúng phiên bản/vùng trước khi áp dụng.

## Kết luận theo packet

### `batch-01-str-favorite.json` — 14 proposal khác bản hiện tại

**Chấp nhận 4 chỉnh sửa tiếng Anh:**

| Nhãn | Kết luận | Ghi chú |
|---|---|---|
| `004` | Chấp nhận `phim ảnh` | Tự nhiên và vẫn giữ nghĩa danh mục `movies`. |
| `006` | Chấp nhận `thể thao` | Cách gọi danh mục gọn; `các môn thể thao` cũng đúng, nên đây là lựa chọn biên tập. |
| `008` | Chấp nhận `món ăn` | Hợp với `foods` trong ngữ cảnh sở thích hơn `thực phẩm`. |
| `009` | Chấp nhận `ước mơ` | Tốt hơn nghĩa “giấc mơ khi ngủ”; cần tránh khẳng định riêng là “nghề nghiệp mơ ước” vì nguồn chỉ ghi `dreams`. |

**10 nhãn nguồn Nhật vẫn để chờ xác minh** (`004_BO`, `004_HA`, `004_GE`, `007_BO`, `008_BO`, `009_BO`, `009_HA`, `010_BO`, `010_HA`, `010_GE`). Chưa xác minh cơ chế chọn locale/fallback và cách xử lý ruby tag. Không áp các proposal này.

Đã tìm thấy thẻ sở thích `0e008c000b` được dùng trong các file thoại `TalkNNpc_USen/*/Free/*RumorP_Favorite.msbt.json` và `RumorOP_Favorite`; đây là bằng chứng rằng dữ liệu slot xuất hiện trong thoại, nhưng chưa đủ để suy ra mọi nhãn slot được dùng ở mọi vị trí như thế nào. Bốn chỉnh sửa trên vẫn phù hợp nghĩa từ nguồn tiếng Anh, với giới hạn nêu ở nhãn `009`.

### `batch-02-orientation3-part1.json` — 2 proposal

| Nhãn | Kết luận | Ghi chú |
|---|---|---|
| `006` | Chấp nhận `Trong lúc đó` | Khớp `Meanwhile` và ý phân công song song; tag tên người chơi được giữ. |
| `014` | Chấp nhận `Vâng, vâng` | Đúng câu cửa miệng Tom Nook theo hợp đồng phong cách. Có thể thêm dấu chấm than theo nhịp nếu rà lại toàn câu, nhưng không bắt buộc. |

### `batch-02-orientation3-part2.json` — 6 proposal

| Nhãn | Kết luận | Ghi chú |
|---|---|---|
| `032` | Chấp nhận | Chuẩn hóa tiếng đệm Tom Nook thành `Vâng, vâng`; nên để dấu câu theo nhịp câu (`Vâng, vâng, tôi tin...`). |
| `043_01` | Chấp nhận | `Vâng, vâng!` khớp persona và câu nguồn. |
| `044_01` | Chấp nhận | Bỏ `ạ` hợp lý vì đây là lựa chọn của người chơi, không phải kính ngữ của Tom Nook. |
| `044_02` | Chấp nhận | Bỏ khoảng trắng cuối nhãn. |
| `044_03` | Chấp nhận | Bỏ khoảng trắng cuối nhãn. |
| `044_04` | Chấp nhận có ghi chú | `Chắc chắn rồi!` đúng chức năng khẳng định; mất lối chơi chữ `Ab-solutely!`, nhưng không nên ép một câu đùa tiếng Anh thành câu khó hiểu. |

### `batch-03-orientation3-part3.json` — 11 proposal

| Nhãn | Kết luận | Đề xuất kiểm duyệt |
|---|---|---|
| `045` | Chấp nhận có điều kiện | Ngắt sau `Tuyệt vời!` đã đặt đúng theo tag. Cân nhắc bỏ `Vậy là` để câu gọn: `Kể từ giờ trở đi, hòn đảo này sẽ mang tên {TAG:0e006e0009000000}!` |
| `046` | Chấp nhận | Sửa đúng lỗi đảo chủ thể của `Out of curiosity`; câu hỏi hậu tố đảo Nhật rõ nghĩa. |
| `046_c` | Chấp nhận | Giữ nguyên hậu tố `-tou`, không dịch thành `-bạn`. |
| `045_01` | **Cần sửa trước khi duyệt** | Tag ngắt sau `Sounds good!` đã đúng vị trí, nhưng `chính thức` không có trong nguồn. Gợi ý: `Nghe hay đấy!{TAG:0e000a0002000000} Vậy thì kể từ hôm nay, hòn đảo này sẽ mang tên {TAG:0e006e0022000000}!` |
| `045_01_02` | Chấp nhận | `Vâng, vâng!` đúng câu cửa miệng Tom Nook. |
| `045_02_a` | Chấp nhận chỉnh khoảng trắng | Bỏ khoảng trắng cuối; bản dịch `Xin chào!` dùng được. Nếu muốn hướng tới cả nhóm cư dân, có thể cân nhắc `Chào mọi người!`, nhưng không bắt buộc từ nhãn riêng. |
| `045_02_b` | **Cần biên tập lại** | Chỉ bỏ khoảng trắng chưa sửa được câu hơi cụt `Một vài lời!`. Vì Tom Nook mời người chơi phát biểu, đề xuất `Phát biểu đôi lời!` hoặc `Nói đôi lời!`; cần đọc lại lựa chọn còn lại cùng nhánh trước khi chốt. |
| `047` | Chấp nhận về nghĩa | Câu hỏi cách đọc hậu tố Hàn được diễn đạt rõ. Cần kiểm tra tag/nhịp trên bản game đúng vùng trước khi áp dụng. |
| `047_a` | Chấp nhận chữ nguồn, **chờ QA font** | Giữ `섬` là đúng lựa chọn phát âm tiếng Hàn. Chưa có bằng chứng glyph hiển thị đúng trên font game. |
| `047_b` | Chấp nhận chữ nguồn, **chờ QA font** | Giữ `도` là đúng lựa chọn phát âm trong ngữ cảnh này; chưa xác nhận font. |
| `051` | **Cần sửa trước khi duyệt** | `cậu có đang tận hưởng bữa tiệc không, phải không nào?` vẫn là câu hỏi kép, gượng. Gợi ý `Cậu đang vui chứ?` hoặc `Cậu thấy buổi tiệc thế nào?`; cần giữ sắc thái hỏi han của `Having a good time, yes?`. |

## Tóm tắt quyết định

- **Chấp nhận nội dung:** 19 proposal (trong đó hai lựa chọn Hangul còn chờ kiểm tra font trước khi phát hành).
- **Chấp nhận có điều kiện/ghi chú biên tập:** 1 nhãn (`045`).
- **Cần biên tập lại:** 3 nhãn (`045_01`, `045_02_b`, `051`).
- **Cần xác minh trước khi áp dụng:** 10 nhãn tiếng Nhật của packet 1; không tính là đề xuất đã chấp nhận.
- `044_04` được tính trong nhóm chấp nhận; ghi chú về lối chơi chữ không làm thay đổi packet hay file game.

## Việc còn lại trước khi áp dụng

1. Sửa ba câu được đánh dấu cần biên tập lại trong packet bằng proposal mới, rồi chạy `validate` lại.
2. Xác minh nguồn tutorial từ nhị phân vanilla đúng phiên bản/vùng và xem các lựa chọn Hangul có glyph trên font game.
3. Chỉ sau khi các điểm trên có bằng chứng mới cập nhật ledger hoặc áp đúng các nhãn đã duyệt. Báo cáo này không tự thay trạng thái `approved` trong packet.
