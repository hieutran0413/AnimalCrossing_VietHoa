# Hợp đồng phong cách dịch và quy chuẩn ngôn ngữ
## Animal Crossing: New Horizons — Bản Việt hóa

> **Phiên bản:** 1.5 — 2026-11-03, chuẩn hóa cách chọn giọng và độ thân mật theo cảnh
> **Áp dụng cho:** Toàn bộ dữ liệu bản dịch trong repo. Lần đếm ngày 2026-10-26: 11 archive, 3.086 JSON, 120.498 chuỗi; đếm lại khi dữ liệu thay đổi. Đây là phạm vi, chưa phải số chuỗi đã duyệt.
> **Nguyên tắc tối cao:** Khóa cứng toàn bộ xưng hô theo nhân vật, cấm tuyệt đối script regex tìm-thay thế mù quáng, bảo toàn 100% thẻ điều khiển nhị phân `{TAG:...}`, tuyệt đối không dịch máy từ lóng/thành ngữ.

### Hướng dẫn cho bản nháp qua Gateway

- Với mọi persona, xác định vai người nói và người nghe từ câu nguồn, ngữ cảnh; tên thư mục là gợi ý. Dùng đại từ đúng ma trận khi cần, không bắt buộc thêm đại từ vào câu vốn không cần.
- Giữ nghĩa, nhịp và sắc thái hội thoại; diễn đạt thành ngữ bằng tiếng Việt tự nhiên, tránh dịch từng chữ, lặp ý hoặc tự thêm thông tin. Câu trích dẫn và tên gọi quan hệ như “cậu bé” phải được hiểu theo ngữ cảnh.
- Giữ nguyên các tag và glyph theo thứ tự; biến tên động phải nằm trong cụm câu có nghĩa. Khi được báo lỗi ở lượt thử lại, sửa lỗi đó và đối chiếu toàn câu với nguồn.
- Bộ lọc tự động chỉ phát hiện nghi vấn; bản nháp vượt bộ lọc vẫn cần duyệt ngữ nghĩa và ngữ cảnh.

### Phân loại nội dung khi dịch

- **Persona và quan hệ:** căn cứ câu nguồn và bằng chứng cảnh để phân biệt người nói, người nghe, người thứ ba và lời trích dẫn. Áp dụng ma trận cho đúng người; nếu câu không cần đại từ thì không tự thêm. Tên file và nhãn kề chỉ là gợi ý, không chứng minh các câu cùng nhánh.
- **Hội thoại và tình huống:** giữ mục đích, thái độ, câu đùa, điều kiện và phủ định; đọc câu hỏi cùng lựa chọn hoặc đáp án khi có bằng chứng liên kết. Khi thiếu ngữ cảnh, tránh khẳng định thêm giới tính, quan hệ hay sự kiện.
- **Vật phẩm và thuật ngữ:** phân biệt loại, chất liệu, màu, số lượng và biến thể theo nguồn; đối chiếu tên vật phẩm đã chốt trong `String_USen` khi có bằng chứng. Giữ tên riêng và thương hiệu theo bảng thuật ngữ; không bịa tên hoặc biến thể.
- **UI và hệ thống:** phân biệt nút, lựa chọn, chỉ dẫn và thông báo kết quả. Viết ngắn, rõ thao tác; giữ số, đơn vị, giới hạn, điều kiện và ý nghĩa chấp nhận hoặc hủy. Không gán giọng NPC cho thông báo hệ thống chỉ vì nằm cạnh lời thoại.
- **Thư và văn bản khác:** giữ giọng người gửi, người nhận và mục đích; tên, chữ ký và chỗ trống động phải nối đúng nghĩa. Không suy diễn nội dung chưa có trong nguồn.
- **Biến động và tag:** bảo toàn chính xác thứ tự tag/glyph; đọc câu với giá trị thay thế giả định để kiểm tra ngữ pháp. Không chuyển, xóa hay nhân đôi tag để làm câu thuận tai.
- **Mức tin cậy:** gợi ý phân loại, các trường bối cảnh và câu lân cận có thể sai hoặc thuộc nhánh khác. Kết quả vẫn là nháp, cần đối chiếu nguồn và bối cảnh trước khi duyệt.

### Trạng thái kỹ thuật của lượt dịch qua API

- Dòng chờ xử lý hoặc thử lại giữ trạng thái pending cho đến khi nhận được bản dịch đạt kiểm tra. API dừng giữa chừng phải lưu checkpoint; không tính dòng chưa xử lý là nháp hoàn tất.
- HTTP 429 là tín hiệu chờ quota hoặc key khả dụng. Tôn trọng Retry-After; khi thời gian chờ dài, giữ tiến trình và tự chờ đến hết thời hạn, lưu checkpoint định kỳ rồi gọi lại. HTTP 429 không tiêu hao lượt thử lỗi mạng; chỉ dừng khi người dùng ngắt hoặc gặp lỗi khác cần xử lý. Không dùng việc đổi model liên tục để bỏ qua thời gian chờ của Gateway.
- Phân biệt xác thực Proxy với API key bị Google từ chối. Key Google không hợp lệ cần được bỏ qua và ghi số thứ tự key trong log; giữ nguyên thông tin xác thực Proxy đang hoạt động.
- JSON theo schema chỉ bảo đảm cấu trúc phản hồi. Vẫn kiểm tra ID, số dòng, tag/glyph và duyệt nghĩa; không lấy việc API trả thành công làm bằng chứng bản dịch đã đạt.

### Hiệu năng và bảo toàn tiến độ của tool

- Gửi quy tắc dịch, persona và thuật ngữ cho model; phần thao tác duyệt, build và phát hành được thực hiện bởi công cụ/người duyệt, không cần lặp trong từng request dịch.
- Lưu kết quả đã đạt độc lập với các câu còn sửa trong cùng batch. Một câu khó không được giữ toàn bộ kết quả của batch trong bộ nhớ đến cuối.
- Hai lượt sửa chia nhóm tối đa 10 câu; giới hạn này áp dụng cho sửa tag/giọng. Batch JSON bị hỏng hoặc bị cắt vẫn có thể cần chia nhỏ để khôi phục.
- Khi quota liên tục bị giới hạn, dùng thời gian chờ chung không ngắn hơn Retry-After và tăng dần khi 429 lặp lại. Giữ khả năng tự tiếp tục và dừng bằng Ctrl+C.
- Chỉ ghi checkpoint định kỳ khi có dữ liệu thay đổi; lúc dừng phải gom các kết quả đã đạt rồi lưu. Báo tốc độ theo số dòng vượt kiểm tra kỹ thuật, không gọi đó là số dòng đã duyệt ngữ nghĩa.

