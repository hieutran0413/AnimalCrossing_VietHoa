# Audit tool dịch qua Gateway — 2026-11-06

Phạm vi: gọi API, chờ quota, sửa batch, dữ liệu context, bảo toàn tag/glyph, cập nhật checkpoint và dừng worker. Đọc thêm đường chọn key/model của Gateway. Không sửa trực tiếp dữ liệu CSV đang dịch.

## Phát hiện và sửa

1. Batch giữ các câu đạt trong worker trong lúc sửa câu lỗi. Khi lỗi xác thực hoặc ngắt lệnh, kết quả này có thể chưa tới checkpoint. Thêm hàng đợi kết quả; chỉ luồng chính cập nhật CSV, gom lại hàng đợi sau khi dừng worker.
2. Ghi lại toàn bộ CSV định kỳ khi không có dữ liệu mới. Chỉ ghi định kỳ nếu dirty; vẫn lưu lúc bắt đầu/kết thúc. Giữ thao tác ghi tạm + fsync + replace và flock.
3. 429 ngắn lặp lại gây gọi liên tục. Dùng thời hạn chờ chung và backoff tăng dần tối đa 60s; Retry-After dài hơn vẫn được tôn trọng, không giới hạn số lần chờ quota.
4. ConnectionResetError và phản hồi bị cắt ở tầng HTTP chưa đi qua retry mạng. Thêm ConnectionError và IncompleteRead vào nhóm retry hữu hạn.
5. Kiểm tra tag cho phép payload hex có số ký tự lẻ. Từ chối tag thiếu byte trước khi nhận nháp; chuỗi chỉ gồm tag hợp lệ được sao chép nguyên trạng, tránh request dịch không cần thiết.
6. Cập nhật nháp xóa speaker/listener/situation/context_evidence có sẵn. Giữ các trường bối cảnh; reset người duyệt khi bản dịch thay đổi.
7. Metadata prompt bị đổi trước khi xác minh checkpoint bất biến. Chuyển cập nhật metadata sau kiểm tra nguồn/thứ tự/nhãn và trường bất biến.
8. Nhóm sửa từng câu gây nhiều request. Duy trì hai lượt sửa nhóm tối đa 10 câu; hồi quy kiểm tra trường hợp 30 câu lỗi cần 7 request khi các phản hồi JSON hợp lệ.
9. Không có báo cáo tiến độ khi đang đợi. Thêm dòng số câu đạt, tốc độ trong lượt chạy và số batch đang xử lý/chờ mỗi phút.
10. Prompt chứa quy trình duyệt/build/phát hành không phục vụ sinh bản dịch. Chỉ gửi phần điều khoản dịch, ma trận, thuật ngữ và thành ngữ (mục 1–4), cùng hướng dẫn/context từng câu.

## Kiểm chứng

- 12 kiểm tra Gateway/recovery Python đạt.
- 9 kiểm tra ownership/batch integration đạt.
- Có hồi quy cho chờ quota liên tiếp, ngắt chờ, reset kết nối, khôi phục JSON, bảo toàn ID, tag/glyph, nhóm sửa giới hạn request, tiếp tục checkpoint, giữ metadata và lưu câu đạt trước lỗi xác thực ở lượt sửa.
- Diff không có lỗi whitespace.

## Giới hạn

Chưa đo tốc độ đầu cuối bằng quota Google thực. Không thể suy giảm thời gian tương ứng với số request giảm; thiếu quota vẫn giới hạn thông lượng. Kết quả vượt kiểm tra kỹ thuật vẫn là nháp, không chứng nhận đúng ngữ nghĩa. Dữ liệu bối cảnh có sẵn có thể cũ và phải đối chiếu nguồn. Phiên bản mã đang chạy không tự nạp thay đổi trên đĩa.
