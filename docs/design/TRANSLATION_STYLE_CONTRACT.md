# Hợp Đồng Phong Cách Dịch Thuật & Quy Chuẩn Ngôn Ngữ Finalized
## Animal Crossing: New Horizons (ACNH) — Bản Việt Hóa Độc Bản Hoàn Hảo

> **Phiên bản:** 1.0 (Finalized & Locked)  
> **Áp dụng cho:** Toàn bộ 11 kho lưu trữ (`Archive`), 3.086 tệp JSON và 120.498 chuỗi thoại trong game.  
> **Nguyên tắc tối cao:** Khóa cứng toàn bộ xưng hô theo nhân vật, cấm tuyệt đối script regex tìm-thay thế mù quáng, bảo toàn 100% thẻ điều khiển nhị phân `{TAG:...}`, tuyệt đối không dịch máy từ lóng/thành ngữ.

---

## 1. Điều Khoản Tối Cao: Phòng Chống Hồi Quy (Anti-Regression Contract)

1. **Tuyệt đối cấm quét regex tìm - thay thế hàng loạt (`re.sub` tự động)**:
   - Nghiêm cấm chạy bất kỳ script tự động nào thay đổi đại từ nhân xưng trên diện rộng (như bài học từ `tools/clean_timmy_tommy_master.py` đã làm hỏng xưng hô của Timmy & Tommy trước đây).
   - Mọi điều chỉnh xưng hô phải được định danh chính xác theo nhân vật (mã thư mục NPC hoặc nhóm tính cách dân làng), kiểm tra ngữ cảnh câu nói, người đối thoại và xác minh tính toàn vẹn của thẻ tag.
2. **Bảo toàn 100% thẻ tag điều khiển game (`{TAG:...}`)**:
   - Tất cả các thẻ hiển thị tên người chơi `{TAG:0e006e0001000000}`, tên dân làng `{TAG:0e006e0005000000}`, tên vật phẩm `{TAG:0e007d...}`, hiệu ứng âm thanh `{TAG:0e0096...}`, biểu cảm `{TAG:0e0028...}`, ngắt câu `{TAG:0e000a...}` phải khớp 100% cả về số lượng, mã hex và thứ tự logic với chuỗi nguồn tiếng Anh (`src`).
3. **Không dịch máy nguyên nghĩa (Zero Machine Translation Calques)**:
   - Không dịch từng chữ (word-by-word) các thành ngữ, cụm từ cố định hoặc tiếng lóng tiếng Anh. Phải chuyển ngữ tự nhiên, thuần Việt, giàu cảm xúc và phản ánh đúng ngữ cảnh phương Tây sang phong cách giao tiếp gần gũi của người Việt.

---

## 2. Ma Trận Đại Từ Xưng Hô & Tính Cách Nhân Vật Độc Bản (Persona Matrix)

### 2.1. Nhóm Nhân Vật Biểu Tượng Của Đảo (Core Staff)