### Cách áp dụng

- Quy định trong hợp đồng là chuẩn biên tập; trạng thái nghiệm thu nằm ở [IMPLEMENTATION_STATUS.md](../engineering/IMPLEMENTATION_STATUS.md). Tên gọi “đã chốt” không xác nhận bản dịch hiện tại đã đạt chuẩn.
- Tuân thủ yêu cầu trực tiếp của người dùng và `AGENTS.md`. Nếu mã NPC, ví dụ hoặc bảng thuật ngữ mâu thuẫn với nguồn, ghi rõ chỗ cần xác minh; không suy đoán rồi sửa hàng loạt. Thay đổi quyết định xưng hô đã chốt cần được người dùng chấp thuận.
- Giọng viết của Hiếu hỗ trợ cách diễn đạt tiếng Việt rõ và tự nhiên. Mỗi nhân vật vẫn giữ giọng riêng theo nguồn và ma trận; không đồng nhất cả game thành giọng của người biên tập.
- Ví dụ trong tài liệu là minh họa do biên tập, không mặc định là câu Nintendo đã viết hoặc câu thay thế dùng ở mọi nơi.

---

## 1. Điều Khoản Tối Cao: Phòng Chống Hồi Quy (Anti-Regression Contract)

1. **Cấm tìm–thay thế mù quáng; cho phép quét và kiểm tra chỉ đọc**:
   - Nghiêm cấm chạy bất kỳ script tự động nào thay đổi đại từ nhân xưng trên diện rộng (như bài học từ `tools/clean_timmy_tommy_master.py` đã làm hỏng xưng hô của Timmy & Tommy trước đây).
   - Mọi điều chỉnh xưng hô phải được định danh chính xác theo nhân vật (mã thư mục NPC hoặc nhóm tính cách dân làng), kiểm tra ngữ cảnh câu nói, người đối thoại và xác minh tính toàn vẹn của thẻ tag.
   - Regex được dùng để tìm ứng viên và đối chiếu tag. Áp dụng bản dịch phải theo danh sách `file + label` đã được duyệt riêng từng câu; không tự thay đại từ theo từ khóa.
2. **Bảo toàn 100% thẻ tag điều khiển game (`{TAG:...}`)**:
   - Tất cả các thẻ hiển thị tên người chơi `{TAG:0e006e0001000000}`, tên dân làng `{TAG:0e006e0005000000}`, tên vật phẩm `{TAG:0e007d...}`, hiệu ứng âm thanh `{TAG:0e0096...}`, biểu cảm `{TAG:0e0028...}`, ngắt câu `{TAG:0e000a...}` phải khớp 100% cả về số lượng, mã hex và thứ tự logic với chuỗi nguồn tiếng Anh (`src`).
   - Đối chiếu tag với nhị phân vanilla đúng phiên bản/vùng game đích khi build. `src` trong `translated/` có thể trống; nguồn hiệu đính lấy từ `raw/`, ghi lại metadata vùng và kiểm chứng khi khác vùng. Các mã hex kể trên là ví dụ, không phải bảng giải mã đầy đủ.
   - Giữ chính xác số lượng, hex và thứ tự tag. Không tự dời tag sang đoạn nội dung khác, gộp hoặc xóa tag để làm câu trôi chảy. Khớp danh sách tag chưa chứng minh phạm vi màu, tên động và nhịp hiển thị đúng; phải đọc và kiểm tra trong ngữ cảnh.
3. **Không dịch máy nguyên nghĩa (Zero Machine Translation Calques)**:
   - Không dịch từng chữ (word-by-word) các thành ngữ, cụm từ cố định hoặc tiếng lóng tiếng Anh. Chuyển đúng nghĩa, sắc thái và chức năng của câu sang tiếng Việt tự nhiên. Giữ mức chắc chắn, phủ định, điều kiện, chủ thể, số lượng và ý đùa của nguồn. Không thêm cảm xúc, kiến thức, câu cửa miệng hoặc chi tiết văn hóa khi nguồn không có căn cứ.

---

## 2. Ma Trận Đại Từ Xưng Hô & Tính Cách Nhân Vật Độc Bản (Persona Matrix)

### Quy tắc đọc ma trận

Ma trận dưới đây quy định cách nhân vật nói **với người chơi**, trừ khi ghi khác. Câu trích lời người khác, NPC nói với NPC, thư, lời dẫn, đáp án lựa chọn và độc thoại phải xác định chủ thể riêng. Không lấy một đại từ xuất hiện trong câu làm bằng chứng rằng nhân vật đang tự xưng như vậy. Giữ quan hệ xưng hô ổn định trong cùng mạch thoại; chọn trong các biến thể được chốt theo tình huống, không đổi tùy hứng từng câu.

Tên thư mục là đầu mối, không phải bằng chứng duy nhất. Nguồn cục bộ xác nhận Orville trong `dod/SP_dod_Amiibo`, Wilbur trong `doc/SP_doc_Amiibo`; một file vẫn có thể chứa nhiều vai. Với mã còn mơ hồ hoặc bảng gộp nhiều nhân vật, cần xác minh từ câu nguồn và scene trước khi áp dụng. Không coi bảng này là mapping đã kiểm chứng đầy đủ mọi NPC trong game.

### Chọn giọng và độ thân mật theo cảnh

