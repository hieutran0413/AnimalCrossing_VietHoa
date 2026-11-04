# Audit repo Việt hóa ACNH — 2026-11-03

Phạm vi: trạng thái working tree hiện tại của `external/AnimalCrossing_VietHoa`, công cụ review/CSV/build/deploy, kiểm toàn bộ cấu trúc nguồn–đích và so sánh archive output với bản dịch hiện tại. Không phải nghiệm thu ngữ nghĩa 120.498 câu hoặc audit đầy đủ engine nxnative. Không sửa bản dịch, ledger, snapshot hoặc deploy trong lượt audit này. Các file bằng chứng audit là phần được tạo mới.

## Phát hiện theo mức ưu tiên

### P1 — Mất 155 thay đổi Dialog đã từng áp, ledger không còn khớp

Đối chiếu các CSV Codex đã áp trong `docs/workbench/csv-review/codex-merge-all-2026-11-02/` và `DIALOG_Mouse-codex-reviewed.csv`: toàn bộ 155 nhãn ở `translated/Dialog_USen/` hiện khớp cột `current` cũ, không khớp `proposal`. Ledger vẫn giữ hash đích khác nội dung hiện tại, khiến coverage giảm đúng 155 nhãn. Chưa có bằng chứng xác định công cụ hoặc người đã thay đổi chúng, không kết luận nguyên nhân rollback.

Hậu quả: build từ working tree hiện tại sẽ không chứa 155 thay đổi từng báo đã merge. Điển hình `DIALOG_WherearenMsg:0123` vẫn dùng U+E0F2 trong khi source yêu cầu U+E0F1. File: `translated/Dialog_USen/DIALOG_WherearenMsg.msbt.json:153`.

Hướng xử lý: giữ nguyên bằng chứng cũ, xác minh việc quay lại có chủ ý hay không; tái tạo snapshot từ trạng thái hiện tại và áp đúng các nhãn đã chốt. Thêm biên nhận sau apply chứa hash file/nhãn và kiểm trước đóng gói, điều phối một người ghi trên mỗi file. Không đổi hash ledger để hợp thức hóa bản dịch cũ.

### P1 — apply/build/coverage bỏ lọt glyph nút bấm bị mất hoặc đổi

`tools/translation_review.py:153` chỉ gọi `check_tags`; không so glyph PUA nguồn–đích. `tools/build_archive.py:68` dùng cùng kiểm tra này. Coverage tại `tools/translation_review.py:234` chỉ xét trạng thái/hash/phụ thuộc, không kiểm glyph. CSV merge có kiểm glyph, nhưng direct prepare/apply và build không có cùng chốt. Batch inventory cũng bỏ qua câu đã có ledger hợp lệ sau khi chỉ kiểm tag (`tools/translation_batches.py:47`).

Đã tái hiện bằng fixture tạm: source `{TAG:0000}Press [U+E0A0]`, proposal `{TAG:0000}Nhấn`; `review.validate(..., require_approval=True)` vẫn qua. Không thay dữ liệu game khi tái hiện.

Quét repo: 472 bản dịch không rỗng lệch danh sách/thứ tự glyph so với raw; 471 trong số đó vẫn được coverage tính là context_reviewed. Đây là các mismatch kỹ thuật cần phân loại; chưa khẳng định đã quan sát cả 472 trên thiết bị. Ví dụ chắc chắn cần sửa: `translated/TalkSNpc_USen/mnc/SP_mnc_03_WherearenInspect.msbt.json:118` mất glyph U+E0F2 trong câu “Press … Button”. 119 mismatch khác có dst rỗng nên builder dùng nguồn gốc; không gộp chúng vào 472 bản dịch không rỗng.

Hướng xử lý: dùng validator tag/glyph/NUL chung ở direct apply, CSV, coverage và build; kiểm bản dịch thực sự được xuất. Ghi ngoại lệ có căn cứ thay vì bỏ kiểm cả nhóm. Không tự bulk sửa đại từ/nghĩa khi khôi phục glyph.

### P1 — deploy có thể báo thành công trong khi nạp bản mod cũ

`tools/deploy_to_iphone.py:9` luôn lấy `/tmp/staging_romfs_mod`; builder ghi sang repo `output/`. Lệnh deploy không buộc staging có manifest của lần build hiện tại, không đối chiếu hash nội dung với translated/output và không đọc ngược file trên thiết bị. Chạy build rồi chạy deploy có thể tiếp tục gửi staging cũ mà vẫn in “All files deployed successfully!”.

So sánh nhị phân 11 archive output với giá trị builder sẽ chọn từ translated hiện tại: 7.101 nhãn khác nhau, gồm String 9, TalkNNpc 57, TalkSNpc 5.995, TalkSys 790, Tutorials 250. Dialog output hiện khớp translated hiện tại, nhưng cả hai đều thiếu 155 proposal nêu trên. Đây là khác biệt dữ liệu, không chỉ dựa vào mtime.

Hướng xử lý: staging bền vững theo lần build, manifest liên kết hash nguồn/translated/output/RSTC, kiểm toàn bộ trước copy, backup mod cũ và đọc ngược đối chiếu sau copy. Nhận tham số device/app/staging thay vì hardcode một iPhone. Không dùng output cũ còn sót khi build lỗi.

### P2 — Packet do prepare trực tiếp tạo không khóa ngữ cảnh đã đọc