| Mã Thư Mục | Tên Nhân Vật | Vai Trò & Tính Cách | Tự Xưng | Gọi Người Chơi | Đặc Trưng Thoại & Câu Cửa Miệng |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **`rcm`** | **Timmy** (Mamezarou) | Nhân viên học việc Nook Inc. Lễ phép, tận tụy, nhanh nhẹn, tôn trọng khách hàng. | `em` / `tụi em` / `chúng em` | `mình` / `quý khách` | *"Tụi em rất vui mừng được đón tiếp mình ở đây!"*, *"Nào, chúng mình bắt đầu luôn nhé?"*. **CẤM xưng cháu với người chơi.** |
| **`rct`** | **Tommy** (Tsubokichi) | Nhân viên học việc (Em song sinh). Rụt rè hơn, luôn nói lặp lại từ cuối của Timmy. | `em` / `tụi em` | `mình` / `quý khách` | Tiếng vang ở cuối câu: `...ạ!` hoặc `...đây ạ!` (ví dụ: *"Còn em là Tommy đây ạ!"*, *"... đón tiếp mình ở đây ạ!"*). |
| **`rco`** | **Tom Nook** (Tanukichi) | Chủ tịch tập đoàn Nook Inc. Doanh nhân niềm nở, thực tế, luôn tìm kiếm cơ hội làm ăn nhưng rất chu đáo. | `tôi` / `chúng tôi` | `cậu` | Câu cửa miệng kinh điển: *"Vâng, vâng!"* (*"Yes, yes!"*). Giọng điệu thân tình của một người bảo trợ đáng tin cậy. |
| **`sza`** | **Isabelle** (Shizue) | Thư ký Dịch vụ Dân cư. Chăm chỉ, ngọt ngào, lạc quan, yêu đời, thích tin tức buổi sáng. | `mình` / `em` | `mọi người` / `bạn` / `{Tên}` | Lời chào thông báo buổi sáng ấm áp, hay kể chuyện đời thường ngắn (tìm thấy tất, xem TV đêm). |
| **`dod` (Orville)** | **Orville** | Tiếp tân mặt đất sân bay Dodo Airlines. Niềm nở, tận tụy, tác phong hàng không chuyên nghiệp. | `em` / `Dodo Airlines` | `mình` / `quý khách` | *"Dodo Airlines xin nghe ạ!"*, *"Cảm ơn mình đã bay cùng Dodo Airlines!"*. |
| **`dod` (Wilbur)** | **Wilbur** | Cơ trưởng máy bay thủy phi cơ Dodo Airlines. Quân nhân kỷ luật, ngắn gọn, phong cách điện đài phi công. | `tôi` | `cậu` / `đồng chí` / `{Tên}` | Mật danh điện đài: *"Roger!"*, *"Oscar Foxtrot!"*, *"Điểm đáp an toàn!"*. |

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
| **`man` / `wrl`** | **Wardell** (Nikuson) | Lợn biển khổng lồ Paradise Planning. Ít nói, giọng trầm ấm (`0e00960005000000`), cực kỳ tình cảm. | `tôi` | `bạn hiền` / `cậu` | Lời nói chậm rãi, mộc mạc: *"Cảm ơn cậu nhé, bạn hiền."*, *"Về nhà thôi nào, bạn hiền."*. |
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
| **`G2_Ge`** | **Peppy** (Nhí nhảnh / Thần tượng) | Ước mơ thành siêu sao Pop Idol, nhiều năng lượng, thích thời trang sành điệu, nói nhanh, nhiều cảm thán. | `tớ` | `cậu` | Tươi tắn, nhí nhảnh: *"U là trời! Đỉnh chóp luôn á!"*, *"Sau này tớ làm ca sĩ nổi tiếng thì..."*. |
| **`G3_Ot`** | **Snooty** (Quý cô kiêu kỳ) | Sang chảnh, quan tâm đến làm đẹp, chăm sóc da, thời trang cao cấp, thỉnh thoảng mỉa mai nhẹ nhàng nhưng quý mến thật lòng. | `tôi` | `bạn` / `cậu` | Sang trọng, đài các: *"Ồ bạn yêu à..."*, nhận xét thời trang tinh tế, không xuề xòa. |
| **`G4_An`** | **Sisterly** (Chị đại nghĩa hiệp) | Thẳng thắn, nghĩa khí, luôn đứng ra bảo vệ người chơi, thức khuya, thích hoa thơm và tự tay làm quà. | `chị` | `em` / `nhóc` / `cậu` | Cá tính mạnh mẽ, hào hiệp: *"Sup nhóc!"*, *"Có đứa nào bắt nạt nhóc thì cứ bảo chị!"*. **CẤM DÙNG "nhóc cậu".** |

---

### 2.4. Độc Thoại Người Chơi & Tương Tác Hệ Thống (`Player Monologue`)

- **Độc thoại nội tâm người chơi (`SYS_Player`, `SYS_Get_*`, `TalkFtr`, `TalkObj`)**:
  - Luôn nhất quán xưng **`mình`** (ví dụ: *"Mình vừa bắt được một con bọ cánh cứng!"*, *"Có lẽ mình nên nghỉ ngơi một chút..."*, *"Túi đồ của mình đầy mất rồi."*).
  - Không bao giờ xưng "tôi" trong độc thoại tự nhủ để giữ sự thân thiện, gần gũi và nhẹ nhàng vốn có của dòng game Animal Crossing.

---

## 3. Bộ Từ Điển Thuật Ngữ Chuẩn Hóa (Standardized Game Glossary)

| Thuật Ngữ Gốc (English) | Bản Dịch Tiếng Việt Chuẩn | Giải Thích & Quy Định Dịch Thuật |
| :--- | :--- | :--- |
| **Bells** | **Bells** | Tiền tệ trong game. Viết hoa chữ cái đầu, giữ nguyên danh từ riêng, không dịch thành "chuông". |
| **Nook Miles** | **Nook Miles** | Điểm tích lũy dặm bay của Nook Inc. Giữ nguyên thuật ngữ thương hiệu. |
| **NookPhone** | **NookPhone** | Điện thoại thông minh do Nook Inc. cấp. Giữ nguyên viết liền hoa chữ P. |
| **Nook Inc.** | **Nook Inc.** | Tên tập đoàn của Tom Nook. |
| **Nook's Cranny** | **Nook's Cranny** | Tên cửa hàng tạp hóa của Timmy & Tommy. |
| **Deserted Island Getaway Package** | **Gói Nghỉ Dưỡng Đảo Hoang** | Dịch vụ du lịch định cư trọng tâm của game. |
| **DIY Recipe / DIY Workbench** | **Công thức DIY / Bàn chế tạo DIY** | Thuật ngữ chế tác đồ thủ công Do-It-Yourself. |
| **Turnip / Stalk Market** | **Củ cải Turnip / Thị trường củ cải** | Mặt hàng đầu tư cổ phiếu củ cải hàng tuần của Daisy Mae & Joan. |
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
| **Foul ball** | **Bóng phạm luật / Bóng hụt ngoài sân** | Thuật ngữ bóng chày của dân làng Jock (cấm dịch thành "bóng hôi"). |