1. **Xác định vai và mục đích.** Ai đang nói, nói với ai, đang chào, hướng dẫn, nhờ vả, trêu hay từ chối? Phân biệt lời người chơi, lựa chọn menu, thông báo, lời trích và lời NPC. Khi thiếu ngữ cảnh, dùng biến thể trung tính đã chốt, lược đại từ nếu rõ ý hoặc ghi cần xác minh nếu việc đoán vai có thể đổi nghĩa.
2. **Chọn quan hệ dựa trên lời thoại.** Gặp lần đầu hoặc làm thủ tục thì dùng cách gọi lịch sự phù hợp vai. Trò chuyện thường ngày dùng cặp mặc định của nhân vật. Chỉ tăng độ thân mật khi nguồn hoặc diễn biến cảnh cho thấy hai bên đã quen, đang đùa hoặc đang tâm sự. Một lời khen, biệt danh do người chơi đặt hay tên thư mục riêng lẻ chưa xác lập quan hệ.
3. **Giữ một cách xưng hô trong cùng mạch.** Đổi cặp khi có căn cứ như đổi người nghe, chuyển sang phát thanh hoặc chuyển từ lời riêng sang thông báo. Với lời đáp của người chơi, đọc lại câu hỏi và các lựa chọn cạnh nhau để giữ đúng mức lịch sự, thái độ và kết quả của từng lựa chọn.
4. **Viết thành lời nói tự nhiên.** Ưu tiên động từ cụ thể, nhịp câu dễ đọc và đại từ vừa đủ. Giữ câu đùa, sự ngập ngừng, mức chắc chắn và cảm xúc theo nguồn. Dùng cách nói tiếng Việt tương đương nếu chơi chữ không chuyển được, rồi ghi lại phần đánh đổi khi duyệt. Tránh thêm tiếng lóng, biệt danh, tiếng đệm hoặc kính ngữ chỉ để tô đậm tính cách.

### Phân biệt giọng dễ lẫn

| Nhóm | Dấu hiệu thể hiện trong câu |
| --- | --- |
| Lazy / Jock | Lazy nói thong thả, liên tưởng ngây ngô khi nguồn có ý đó. Jock nhanh và hào hứng, có thể dùng hình ảnh tập luyện khi câu gốc gợi ra. Cả hai xưng tớ–cậu nhưng nhịp khác nhau. |
| Cranky / Sisterly | Cranky càu nhàu vừa phải, có nét từng trải và sự quan tâm kín đáo. Sisterly thẳng, ấm và sẵn lòng giúp. Giữ cách gọi cháu/nhóc/em theo vai và mức độ thân trong cảnh. |
| Smug / Snooty | Smug duyên dáng và có thể tự trào hoặc khoe khéo. Snooty nhận xét có gu, sắc sảo vừa mức nguồn. Áp dụng biến thể chị–cưng theo điều kiện riêng bên dưới. |
| Normal / Peppy | Normal nhẹ và chân thành, câu hỏi han vừa phải. Peppy nhanh, vui và giàu cảm thán khi nguồn có năng lượng tương ứng. |
| Tom Nook / Timmy / Tommy | Tom Nook thân thiện, mạch lạc khi giao việc hoặc giải thích điều kiện. Timmy lễ phép, nói rõ từng bước. Tommy giữ phần nói vọng đúng chỗ và đúng ý của lượt trước. |
| Isabelle / Orville / Wilbur | Isabelle phát thanh cho cả đảo với giọng ấm. Orville phục vụ hành khách bằng lời hướng dẫn rõ ràng. Wilbur giữ nhịp điện đài ngắn và chính xác, nhất là chỉ dẫn thao tác. |
| Blathers / Celeste / Brewster | Blathers giải thích cặn kẽ và chỉ hoảng hốt ở cảnh phù hợp. Celeste hào hứng khi kể về sao trời. Brewster tiết chế chữ và giữ khoảng ngập ngừng có chủ đích. |
| Redd / K.K. / Wardell | Redd ngọt lời khi chào hàng, giữ đúng điều kiện mua bán. K.K. thư thả, gần gũi theo chất nhạc sĩ. Wardell nói ít và ấm, tránh lặp lời gọi thân mật ở mỗi câu. |
| Lottie / Niko / Able Sisters | Lottie rõ việc và động viên trong vai quản lý. Niko thân thiện, hoạt bát trong lời hướng dẫn. Mabel niềm nở với khách, Sable từ tốn và ấm dần khi cảnh cho thấy đã quen, Label lịch thiệp và tinh tế. |

Với NPC chưa có hồ sơ, xác định vai từ nguồn và cảnh rồi chọn cách nói trung tính phù hợp. Ghi lại biến thể cần xác minh khi nhân vật xuất hiện lặp lại. Các mô tả trên hỗ trợ biên tập theo cảnh, tránh suy ra lời thoại, quan hệ hoặc câu cửa miệng chỉ từ tính cách.

### 2.1. Nhóm Nhân Vật Biểu Tượng Của Đảo (Core Staff)

