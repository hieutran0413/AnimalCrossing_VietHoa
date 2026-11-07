# Quy trình hiệu đính và phát hành bản dịch

## 1. Xác định nguồn và trích xuất

Giữ `raw/` làm nguồn đối chiếu, chỉ sửa `dst` trong `translated/`. Ghi phiên bản game và hash archive gốc trong bằng chứng phát hành. Không suy luận vùng nguồn từ tên thư mục: hiện có JSON trong `raw/*_USen` mang metadata `EUen`. Khi khác vùng, kiểm chứng nhãn và nội dung với nhị phân đúng phiên bản trước khi duyệt. `build_archive.py` bắt buộc dùng archive vanilla đích, không lấy mod làm nguồn dự phòng.

Đếm dữ liệu hiện tại thay vì dùng số cố định:

```sh
python3 tools/translation_review.py coverage --out workbench/translation_drafts/coverage.json
```

`context_reviewed` chỉ tính nhãn có bằng chứng và hash khớp câu nguồn, câu dịch, hợp đồng hiện tại. Sổ mới chưa nhập bằng chứng cũ nên số 0 không có nghĩa là chưa từng sửa bản dịch. Sửa nguồn, bản dịch hoặc hợp đồng làm lần duyệt trước hết hiệu lực.

## 2. Gom câu nghi vấn và chuẩn bị ngữ cảnh

```sh
python3 tools/translation_review.py scan --out workbench/translation_drafts/suspects.json
python3 tools/translation_review.py prepare \
  --file TalkSys_USen/SYS_Get_Fish.msbt.json --label Fish_00328 \
  --out workbench/translation_drafts/fish-review.json
```

Scanner chỉ tạo ứng viên; không kết luận lỗi hoặc thay văn bản. Duyệt cả nhãn chưa được scanner chọn để đạt độ bao phủ toàn game. Có thể lặp `--label` để chọn chính xác nhiều nhãn. Packet chứa nguồn từ `raw/`, bản dịch hiện tại, câu lân cận và toàn bộ hợp đồng. Lân cận trong file chỉ là vị trí lưu trữ, chưa chứng minh mạch thoại. Dùng thông tin scene, nhánh lựa chọn hoặc quan sát game để giải quyết chỗ mơ hồ. Tool chạy offline; người/AI đọc packet và viết `proposal` theo từng nhãn.

## 3. Hiệu đính và ghi bằng chứng

Điền `proposal`, `reviewer`, `speaker`, `listener`, `situation`, `context_evidence`, `notes`. Chỉ đặt `approved: true` sau khi đã đối chiếu ngữ cảnh và ma trận nhân vật. Không ép persona chỉ từ thư mục, đặc biệt file nhiều người nói hoặc `dod`. Thành ngữ được chuyển theo nghĩa, tác dụng và giọng nhân vật; ví dụ trong hợp đồng không phải bảng thay chuỗi cố định.

```sh
python3 tools/translation_review.py validate workbench/translation_drafts/fish-review.json
python3 tools/translation_review.py apply workbench/translation_drafts/fish-review.json
```

`apply` chỉ ghi đúng nhãn trong packet đã duyệt. Toàn packet phải qua kiểm tra trước khi ghi. Chặn nhãn trùng/lạ, nguồn hoặc bản dịch đã đổi, hợp đồng đã đổi, thiếu ngữ cảnh và sai tag. Ghi bằng chứng vào `docs/quality/translation_review_ledger.json`. Tool không tự tạo bản dịch hoặc tự xác nhận chất lượng ngữ nghĩa; người hiệu đính chịu trách nhiệm nội dung và bằng chứng.

## 4. Kiểm tra và đóng gói

Chạy QA hai vòng n+1, n+2 trên cùng snapshot, lưu báo cáo và hash đầu vào. Delta = 0 chỉ chứng minh kết quả ổn định; từng tiêu chí bắt buộc cũng phải đạt. Dòng báo lỗi ngoài bảng tổng kết phải được giải quyết, không bỏ qua vì bảng ghi đủ điểm.

`build_archive.py` chặn JSON hỏng, nhãn trùng/lạ và khác danh sách tag với nguồn nhị phân đích. So sánh tag giữ nguyên số lượng, hex và thứ tự; không bảo đảm vị trí ngữ nghĩa hoặc phạm vi hiển thị đúng. Không dùng `assert` cho chốt tag. Build đọc ngược từng MSBT, SARC và Zstd; chỉ thay file output sau khi đối chiếu thành công. Không tự `.strip()` câu dịch.

Build đủ 11 archive theo AGENTS.md, dừng khi bất kỳ archive nào lỗi. Sau đó chạy `patch_rstc.py`, xác minh buffer và staging chính xác từ cùng lần build. Không deploy output cũ còn sót sau build lỗi. Lưu manifest hash của 11 archive và RSTC để truy được đúng bản phát hành.

## 5. Nạp và nghiệm thu trên thiết bị

Theo [pipeline Việt hóa, build và iPhone](ACNH_V5_BUILD_IPHONE.md) để tạo staging, sao lưu, chép và đọc ngược file. `deploy_to_iphone.py` hiện dùng `/tmp/staging_romfs_mod` và `Documents/mods` cố định, không đối chiếu hash với bản build; không dùng nó cho pipeline v5 cho đến khi khắc phục. Copy thành công chỉ xác nhận truyền file. Mở các tình huống đã sửa để kiểm tra tên động, màu, ngắt nhịp, xuống dòng, nhánh lựa chọn và giọng nhân vật. Ghi trường hợp chưa xem được là chưa xác minh.

Thay đổi chỉ ở tool/tài liệu dùng fixture và kiểm tra tool; không cần rebuild/deploy dữ liệu game chưa thay đổi. Các script hiệu đính cũ phải được đọc trước khi chạy; không dùng script thay đại từ hàng loạt.
