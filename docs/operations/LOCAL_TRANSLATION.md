# Dịch bằng AI local, không dùng API trả phí

`tools/local_translate.py` thực sự tạo bản dịch tiếng Việt bằng model trên máy qua Ollama. Python dùng thư viện chuẩn, không cần pip hay API key. Không có cloud fallback. Tool chỉ kết nối HTTP loopback, bỏ qua proxy/redirect, chặn tên model cloud và metadata model dùng máy chủ từ xa. Chạy Ollama với `OLLAMA_NO_CLOUD=1` để tắt cloud tại cả phía runtime.

## Cài một lần

```sh
brew install ollama
```

Mở Terminal thứ nhất, chọn thư mục chứa weights ngoài Git rồi chạy server:

```sh
export OLLAMA_MODELS="/Volumes/My Data/Development/Games/models/ollama"
OLLAMA_NO_CLOUD=1 OLLAMA_HOST=127.0.0.1:11434 ollama serve
```

Giữ Terminal này mở trong khi dịch; Ctrl+C để dừng server. Không bắt buộc cài service tự khởi động. Model tải lần đầu cần Internet và dung lượng đĩa; sau khi tải, dịch chạy local. Mặc định Qwen3 4B để bắt đầu nhẹ hơn; có thể tải Qwen3 14B (khoảng 9,3 GB weights) rồi truyền `--model qwen3:14b`. RAM thực tế còn cần context và runtime. Chưa coi lựa chọn model là bảo đảm chất lượng tiếng Việt; thử batch nhỏ trước.

Trong Terminal thứ hai:

```sh
ollama pull qwen3:4b
cd "/Volumes/My Data/Development/Games/Switch2Apple/external/AnimalCrossing_VietHoa"
python3 -B tools/local_translate.py doctor
```