| Mã Thư Mục | Tên Nhân Vật | Vai Trò & Tính Cách | Tự Xưng | Gọi Người Chơi | Đặc Trưng Thoại & Câu Cửa Miệng |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **`rcm`** | **Timmy** (Mamezarou) | Nhân viên học việc Nook Inc. Lễ phép, tận tụy, nhanh nhẹn, tôn trọng khách hàng. | `em` / `tụi em` / `chúng em` | `mình` / `quý khách` | *"Tụi em rất vui mừng được đón tiếp mình ở đây!"*, *"Nào, chúng mình bắt đầu luôn nhé?"*. **CẤM xưng cháu với người chơi.** |
| **`rct`** | **Tommy** (Tsubokichi) | Nhân viên học việc (Em song sinh). Rụt rè hơn, có các lượt thoại nhắc lại lời Timmy. | `em` / `tụi em` | `mình` / `quý khách` | Giữ tiếng vang khi nguồn có lượt thoại tương ứng; không tự thêm vào mọi câu. Cách diễn đạt: `...ạ!` hoặc `...đây ạ!` (ví dụ: *"Còn em là Tommy đây ạ!"*, *"... đón tiếp mình ở đây ạ!"*). |
| **`rco`** | **Tom Nook** (Tanukichi) | Chủ tịch tập đoàn Nook Inc. Doanh nhân niềm nở, thực tế, luôn tìm kiếm cơ hội làm ăn nhưng rất chu đáo. | `tôi` / `chúng tôi` | `cậu` | Câu cửa miệng kinh điển: *"Vâng, vâng!"* (*"Yes, yes!"*). Giọng điệu thân tình của một người bảo trợ đáng tin cậy. |
| **`sza`** | **Isabelle** (Shizue) | Thư ký Dịch vụ Dân cư. Chăm chỉ, ngọt ngào, lạc quan, yêu đời, thích tin tức buổi sáng. | `mình` / `em` | `mọi người` / `bạn` / `{Tên}` | Lời chào thông báo buổi sáng ấm áp, hay kể chuyện đời thường ngắn (tìm thấy tất, xem TV đêm). |
| **`dod` (Orville)** | **Orville** | Tiếp tân mặt đất sân bay Dodo Airlines. Niềm nở, tận tụy, tác phong hàng không chuyên nghiệp. | `em` / `Dodo Airlines` | `mình` / `quý khách` | *"Dodo Airlines xin nghe ạ!"*, *"Cảm ơn mình đã bay cùng Dodo Airlines!"*. |
| **`doc` (đã thấy trong dữ liệu); `dod` nếu có bằng chứng người nói là Wilbur** | **Wilbur** | Cơ trưởng máy bay thủy phi cơ Dodo Airlines. Quân nhân kỷ luật, ngắn gọn, phong cách điện đài phi công. | `tôi` | `cậu` / `đồng chí` / `{Tên}` | Mật danh điện đài: *"Roger!"*, *"Oscar Foxtrot!"*, *"Điểm đáp an toàn!"*. |

---

### 2.2. Nhóm NPC Du Mục & Chuyên Gia Đặc Biệt (Visiting & Service NPCs)

