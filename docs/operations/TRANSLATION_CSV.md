# Trao đổi bản dịch bằng CSV

`tools/translation_csv.py` xuất toàn bộ inventory, kể cả câu đã có ledger duyệt, để AI hiệu đính ngôn ngữ. CSV là phương tiện trao đổi; công cụ không dịch hoặc chứng nhận chất lượng. Chạy từ gốc repo.

## Xuất và chia nhỏ

```sh
python3 -B tools/translation_csv.py export --out workbench/csv-review/session-01
python3 -B tools/translation_csv.py split workbench/csv-review/session-01/all.csv \
  --size 100 --out workbench/csv-review/session-01/parts
```

Gói xuất chứa `all.csv`, `manifest.json` khóa snapshot từng file và `STYLE_CONTRACT.md`. Dùng `--scope TalkNNpc_USen/B3_Ko` để chỉ xuất một nhóm; `--window 2` thêm hai nhãn lân cận mỗi phía (mặc định một). Lân cận là thứ tự lưu trữ, chưa chứng minh mạch thoại. Đọc thêm scene hoặc file liên kết nếu thiếu ngữ cảnh. Không suy persona chỉ từ đường dẫn.

Dùng toàn bộ CSV làm bản lưu; giao từng phần nhỏ cho AI vì 120.498 dòng vượt khả năng xử lý tin cậy của một lượt trả lời. Nếu làm và áp theo từng cụm, xuất snapshot riêng cho cụm đó. Đính kèm hợp đồng phong cách cùng phần CSV.

## Những cột AI được sửa

- `proposal`: bản dịch đề xuất; giữ toàn bộ `{TAG:...}` và glyph nguồn.
- `status`: `draft`, `pending` hoặc `approved`. Mặc định `draft`; chỉ `approved` được nhập.
- `reviewer`, `speaker`, `listener`, `situation`, `context_evidence`, `notes`: ghi kết quả duyệt theo đúng từng câu. Năm trường đầu bắt buộc với câu được duyệt. Trạng thái approved là quyết định của người/AI duyệt, chưa phải nghiệm thu trên thiết bị.

Giữ nguyên các cột `file`, `label`, `source_archive`, `source`, `current`, `neighbors` và tiêu đề cột. Dòng giữ nguyên nhưng đã đọc duyệt có thể sao `current` vào `proposal`. Không duyệt chuỗi nguồn rỗng. Câu thiếu căn cứ để `pending`.

CSV dùng UTF-8 có BOM và quoting chuẩn: dấu phẩy, ngoặc kép, xuống dòng trong ô được giữ. Khi mở bảng tính, đặt mọi cột ở dạng Text để giữ nhãn `001` và tránh tự đổi dữ liệu. Chỉ mở file tin cậy; cột chứa chuỗi có thể bắt đầu bằng ký hiệu công thức. Công cụ không thêm dấu nháy hay escape làm thay đổi bản dịch. Chỉnh bằng trình soạn thảo CSV hoặc Python csv giúp tránh việc bảng tính tự đổi nhãn.

## Kiểm tra, tạo packet rồi áp dụng

```sh
python3 -B tools/translation_csv.py merge \
  --manifest workbench/csv-review/session-01/manifest.json \
  --csv workbench/csv-review/session-01/edited.csv \
  --out workbench/csv-review/session-01/packets-check
```

Lệnh mặc định chỉ tạo packet và `result.json`, không ghi vào bản dịch/ledger. Để áp sau khi đã kiểm tra, dùng thư mục output mới và thêm `--apply`:

```sh
python3 -B tools/translation_csv.py merge \
  --manifest workbench/csv-review/session-01/manifest.json \
  --csv workbench/csv-review/session-01/edited.csv \
  --out workbench/csv-review/session-01/packets-apply --apply
```

Có thể lặp `--csv` cho nhiều phần. Đừng truyền cả bản master và phần con trùng dòng. Tool ghép bằng `file + label`, không dùng số dòng. Dòng không approved bị bỏ qua; các dòng approved được kiểm snapshot nguồn, bản dịch, ngữ cảnh, hợp đồng, cột bất biến, tag, glyph PUA và bằng chứng duyệt. Mọi file được kiểm trước khi bắt đầu ghi.

`--apply` gọi công cụ `translation_review.py apply` lần lượt theo file và cập nhật ledger. Mỗi file được gom thành một packet, không tìm-thay văn bản hàng loạt. Nhiều file đồng nghĩa ledger được ghi nhiều lần. Không chạy agent sửa cùng phạm vi trong khi merge/apply. Không có giao dịch nguyên tử cho toàn gói: lỗi I/O có thể để lại một số file đã áp; `result.json` chỉ ghi `applied: true` sau khi toàn bộ thành công. Giữ packet và snapshot để đối chiếu nếu bị gián đoạn.

Phải nhập cùng lượt các phần thuộc một file. Khi đã áp phần đầu, snapshot cũ của phần sau cùng file sẽ bị chặn; cần xuất lại và đọc duyệt theo ngữ cảnh mới. Không tự sửa manifest/hash để bỏ chặn. Cổng kiểm kỹ thuật không kiểm chứng vị trí ngữ nghĩa của tag, giọng văn hoặc tính đúng của liên kết hội thoại; vẫn cần biên tập và QA game theo quy trình hiện hành.