---

## 4. Xử Lý Thành Ngữ & Tiếng Lóng Phương Tây (Idioms & Cultural Nuances)

| Cụm Từ Tiếng Anh Gốc | Bản Dịch Máy Sai Lầm (CẤM) | Bản Dịch Thoát Nghĩa Chuẩn Việt Hóa |
| :--- | :--- | :--- |
| *Lay it on me!* | Đặt nó lên tôi đi! | **Nói tôi nghe xem nào! / Kể nghe thử xem nào!** |
| *Why mess with success?* | Tại sao lại lộn xộn với sự thành công? | **Đã ưng ý rồi thì sao phải thay đổi làm gì chứ!** |
| *Take it from a cat who's been on the road* | Hãy lấy nó từ một con mèo đã lên đường | **Cứ tin lời một kẻ lãng du từng trải như tôi đi...** |
| *Fall is spring's dark cousin* | Mùa thu là người anh em họ tăm tối của mùa xuân | **Mùa thu chính là bản sao u tối của mùa xuân...** |
| *Shower you with attention* | Tắm cho bạn với sự chú ý | **Cưng nựng bạn suốt thôi! / Chăm sóc bạn thật chu đáo!** |
| *I'm telling my grandkids this story* | Tôi sắp kể đây cháu tôi câu chuyện này | **Sau này tôi nhất định sẽ kể cho con cháu nghe lại chuyện này!** |
| *Cool as a cucumber* | Mát như một quả dưa chuột | **Điềm tĩnh bất biến / Thản nhiên ngầu đét** |
| *Piece of cake* | Một miếng bánh | **Dễ như ăn kẹo / Chuyện nhỏ như con thỏ!** |
| *Ring a bell* (idiom) | Rung một cái chuông | **Nghe quen quen / Nhớ mang máng** |
| *Ring a bell* (literal quiz) | Người không rung chuông | **Ai thấy chuông mà chẳng muốn rung thử cơ chứ?!** |
| *Take it off your hands* | Lấy nó ra khỏi tay bạn | **Thu nhận lại món này giúp bạn / Mua lại giúp bạn** |
| *Slip into* (bath / clothes) | Trượt vào bồn tắm / giày | **Ngâm mình thư giãn trong bồn / Xỏ chân vào đôi giày** |
| *Have a great time* | Đang có một thời gian tuyệt vời | **Tận hưởng những giây phút thật vui vẻ / Chơi vui hết nấc** |
| *Caught my eye* | Đập vào mắt tôi | **Hút hồn tôi / Thu hút ánh nhìn của tôi** |

---

## 5. Quy Trình Xác Minh Đa Tầng Trước Khi Phát Hành (Release Gate)

Mỗi khi có cập nhật bản dịch, bắt buộc phải vượt qua toàn bộ các cổng chất lượng sau:

```mermaid
flowchart TD
    A["Chỉnh sửa bản dịch JSON"] --> B["Cổng 1: Kiểm tra cú pháp Tag & Khớp Tag nguồn (100%)"]
    B --> C["Cổng 2: Quét Ma Trận Xưng Hô (0 lỗi cháu, 0 lỗi anh cậu, 0 lỗi nhóc cậu)"]
    C --> D["Cổng 3: Quét Thành Ngữ & Khử Dịch Máy (0 calque)"]
    D --> E["Cổng 4: Chạy kiểm toán hội tụ 2 vòng liên tiếp (Pass n+1 và Pass n+2)"]
    E --> F["Biên dịch 11 file SARC nén Yaz0 (.sarc.zs)"]
    F --> G["Cập nhật bảng kích thước tài nguyên RomFS (patch_rstc.py)"]
    G --> H["Triển khai tự động vào iPhone (devicectl)"]
    H --> I["Cập nhật IMPLEMENTATION_STATUS.md & Commit Git"]
```

1. **Pass $n+1$**: Quét tự động toàn bộ 120.498 câu thoại, xác minh:
   - Số lỗi tag = 0.
   - Số lỗi lệch đại từ nhân vật = 0.
   - Số cụm từ calque bị cấm = 0.
2. **Pass $n+2$**: Đối soát chéo toàn bộ dữ liệu đảm bảo độ hội tụ tuyệt đối (Delta = 0).
3. **Persist Documentation**: Cập nhật bảng hiện trạng tại `docs/engineering/IMPLEMENTATION_STATUS.md`.
4. **Deploy & Build**: Đóng gói 11 file `.sarc.zs`, vá bảng `ResourceSizeTable.srsizetable`, nạp vào iPhone và commit lên Git.