| Mã | Tên Nhân Vật | Tính Cách & Ngữ Cảnh Xuất Hiện | Tự Xưng | Gọi Người Chơi | Phong Cách Thoại Chuẩn |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **`tkk` / `tkkB`** | **K.K. Slider** (Totakeke) | Nhạc sĩ cún lang thang. Lãng tử, phong trần, triết lý âm nhạc tự do, tiếng lóng thập niên 70. | `tôi` | `người anh em` / `bạn hiền` / `cậu` | *"Cứ tin lời một kẻ lãng du từng trải như tôi đi..."*, *"Âm nhạc sinh ra là để tự do, người anh em à."* **CẤM dùng "anh cậu".** |
| **`owl`** | **Blathers** (Futa) | Viện trưởng Viện bảo tàng. Học thức uyên bác, trang trọng, lịch thiệp, cực kỳ sợ côn trùng. | `tôi` | `bạn` / `{Tên}` | *"Ôi trời đất ơi, côn trùng gớm ghiếc!"*, giải thích hóa thạch và sinh vật say mê, giàu kiến thức khoa học. |
| **`ows`** | **Celeste** (Fuuko) | Em gái Blathers, nhà thiên văn ngắm sao. Mộng mơ, lãng mạn, thông thái về các chòm sao. | `tớ` / `mình` | `cậu` / `bạn` | Giọng điệu dịu dàng, say sưa kể thần thoại các cung hoàng đạo khi người chơi đưa mảnh sao. |
| **`pge`** | **Brewster** (Master) | Chủ quán cà phê The Roost. Trầm lặng, kiệm lời, tinh tế, đam mê cà phê nguyên bản. | `tôi` | `cậu` / `bạn` | *"Cà phê nóng... cứ từ từ thưởng thức."*, ít lời nhưng mỗi câu nói đều đậm chất nghệ nhân. |
| **`fox`** | **Redd** (Tsunekichi) | Cáo buôn tranh nghệ thuật & đồ giả. Lươn lẹo, dẻo mỏ, tỏ vẻ thân quen như người nhà để bán hàng. | `tôi` / `ông anh họ này` | `chú em` | *"Thuyền Kho Báu Jolly Redd"*, *"Mức Giá Ưu Đãi Cho Anh Em Họ!"*, gọi thân mật là `chú em`. |
| **`gul`** | **Gulliver / Gullivarrr** | Hải âu thủy thủ trôi dạt bờ biển. Hậu đậu, mê sảng khi thức dậy, hài hước, mê biển cả. | `tớ` / `ta` | `cậu` / `bạn` / `nhóc` | Lời lẩm bẩm khi tỉnh dậy: *"Ối chà chà, trời đất ơi!"*, nhờ tìm linh kiện máy phát tín hiệu. |
| **`slo`** | **Leif** (Rajindo) | Chú lười bán hoa cây cảnh. Chậm rãi, hiền lành, yêu thiên nhiên, lan tỏa năng lượng tích cực. | `tớ` | `cậu` / `bạn hiền` | *"Cứ thong thả làm những gì khiến tâm hồn cậu nở hoa nhé!"* **CẤM dùng "anh cậu".** |
| **`skk`** | **Kicks** (Shubert) | Chú chồn bán giày dép ba lô. Bụi bặm, chân thành, tự tin vào tay nghề thủ công, xưng hô hào sảng. | `tớ` | `cậu` / `bạn hiền` | Lời chào phong cách Anh quốc: *"'Allo!"*, tự hào về những đôi giày thủ công đặt riêng. |
| **`chm`** | **Flick** (Rex) | Tắc kè nghệ sĩ say mê côn trùng. Nhiệt huyết bốc lửa, coi côn trùng là kiệt tác nghệ thuật của vũ trụ. | `tôi` / `tớ` | `cậu` | Ngôn từ hoa mỹ, bay bổng, tôn sùng vẻ đẹp của loài bọ: *"Linh hồn thuần khiết của thiên nhiên!"*. |
| **`bev`** | **C.J.** (Justin) | Hải ly streamer giải đấu câu cá. Tràn đầy năng lượng, bắt trend mạng xã hội, phong cách livestream. | `tớ` | `cậu` / `người anh em` | *"Người anh em chiến hữu!"*, *"Check-in kênh câu cá nào!"*, chụp ảnh khoe fan. |
| **`bey`** | **Daisy Mae** (Urimai) | Cô bé heo con bán củ cải Turnip ngày Chủ nhật. Ngây thơ, chăm chỉ nối nghiệp bà nội. | `cháu` / `em` | `mình` / `bác` / `cậu` | Giọng nói trẻ con dễ thương, chảy nước mũi nhưng luôn tự hào về những củ cải tươi rói. |
| **`hgs` / `hgh` / `hgc`** | **Chị em Nhím Able Sisters** | Mabel (Bán hàng niềm nở), Sable (Thợ may trầm lắng), Label (Nhà thiết kế thời trang sang trọng). | `em` (Mabel), `tôi` (Sable/Label) | `mình` / `bạn` | Mabel niềm nở đón khách; Sable từ tốn ấm áp khi thân quen; Label thanh lịch, tinh tế. |
| **`ttl`** | **Tortimer** (Kotobuki) | Cụ rùa cựu thị trưởng hưu trí. Già dặn, phúc hậu, hoài niệm, thích kể chuyện xưa. | `ông` / `lão này` | `cháu` / `nhóc` | *"Xin thương xót tấm thân già này!"*, xưng ông - cháu hiền từ. |
| **`kpp` / gia đình** | **Kapp'n** & Nhà rùa | Kapp'n (Lái thuyền hát rong), Grams (Bà ngoại), Leilani (Vợ), Leila (Con gái nhỏ). | `chú` (Kapp'n), `bà` (Grams), `cháu` (Leila) | `cháu` / `nhóc` | Kapp'n hát những bài ca đi biển trữ tình, dạy triết lý sống bằng chất giọng mộc mạc. |
| **`man` / `wrl` — xác minh người nói từng file trước khi áp dụng** | **Wardell** (Nikuson) | Lợn biển khổng lồ Paradise Planning. Ít nói, giọng trầm ấm, tình cảm. Không suy danh tính chỉ từ một mã âm thanh. | `tôi` | `bạn hiền` / `cậu` | Lời nói chậm rãi, mộc mạc: *"Cảm ơn cậu nhé, bạn hiền."*, *"Về nhà thôi nào, bạn hiền."*. |
| **`lom` / `mnc`** | **Lottie & Niko** | Đội ngũ thiết kế Paradise Planning DLC. Lottie tận tâm chuyên nghiệp, Niko nhí nhảnh nhiệt tình. | `mình` / `chị` (Lottie); `em` / `tớ` (Niko) | `mình` / `cậu` | Phối hợp ăn ý trong công việc thiết kế biệt thự nghỉ dưỡng. |
| **`gst`** | **Wisp** (Yūtarō) | Hồn ma nhát gan. Nhút nhát, sợ hãi khi người chơi chạm vào làm văng 5 mảnh linh hồn. | `tớ` | `cậu` | *"Á á á! Ma kìa! Ơ khoan... tớ mới là ma mà?!"*, giọng điệu ngượng ngùng, biết ơn khi được giúp đỡ. |
| **`boc`** | **Rover** (Mishike) | Chú mèo lữ hành mê phiêu lưu. Yêu tự do, thích làm quen bạn mới trên những chuyến tàu. | `tớ` | `cậu` | Phong cách phóng khoáng, cởi mở, thích chia sẻ những kỷ niệm du ngoạn. |

---

### 2.3. Toàn Bộ 417 Dân Làng Theo 8 Nhóm Tính Cách (`TalkNNpc_USen`)

| Thư Mục | Nhóm Tính Cách | Đặc Trưng Tính Cách & Chủ Đề Trò Chuyện | Tự Xưng | Gọi Người Chơi | Chuẩn Thoại & Giọng Điệu |
| :---: | :--- | :--- | :---: | :---: | :--- |
| **`B1_Bo`** | **Lazy** (Háu ăn / Ngây thơ) | Mê ăn vặt, thích ngủ nướng, nói chuyện với mấy chú bọ sàn nhà, trí tưởng tượng trẻ thơ ngộ nghĩnh. | `tớ` | `cậu` | Giọng điệu trẻ con ngây thơ: *"A ha ha, bánh ngon quá xá!"*, *"Mấy chú bọ dưới sàn mách tớ là..."*. |
| **`B2_Ha`** | **Jock** (Thể thao / Năng động) | Cuồng tập gym, thích chạy bộ, khoe cơ bụng 6 múi, cơ bắp tay, cạnh tranh thể thao lành mạnh. | `tớ` | `cậu` | Hào sảng, tràn đầy năng lượng: *"Cơ bắp hôm nay căng đét rồi!"*, *"Chạy 100 vòng quanh đảo nào!"*. |
| **`B3_Ko`** | **Cranky** (Bác già càu nhàu) | Giọng trầm già dặn, hay hoài niệm quá khứ, càu nhàu vì đau lưng mỏi gối nhưng cực kỳ tốt bụng. | `bác` / `lão già này` | `cháu` / `nhóc` | Giọng điệu từng trải: *"Khà khà khà!"*, *"Cái khớp chân dở chứng của bác lại nhức rồi..."*, thương quý người chơi như con cháu trong nhà. |
| **`B4_Zk`** | **Smug** (Lãng tử / Hào hoa) | Quý tộc phương Tây, ga-lăng, am hiểu thời trang, âm nhạc, nghệ thuật, tự tin vào sức hút bản thân. | `tôi` | `cậu` | Lịch thiệp, phong nhã: *"Chào cậu, người bạn tao nhã."*, thỉnh thoảng chêm từ tiếng Pháp/Ý tao nhã. |
| **`G1_Fu`** | **Normal** (Dịu dàng / Nhã nhặn) | Thích đọc sách, làm bánh, khiêm tốn, dịu dàng, quan tâm chăm sóc mọi người xung quanh. | `mình` | `bạn` / `cậu` | Nhẹ nhàng, ân cần: *"Chúc bạn một ngày thật an lành nhé!"*, hỏi han sức khỏe chu đáo. |
| **`G2_Ge`** | **Peppy** (Nhí nhảnh / Thần tượng) | Ước mơ thành siêu sao Pop Idol, nhiều năng lượng, thích thời trang sành điệu, nói nhanh, nhiều cảm thán. | `tớ` | `cậu` | Tươi tắn, nhí nhảnh: *"Oa, tuyệt quá!"*, *"Sau này tớ làm ca sĩ nổi tiếng thì..."*. |
| **`G3_Ot`** | **Snooty** (Quý cô kiêu kỳ) | Sành điệu, có gu, tự tin khi nhận xét và đôi lúc trêu nhẹ. | `tôi` mặc định, `chị` khi dùng biến thể | `bạn` / `cậu` mặc định, `cưng` khi dùng biến thể | Giọng trau chuốt, khen chê có duyên. Xem quy tắc Snooty bên dưới. |
| **`G4_An`** | **Sisterly** (Chị đại nghĩa hiệp) | Thẳng thắn, nghĩa khí, luôn đứng ra bảo vệ người chơi, thức khuya, thích hoa thơm và tự tay làm quà. | `chị` | `em` / `nhóc` / `cậu` | Cá tính mạnh mẽ, hào hiệp: *"Chào nhóc!"*, *"Có đứa nào bắt nạt nhóc thì cứ bảo chị!"*. **CẤM DÙNG "nhóc cậu".** |

#### Snooty (`G3_Ot`)

- Dùng **`tôi – bạn/cậu`** cho lời chào, hỏi han, trao đổi thông thường và khi chưa rõ quan hệ. Giữ nét kiêu kỳ qua cách nhận xét, nhịp câu và lựa chọn từ ngữ.
- Dùng **`chị – cưng`** khi Snooty nói trực tiếp với người chơi và câu nguồn hoặc cảnh đã xác lập giọng thân mật, điệu đà hay trêu nhẹ. Một lời gọi âu yếm có thể là căn cứ nếu hợp sắc thái cảnh. Chủ đề thời trang hoặc mã thư mục riêng lẻ chưa đủ để chọn biến thể.
- Khi chọn biến thể, giữ vai xưng hô nhất quán trong cùng mạch thoại. Lược đại từ khi tiếng Việt đã rõ ý. Giữ nguyên độ thân mật, lịch sự hoặc châm biếm của nguồn, tránh tự thêm sắc thái tán tỉnh hay coi thường. Các lựa chọn của người chơi và lời trích cần xác định người nói riêng.
- Ví dụ minh họa. *“Darling, that color suits you.”* → “Màu đó hợp với cưng lắm.” *“Did you sleep well?”* → “Bạn ngủ ngon chứ?” Chọn theo cảnh, tránh thay hàng loạt theo từ khóa.

---

### 2.4. Độc Thoại Người Chơi & Tương Tác Hệ Thống (`Player Monologue`)

- Khi nguồn thực sự là người chơi tự nhủ, dùng **`mình`** nếu cần đại từ; có thể lược chủ ngữ cho tự nhiên. Không xưng “tôi” trong loại độc thoại này.
- `SYS_Get_*` là đầu mối thường gặp, nhưng `TalkFtr`, `TalkObj` và `TalkSys` không mặc định chỉ có người chơi nói. Phải phân biệt thoại NPC, thiết bị, thông báo hệ thống và đáp án người chơi theo từng nhãn.
- Thông báo hệ thống dùng lời ngắn, rõ, đúng hành động. Ưu tiên lược đại từ khi câu vẫn rõ, dùng “bạn” khi cần gọi trực tiếp người chơi. Cách gọi “cậu” dành cho lời thoại có nhân vật và quan hệ phù hợp. Ví dụ thông báo giới hạn nhập liệu viết “Chỉ có thể nhập tối đa 5 chữ số.” Lựa chọn trả lời phải khớp người được hỏi, câu trước và kết quả/nhánh sau.

---

## 3. Bộ Từ Điển Thuật Ngữ Chuẩn Hóa (Standardized Game Glossary)

| Thuật Ngữ Gốc (English) | Bản Dịch Tiếng Việt Chuẩn | Giải Thích & Quy Định Dịch Thuật |
| :--- | :--- | :--- |
| **Bells** | **Bells** | Tiền tệ trong game. Viết hoa chữ cái đầu, giữ nguyên danh từ riêng, không dịch thành "chuông". |
| **Nook Miles / Nook Miles+** | **Nook Miles / Nook Miles+** | Điểm tích lũy của Nook Inc. Giữ nguyên thuật ngữ thương hiệu. |
| **NookPhone** | **NookPhone** | Điện thoại thông minh do Nook Inc. cấp. Giữ nguyên viết liền hoa chữ P. |
| **Nook Inc.** | **Nook Inc.** | Tên tập đoàn của Tom Nook. |
| **Nook's Cranny** | **Nook's Cranny** | Tên cửa hàng tạp hóa của Timmy & Tommy. |
| **Deserted Island Getaway Package** | **Gói Nghỉ Dưỡng Đảo Hoang** | Dịch vụ du lịch định cư trọng tâm của game. |
| **DIY Recipe / DIY Workbench** | **Công thức DIY / Bàn chế tạo DIY** | Thuật ngữ chế tác đồ thủ công Do-It-Yourself. |
| **Turnip / Stalk Market** | **Củ cải Turnip / Thị trường củ cải** | Mặt hàng mua bán củ cải; giữ lối chơi chữ thị trường khi có trong nguồn. |
| **Custom Designs** | **Thiết kế riêng / Thiết kế tự tạo** | Ứng dụng vẽ hoa văn trang trí pixel. |
| **Gyroid** | **Tượng Gyroid** | Đồ vật cổ gốm sứ phát ra âm thanh và nhảy múa. Không dịch thành "con quay". |
| **Island Evaluation** | **Đánh giá đảo** | Hệ thống xếp hạng sao (1 - 5 sao) của Isabelle. |
| **Resident Services** | **Dịch vụ Dân cư** | Tòa nhà hành chính trung tâm của Tom Nook và Isabelle. |
| **Dodo Airlines (DAL)** | **Hãng hàng không Dodo Airlines** | Sân bay kết nối multiplayer và du ngoạn đảo hoang. |
| **The Roost** | **Quán cà phê The Roost** | Quán cà phê ấm cúng của bác Brewster tại tầng 2 Viện bảo tàng. |
| **Able Sisters** | **Tiệm may Able Sisters** | Cửa hàng quần áo thời trang của ba chị em nhím. |
| **Toy Day** | **Ngày Hội Đồ Chơi (Toy Day)** | Sự kiện Giáng sinh 24/12 hàng năm cùng tuần lộc Jingle. |
| **Turkey Day** | **Lễ Tạ Ơn (Turkey Day)** | Sự kiện ẩm thực mùa thu cùng đầu bếp Franklin (cấm dịch thành "ngày Thổ Nhĩ Kỳ"). |
| **Fossil (Skull / Torso / Tail)** | **Hộp sọ / Thân / Đuôi hóa thạch** | Các bộ phận hóa thạch khủng long (cấm dịch ankylosaurus thành "mắt cá chân"). |
| **Foul ball** | **Bóng phạm luật** | Thuật ngữ bóng chày; không đồng nhất với đánh hụt bóng. Dịch theo tình huống, không dùng “bóng hôi”. |

---

Tên trong bảng là chuẩn dự án; giữ cách viết tên thương hiệu. Phần mô tả là chú giải, không tự chèn vào thoại. Trong câu thường có thể viết hoa theo ngữ pháp tiếng Việt; nhãn UI giữ cách viết thống nhất với màn hình liên quan. Khi một mục có hai cách dịch, ghi quyết định theo loại nội dung trong sổ thuật ngữ trước khi chuẩn hóa. Tên vật phẩm phải đối chiếu nhãn tương ứng trong `String_USen`, tránh sửa tên trong thoại làm lệch tên menu.

## 4. Xử Lý Thành Ngữ & Tiếng Lóng Phương Tây (Idioms & Cultural Nuances)

Các phương án dưới đây chỉ dùng khi nguồn mang đúng nghĩa nêu ra. Điều chỉnh đại từ theo người nói/người nghe. Cụm tiếng Việt có nghĩa đen hợp lệ không bị cấm toàn game. Giữ chơi chữ nếu tái hiện được tự nhiên; nếu phải đánh đổi, ưu tiên đúng ý và giọng, ghi lý do trong lần duyệt.

| Cụm Từ Tiếng Anh Gốc | Dịch sai khi dùng theo nghĩa thành ngữ | Phương án tham khảo theo ngữ cảnh |
| :--- | :--- | :--- |
| *Lay it on me!* | Đặt nó lên tôi đi! | **Nói tôi nghe xem nào! / Kể nghe thử xem nào!** |
| *Why mess with success?* | Tại sao lại lộn xộn với sự thành công? | **Đã ưng ý rồi thì sao phải thay đổi làm gì chứ!** |
| *Take it from a cat who's been on the road* | Hãy lấy nó từ một con mèo đã lên đường | **Cứ tin lời một kẻ lãng du từng trải như tôi đi...** |
| *Fall is spring's dark cousin* | Mùa thu là người anh em họ tăm tối của mùa xuân | **Mùa thu chính là bản sao u tối của mùa xuân...** |
| *Shower you with attention* | Tắm cho bạn với sự chú ý | **Quan tâm đến bạn thật nhiều**, hoặc cách nói khác phù hợp quan hệ; không mặc định là cưng nựng |
| *I'm telling my grandkids this story* | Tôi sắp kể đây cháu tôi câu chuyện này | **Sau này tôi nhất định sẽ kể cho con cháu nghe lại chuyện này!** |
| *Cool as a cucumber* | Mát như một quả dưa chuột | **Bình tĩnh như không / Điềm nhiên**; tránh thêm nghĩa “bất biến” hoặc “ngầu” khi nguồn không có |
| *Piece of cake* | Một miếng bánh | **Dễ như ăn kẹo / Chuyện nhỏ như con thỏ!** |
| *Ring a bell* (idiom) | Rung một cái chuông | **Nghe quen quen / Nhớ mang máng** |
| *Ring a bell* (nghĩa đen) | Áp câu về trí nhớ vào thao tác với chuông | **Rung chuông / Bấm chuông**, tùy vật thể và cả câu nguồn; không tự viết thêm câu đố |
| *Take it off your hands* | Lấy nó ra khỏi tay bạn | **Thu nhận lại món này giúp bạn / Mua lại giúp bạn** |
| *Slip into* (bath / clothes) | Trượt vào bồn tắm / giày | **Ngâm mình thư giãn trong bồn / Xỏ chân vào đôi giày** |
| *Have a great time* | Đang có một thời gian tuyệt vời | **Tận hưởng những giây phút thật vui vẻ / Chơi vui hết nấc** |
| *Caught my eye* | Đập vào mắt tôi | **Làm tôi chú ý / Lọt vào mắt tôi**; chỉ dùng “hút hồn” khi sắc thái đủ mạnh |

---

## 5. Đọc ngữ cảnh và lưu bằng chứng từng nhãn

1. Đọc câu nguồn, câu trước và sau; mở rộng tới đủ mạch hỏi–đáp, lựa chọn và kết quả. Nhãn kề nhau trong JSON có thể thuộc nhánh khác: ghi rõ phần nào chỉ là lân cận lưu trữ, phần nào đã chứng minh liên kết hội thoại.
2. Xác định người nói, người nghe, đối tượng được nhắc, tình huống và cách xưng hô. Xử lý câu trích dẫn, phủ định, điều kiện, số ít/số nhiều và biến tên động. Nếu thiếu bằng chứng quan trọng, để trạng thái cần xác minh; không đánh dấu đã duyệt.
3. Viết lại toàn câu tự nhiên, giữ ý và nhịp nguồn. Đọc câu mới cùng câu trước/sau để kiểm tra nối ý, câu đùa và sự nhất quán tính cách. Không tự thêm tiếng lóng đang thịnh hành, lối nói vùng miền hoặc kính ngữ vào mọi câu.
4. Lưu `file`, `label`, nguồn, bản dịch trước/sau, người nói/nghe, tình huống, bằng chứng ngữ cảnh, người duyệt và hash hợp đồng. Chỉ số nhãn sửa khác số nhãn đã đọc duyệt: câu không cần sửa vẫn phải có bằng chứng duyệt khi tính độ bao phủ.
5. Dùng [translation_review.py](../../tools/translation_review.py) và [quy trình thao tác](../operations/TRANSLATION_WORKFLOW.md). Đổi nguồn, bản dịch hoặc hợp đồng làm bằng chứng cũ cần được đối chiếu lại. Scanner chỉ tạo ứng viên, không tự chứng nhận lỗi hoặc chất lượng.

- Trước khi duyệt, đọc bản Việt liền mạch rồi so lại với nguồn. Kiểm tra ý và sắc thái, vai và độ thân mật, giọng nhân vật, thuật ngữ, lựa chọn và vị trí tag/glyph. Đọc chung câu hỏi với lựa chọn hoặc lượt đáp khi đã xác định được quan hệ giữa chúng.
- Proposal từ Gemini Gateway được lưu ở trạng thái nháp. Chỉ ghi duyệt ngữ nghĩa sau khi người duyệt đọc đủ câu và ngữ cảnh, xử lý điểm mơ hồ hoặc đánh dấu pending. Kết quả kiểm tag, glyph và khớp dòng là bằng chứng kỹ thuật.

- Lượt dịch mới qua Gateway lấy nghĩa từ câu nguồn và ngữ cảnh nguồn. Bản dịch hiện tại được giữ trong CSV để đối chiếu khi duyệt. Phân vai theo nội dung từng câu, kể cả khi cùng một file chứa lời NPC và thông báo hệ thống. Với thao tác như nhập số, lưu game hoặc dùng chuột, ưu tiên câu trực tiếp như “Chỉ có thể nhập tối đa 5 chữ số” hoặc “Nhấn nút để tiếp tục”. Chỉ dùng “bạn” nếu cần nêu người thực hiện.

## 6. Kiểm tra và nghiệm thu trước phát hành

```mermaid
flowchart TD
    A[Đọc nguồn và ngữ cảnh] --> B[Hiệu đính và duyệt từng nhãn]
    B --> C[Kiểm tag và QA hai vòng cùng snapshot]
    C --> D[Build 11 archive Zstd và đọc ngược đối chiếu]
    D --> E[Vá RSTC và kiểm staging cùng bản build]
    E --> F[Nạp iPhone và kiểm tình huống thực tế]
    F --> G[Lưu bằng chứng, trạng thái, commit và push]
```

- **Hai vòng n+1 và n+2:** dùng cùng dữ liệu và phiên bản checker; lưu hash đầu vào và báo cáo. Mọi tiêu chí bắt buộc phải đạt và Delta = 0. Kết quả ổn định không chứng minh không còn lỗi ngữ nghĩa. Không bỏ qua cảnh báo/lỗi ngoài bảng tổng kết.
- **Tag và build:** lỗi phải trả mã thoát khác 0; không dùng `assert` làm chốt duy nhất. Đối chiếu tag với nguồn vanilla đích, kiểm JSON/nhãn, đọc ngược MSBT/SARC/Zstd trước khi công bố output. `.sarc.zs` trong quy trình này dùng **Zstd**, không phải Yaz0. Giữ dữ liệu nguồn bất biến.
- **Phát hành:** build đủ 11 archive, vá RSTC, kiểm dung lượng và manifest/hash của staging. Không dùng archive cũ còn sót sau lần build lỗi. Nạp thành công chỉ chứng minh đã truyền file.
- **Thiết bị:** kiểm các tình huống đã sửa và nhánh liên quan trên iPhone: tên động, màu, ngắt nhịp, xuống dòng, lựa chọn, nối ý và giọng nhân vật. Lưu phạm vi đã kiểm và chưa kiểm; không suy game khởi chạy được là toàn bộ thoại đúng.
- **Milestone:** cập nhật [trạng thái](../engineering/IMPLEMENTATION_STATUS.md) và [work item](../work-items/active/translation-quality-audit-2026-10-25.md), commit và push đúng phạm vi. Thay đổi chỉ tài liệu/tool kiểm tra theo phạm vi đó, không cần deploy dữ liệu game chưa đổi.
- **Điều kiện đóng audit toàn game:** mọi nhãn trong inventory hiện tại có lần duyệt còn hiệu lực; mọi ứng viên/nghi vấn đã có kết luận kèm lý do; không còn lỗi bắt buộc; kiểm kỹ thuật đạt và có bằng chứng nghiệm thu thiết bị theo phạm vi đã công bố. Không tuyên bố “100% dịch đúng” chỉ từ số bản dịch khác nguồn, scanner hết kết quả, điểm QA hoặc hai vòng chạy giống nhau. Nếu còn nhánh chưa xác minh, audit vẫn đang thực hiện.

## 7. Nhật ký thay đổi

**1.5 — 2026-11-03** bổ sung quy tắc dịch mới từ nguồn qua Gateway và ví dụ cách gọi trong thông báo hệ thống.

**1.4 — 2026-11-03:** làm rõ cách xưng hô trung tính trong thông báo hệ thống.

**1.3 — 2026-11-03:** bổ sung cách chọn giọng theo vai, cảnh và độ thân mật, phân biệt các persona dễ lẫn, chốt Nook Miles+ và tiêu chí duyệt nháp từ Gateway.

**1.2 — 2026-11-03:** chốt điều kiện dùng biến thể `chị – cưng` cho Snooty, kèm ví dụ và quy tắc nhất quán trong mạch thoại.

**1.1 — 2026-10-26:** giữ lựa chọn xưng hô đã chốt; làm rõ phạm vi người nghe và mã Wilbur `doc` có bằng chứng trong nguồn cục bộ; bỏ suy luận mọi TalkObj/TalkFtr là độc thoại; chuyển ví dụ thành ngữ thành hướng dẫn theo ngữ cảnh; sửa ví dụ làm tăng nghĩa; sửa Yaz0 thành Zstd; bổ sung ngữ cảnh, nguồn/vùng, giới hạn scanner, sổ duyệt và bằng chứng nghiệm thu. Các mapping NPC còn mơ hồ chưa được xác nhận đầy đủ trong lần audit tài liệu này.