`tools/translation_review.py:100` xuất neighbors nhưng không thêm context_files; `validate` chỉ kiểm ngữ cảnh khi field tùy chọn đó có mặt (`:135`). Apply cũng chỉ ghi context_dependencies khi context_files tồn tại (`:202`).

Tái hiện fixture: prepare nhãn 001 với neighbor 002, thay bản dịch của 002, validate packet 001 vẫn thành công. Khi nghĩa 001 phụ thuộc câu hỏi 002, approval có thể dựa trên câu hỏi cũ mà ledger vẫn coi hợp lệ.

Hướng xử lý: prepare trực tiếp cũng phải bind snapshot/dependency của mọi ngữ cảnh được xuất; validate và coverage kiểm tương ứng. Tách rõ packet không có bằng chứng ngữ cảnh nếu vẫn cần hỗ trợ dạng đó.

### P2 — Báo cáo tiến độ không khớp inventory và coverage

`docs/workbench/PROGRESS.json:10` ghi 119.962 reviewed và 536 unreviewed; lệnh coverage thực tế trả 119.807 và 691. Có 155 dst_hash_changed và 536 không có record duyệt. Nhãn rỗng được đếm trực tiếp từ raw hiện tại là 553, không phải 556 trong checkpoint.

`docs/workbench/csv-editorial-v2/PROGRESS.json` ghi total_strings=0, read_strings=120.546, trong khi inventory có 120.498; kept=119.204 + modified=785 + pending=558 =120.547, cũng không khớp read_strings. Dù reviewed_files=3.086, các số này không đủ làm bằng chứng hoàn tất.

Hướng xử lý: dựng tiến độ từ tập khóa file/label duy nhất và hash baseline, kiểm các đẳng thức trước khi ghi. Gắn thời điểm/hash corpus vào báo cáo; không hardcode tổng và không gộp pending thành đạt chất lượng.

### P2 — Build bỏ thiếu file/nhãn dịch một cách im lặng

`tools/build_archive.py:53` chỉ đọc JSON khi tồn tại và chỉ chặn nhãn lạ, không chặn nhãn/file nguồn bị thiếu. `:78–84` tự dùng tiếng Anh gốc khi không có bản dịch. Tái hiện fixture với archive vanilla chứa một MSBT nhưng không có translation JSON: build vẫn thành công, xuất nguyên tiếng Anh.

Điều này có thể hữu ích cho mod một phần, nhưng trong luồng build toàn bộ bản Việt hóa, việc vô tình mất file sẽ không làm build thất bại. Lần audit này không tìm thấy JSON/nhãn bị thiếu khi so 11 archive vanilla với translated.

Hướng xử lý: chế độ release strict kiểm file/label đầy đủ; fallback phải được cho phép tường minh hoặc nằm trong allowlist (ví dụ nguồn rỗng), lưu số lượng và danh sách fallback trong manifest.

## Chất lượng ngôn ngữ và bằng chứng

Ledger có 119.962 record nhưng nhiều context_evidence chỉ là tên thư mục: ví dụ 6.810 record ghi `TalkNNpc_USen/G4_An`. Hash khớp xác nhận tính hiện hành của record, không chứng minh đã hiểu thành ngữ hoặc giọng nhân vật. Câu `SP_mnc_03_WherearenInspect:021` vẫn có cấu trúc “để báo cáo / đã tải lên nội dung khiến / mình khó chịu”. Vì vậy không sử dụng coverage làm phần trăm dịch đúng. Chưa kiểm độc lập ngữ nghĩa toàn inventory, không đưa ra tỷ lệ lỗi toàn game.

## Kiểm tra đã thực hiện

- `python3 -B -m unittest discover -s tools/tests -p 'test_translation*.py'`: 29/29 đạt.
- Coverage: 3.086 file, 120.498 nhãn, 119.807 current, 691 not current.
- Kiểm mọi cặp raw/translated: không phát hiện tag mismatch; 472 nonempty PUA mismatch, 553 nguồn rỗng, 866 dst rỗng.
- Tái hiện ba trường hợp trong fixture tạm: mất glyph vẫn validate; thay neighbor vẫn validate packet trực tiếp; thiếu JSON vẫn build thành công. Không sửa tool để tạo các kết quả này.
- Đọc và so sánh 11 archive nén trong output với nguồn vanilla và giá trị dịch sẽ xuất; không rebuild hoặc deploy. Không phát hiện nhãn dịch lạ hoặc JSON thiếu trong inventory target đang dùng.
- Git còn nhiều thay đổi và file chưa track. Không reset, stage, commit hay push. Raw không có diff working tree trong lần kiểm tra; điều đó không tự chứng minh toàn bộ lịch sử raw giống vanilla.

## Bằng chứng máy đọc được

- `integrity.json`: mismatch glyph theo từng nhãn và danh sách 155 proposal không còn hiện diện.
- `coverage.json`: output coverage của lần audit.
- `archive-comparison.json`: số lượng khác biệt theo archive và ví dụ.

Ưu tiên sửa: validator glyph chung → đối soát 155 nhãn Dialog và khóa việc ghi → build/staging manifest và nạp có đọc ngược → chuẩn hóa checkpoint → tiếp tục hiệu đính ngôn ngữ. Chưa đủ căn cứ phát hành bản mod như một bản đã hoàn tất chất lượng.
