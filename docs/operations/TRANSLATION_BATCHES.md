# Hàng đợi duyệt bản dịch theo ngữ cảnh

`tools/translation_batches.py` gom việc cho người/AI duyệt. Tool chạy offline, dùng thư viện chuẩn Python, không cần API key. Tool không tự dịch hoặc tự chứng nhận câu đúng. Nó dùng lại các chốt tag, stale content, approval và ledger của `translation_review.py`.

## 1. Lập kế hoạch

```sh
python3 -B tools/translation_batches.py plan \
  --workers 4 --batch-size 20 \
  --out /tmp/acnh-plan.json
```

Thêm `--scope Tutorials_USen` hoặc đường dẫn tương đối của một file để chạy phạm vi nhỏ. Không dùng glob. Đường dẫn không tồn tại bị báo lỗi. Mỗi file chỉ thuộc một worker trong cùng plan; các batch của file đó phải chạy tuần tự. Các plan khác hoặc agent đang sửa ngoài tool chưa được khóa: điều phối phạm vi trước khi giao việc. Tool không tự khởi chạy agent.

Plan giữ thứ tự nhãn trong file. File có nhiều ứng viên nguy cơ được ưu tiên, sau đó phân bổ số nhãn cho các worker. Mẫu nghi vấn, bản dịch giống nguồn, rỗng, NUL hoặc tag lỗi chỉ dùng để xếp ưu tiên; chưa là kết luận lỗi ngữ nghĩa. Câu có hồ sơ duyệt còn hiệu lực được bỏ qua; câu không cần sửa vẫn có thể được ghi nhận duyệt bằng `proposal` bằng `before`.

## 2. Xem việc tiếp theo và xuất packet

```sh
python3 -B tools/translation_batches.py status \
  --plan /tmp/acnh-plan.json --out /tmp/acnh-status-01.json
python3 -B tools/translation_batches.py export \
  --plan /tmp/acnh-plan.json --batch b000001 \
  --window 3 --out /tmp/acnh-b000001.json
```

Status in `next_by_worker`, số nhãn duyệt hợp lệ, pending và tag lỗi. Chỉ xuất packet khi worker bắt đầu đọc batch, tránh packet cũ sau khi batch trước sửa file. Mỗi packet có nguồn raw, bản dịch hiện tại, câu trước/sau trong thứ tự lưu trữ và toàn bộ hợp đồng. Người nói, người nghe, tình huống và bằng chứng để trống cho người duyệt xác nhận. Không tự áp persona từ mã thư mục.

Các nhãn kề nhau chưa chứng minh mạch hội thoại. Khi xác định được liên kết với nhánh hay file khác, tạo `links.json`:

```json
[
  {
    "file": "Tutorials_USen/Tutorials_Prologue4_Orientation3.msbt.json",
    "labels": ["061_01", "061_02", "061_03"],
    "evidence": "Ghi bằng chứng đã xác minh mạch hướng dẫn hoặc scene tại đây."
  }
]
```

Truyền `--links /path/to/links.json` khi export để đưa nguyên văn nguồn/dst của các nhãn đó vào packet. Bằng chứng do người duyệt cung cấp; tool không suy graph hội thoại từ prefix nhãn. Nếu chưa đủ context, đọc thêm và giữ `approved: false`.

## 3. Duyệt, kiểm tra và áp dụng

Điền riêng từng nhãn: `proposal`, `reviewer`, `speaker`, `listener`, `situation`, `context_evidence`, `notes`, rồi `approved: true` sau khi đọc đủ ngữ cảnh. Đối chiếu cả lựa chọn của người chơi; không gán giọng NPC cho đáp án.

```sh
python3 -B tools/translation_batches.py validate /tmp/acnh-b000001.json
python3 -B tools/translation_batches.py apply /tmp/acnh-b000001.json
```

Cả hai lệnh yêu cầu đầy đủ approval. Toàn bộ packet phải hợp lệ trước khi ghi. `apply` dùng lại lệnh áp đúng nhãn của tool cũ, không tìm-thay đại từ. Nếu tag sai, câu đích đã đổi, ngữ cảnh của file đã đổi hoặc hợp đồng đổi, tool chặn và yêu cầu xuất/duyệt lại. Một packet chỉ sửa một file; ghi dịch trước, ledger sau theo quy trình hiện có. Không chạy hai lệnh apply đồng thời hay để agent ngoài plan sửa cùng phạm vi trong lúc apply.

Ledger mới lưu hash của các câu lân cận đã đọc và nhãn liên kết tường minh. Nếu những câu đó đổi, cả `translation_batches.py status` và `translation_review.py coverage` loại lần duyệt phụ thuộc khỏi coverage. Chỉ những lần duyệt mới từ packet có snapshot mới có thông tin phụ thuộc này; tool không tự dựng bằng chứng cho lịch sử cũ. Nguồn trống được giữ pending để phân loại thủ công, không tự tạo bản dịch.

## 4. Tiếp tục và đo tiến độ

Xuất status ra tên mới mỗi lần; output đã tồn tại không bị ghi đè. `pending_outside_plan` lớn hơn 0 nghĩa là có nhãn mới hoặc lần duyệt ngoài kế hoạch đã hết hiệu lực: lập plan mới khi điều phối lại. `contract_changed: true` yêu cầu lập plan mới. Tool đếm duy nhất theo file/label và hash hiện tại; số nhãn đã sửa, có tiếng Việt, có ledger duyệt, và đã nghiệm thu thiết bị là các chỉ số khác nhau.

Chưa đo tốc độ AI duyệt với tool mới. Lợi ích được triển khai là bớt thao tác gom nguồn/ngữ cảnh, phân việc trùng file, và duyệt lại câu chưa đổi. QA ngữ nghĩa, QA nhị phân, build 11 archive và nghiệm thu thiết bị vẫn theo `TRANSLATION_WORKFLOW.md`.

## Kiểm tra tool

```sh
python3 -B -m unittest discover -s tools/tests -p 'test_translation*.py'
```

Fixture tạm kiểm quyền sở hữu file trong plan, ngữ cảnh/nhánh thay đổi, hợp đồng đổi, tag sai, thiếu approval, ghi ledger cho câu không cần sửa và từ chối packet không hợp lệ trước khi ghi. Không thay đổi bản dịch game thật trong các test này.