Tài liệu giao thức: [Ollama chat](https://docs.ollama.com/api/chat), [model metadata](https://docs.ollama.com/api/show), [tắt cloud](https://docs.ollama.com/faq#how-do-i-disable-ollamas-cloud-features).

## Dịch thử, sau đó chạy phạm vi lớn

```sh
python3 -B tools/local_translate.py run \
  --scope LayoutMsg_USen/Interior.msbt.json \
  --label 0031 --label 0052 --mode all \
  --batch-size 2 --out workbench/local_translation/interior-local
```

Lệnh trên tạo đề xuất, chưa đổi `translated/`. Tag, ký tự PUA và khoảng trắng sát chúng được che bằng mã `[[KEEP_0000]]` khi model đọc nguồn. Model chỉ trả các đoạn chữ `parts` theo khóa s0/s1/... tương ứng từng đoạn nguồn; schema ràng buộc đúng bộ khóa theo nhãn. Tool tự ghép tag/glyph nguyên gốc vào giữa và kiểm lại. Đoạn nguồn rỗng không được tự thêm chữ, đoạn có chữ không được bỏ trống. Model không cần sao chép mã kỹ thuật. Vẫn phải kiểm phạm vi highlight và nghĩa giữa các đoạn trên thiết bị. Tool không thay đại từ bằng regex. Mỗi đề xuất có speaker/listener/situation/context_evidence do model cung cấp; đó là căn cứ model tự báo, chưa phải xác nhận thực tế.

Chạy theo archive, lưu batch để chạy tiếp:

```sh
python3 -B tools/local_translate.py run \
  --scope TalkSNpc_USen --mode unreviewed --limit 100 \
  --out workbench/local_translation/snpc-100
```

- `--mode missing`: chỉ dst rỗng. `unreviewed` (mặc định): bỏ qua nhãn có hồ sơ duyệt còn hiệu lực. `all`: dịch lại mọi nhãn được chọn, kể cả câu đã duyệt. Luôn giữ nguyên nguồn raw.
- `--limit 20` là mặc định; `--limit 0` xử lý hết scope. Nguồn rỗng hoặc chỉ có tag/glyph không được gửi đi dịch. File/archive là đường dẫn bên trong translated/, không phải glob. `--label` lặp lại chỉ dùng khi scope là một file.
- Mặc định batch 4, ngữ cảnh lân cận 2 nhãn, context 32.768, output tối đa 4.096 token, một lần thử lại. Tất cả token này được xử lý bởi model local, không gửi tới dịch vụ tính phí.
- Model nhận nguồn từ raw, ngữ cảnh lưu trữ (nguồn và dst lân cận), metadata archive và toàn bộ hợp đồng. Dst của nhãn đang dịch chỉ dùng làm snapshot để chặn ghi đè dữ liệu đã đổi, không gửi làm đáp án mẫu. Các nhãn lân cận không chứng minh cùng nhánh thoại. `needs_context` là kết quả hợp lệ khi chưa đủ căn cứ; giữ pending, không tự áp.
- Các batch gọi tuần tự. Ctrl+C rồi chạy lại đúng lệnh, cùng `--out`: dùng lại cache hợp lệ. Cùng nguồn/dst/ngữ cảnh, hợp đồng, prompt, model digest, runtime và tham số mới được tái sử dụng. Đổi dữ liệu/tham số thì dùng thư mục output mới; không áp giữa chừng lúc đang generate.
- `run.json` giữ cấu hình và tổng số translated/needs_context/failed/cached_batches; `drafts/*.json` chứa từng nhãn trước/sau và lý do; `cache/` giữ phản hồi đã kiểm. Exit 0: hoàn thành, có thể còn needs_context. Exit 2: có batch lỗi. Exit 1: lỗi cấu hình/nguồn/runtime; exit 130: người dùng dừng.
- Thiếu model/server thì báo lỗi, không tải model hay chuyển sang cloud tự động. Timeout có thể tăng bằng `--timeout`; output bị cắt thì giảm batch hoặc tăng `--num-predict`. Bộ ước lượng context không phải tokenizer chính xác; không nhét cả archive vào một request.

## Áp bản dịch tự động sinh

Xem các đề xuất trong `drafts/`, sau đó:

```sh
python3 -B tools/local_translate.py apply workbench/local_translation/interior-local
```

Lệnh này chấp nhận các đề xuất `translated` trong run, bỏ qua `needs_context` và batch lỗi. Với run chỉ chứa một file, có thể thêm `--label 0031` để áp riêng nhãn đó. Nếu đã áp một phần, không áp lại run cũ; tạo run mới vì snapshot đã đổi.

Tool kiểm toàn bộ file trước lần ghi đầu tiên: nguồn/dst/ngữ cảnh và hợp đồng phải còn khớp, label thuộc kế hoạch, tag/glyph hợp lệ. Sau đó ghi atomically từng JSON, giữ bản gốc tại `backups/` trong thư mục run và lưu `applied.json`. Không tự build/deploy hoặc commit bản dịch. Apply nhiều file không phải giao dịch nguyên khối; lỗi I/O giữa chừng có thể để lại một số file đã áp, xem backup/journal trước khi khôi phục. Không chạy agent/tool khác sửa cùng corpus trong khi apply.

**Không ghi `context_reviewed` vào ledger**: dịch AI tự động khác việc nghiệm thu. Những hồ sơ cũ có dst đổi tự hết hiệu lực theo checker hiện có. Nếu cần ghi nhận đã duyệt, dùng quy trình translation_review/translation_batches với căn cứ riêng từng nhãn.

Nguồn raw hiện có một số khác biệt với vanilla đích (xem audit 2026-11-01). Tool không tự chọn lại vùng hoặc phiên bản nguồn. Trước phát hành vẫn cần kiểm nguồn nhị phân, build, RSTC và chạy thử trên thiết bị; tag/glyph đúng không chứng minh nghĩa hoặc layout đúng.

## Kiểm thử tool

```sh
python3 -B -m unittest discover -s tools/tests -p 'test_*translate*.py'
python3 -B -m unittest discover -s tools/tests -p 'test_translation*.py'
```

Fixture dùng HTTP server loopback giả lập Ollama, không dùng model/API có phí và không sửa corpus game.

## Kiểm chứng ngày 2026-11-01

- 43 test trong `tools/tests` đạt, gồm 20 test local translator và 23 test review/batch/build hiện có.
- Máy M1 Max 32 GB: Ollama 0.40.13, Qwen3 4B Q4_K_M, digest `359d7dd4bcdab3d86b87d73ac27966f4dbb9f5efdfcc75d34a8764a09474fae7`; server báo cloud disabled, model chạy 100% GPU, khoảng 5,3 GB runtime với context 32K.
- Pilot model thật trên Interior:0031/0052 và AmiiboTouchGuideL:0101: tạo đủ 3 đề xuất, qua kiểm tag/glyph, không áp vào game. Bản cuối đã giữ glyph sau chữ “Quay” và phạm vi thẻ màu quanh “điểm tiếp xúc NFC”. Hai nhãn Interior khoảng 8,55 giây; Amiibo khoảng 20,42 giây khi thay prompt. Đây là smoke test hẹp, không phải benchmark toàn game hoặc nghiệm thu văn phong/thiết bị.
- Chạy lại đúng run Interior dùng cache, không yêu cầu model sinh lại. Draft/cached response chỉ nằm local trong workbench/local_translation (Git ignore).
- Metadata speaker/context_evidence là suy luận của model: pilot còn gán hướng dẫn UI là NPC và mô tả vị trí câu lân cận thiếu chính xác. Không nhập các suy luận này thành bằng chứng duyệt trong ledger.
