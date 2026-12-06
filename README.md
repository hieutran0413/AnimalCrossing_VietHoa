# Animal Crossing: New Horizons - Bản Việt Hóa v5 (3.0.3)

Dự án Việt hóa hoàn chỉnh cho **Animal Crossing: New Horizons** phiên bản **3.0.3** (`v2228224`, Title ID `01006F8002326000`), tương thích Nintendo Switch chạy **Atmosphère (LayeredFS)** và các trình giả lập Switch (**Ryujinx**, **Eden**, **Sudachi**, **Suyu**, **Yuzu**).

- **Tải bản cài đặt mới nhất:** Xem mục [**Releases (`v5.0-3.0.3`)**](https://github.com/hieutran0413/AnimalCrossing_VietHoa/releases/tag/v5.0-3.0.3) -> tải tệp **`ACNH_VietHoa_v5_Switch_v3.0.3.zip`** (`13.381.708` bytes, SHA-256: `a2bc257374cf4fccc3c79d626171afadddb17a490c2c7588b219b503098e7c24`).
- **Ngôn ngữ hệ thống bắt buộc:** **`English (The Americas)`** (`USen`).

---

## Vì sao nên dùng bản Việt hóa v5 này?

1. **Giữ đúng cá tính và vai vế xưng hô cho từng nhóm nhân vật:**
   - Khác với các bản dịch tự động khiến mọi nhân vật đều xưng hô giống nhau một cách cứng nhắc, bản v5 chia tách rõ giọng văn theo từng NPC và nhóm tính cách: **Tom Nook** (`tôi - cậu`, `"vâng, vâng"`), **Timmy & Tommy** (`em / tụi em - mình`, lặp ý cuối câu), **Cranky** (`bác - cháu / nhóc`, `"Khà khà!"`), **Sisterly** (`chị - em`), **Peppy / Jock / Lazy** (`tớ - cậu`), **Snooty / Smug** (`tôi - bạn / cậu`), **Kapp'n** (`chú - nhóc`) và **Redd** (`ông anh - chú em`).
2. **Hiệu đính sâu, loại bỏ lỗi dịch máy thô & sót tiếng Anh:**
   - Bản phát hành v5 gộp sổ hiệu đính v5 cùng `129` bản sửa sau rà soát QA, xử lý triệt để các thư `MAIL_KO_*` từng bị sót tiếng Anh, khôi phục lời hát Kapp'n đúng nhịp thẻ chờ của game, và chỉnh các cụm thành ngữ dịch sát nghĩa thô (*on thin ice*, *rule of thumb*, *took me to school*...) sang cách nói tiếng Việt tự nhiên.
   - Đạt **`88/88` tiêu chí** kiểm tra chất lượng tự động (nhất quán đại từ hội thoại, lựa chọn người chơi dùng `mình`, không chèn emoji thừa vào lời thoại).
3. **Thuật ngữ chuẩn cộng đồng ACNH - dễ chơi và dễ tra cứu:**
   - Các thuật ngữ cốt lõi của Animal Crossing như **`Bells`**, **`Nook Miles`**, **`Nook Miles+`**, **`NookPhone`**, **`Nook Stop`**, **`Poki`**, **`Công thức DIY`**, **`Giám định hóa thạch`**, **`Vé Nook Miles`** được thống nhất xuyên suốt, giúp người mới hiểu rõ chức năng mà người chơi lâu năm vẫn dễ đối chiếu hướng dẫn quốc tế.
4. **Sạch sẽ, đúng chuẩn RomFS `v3.0.3` (`v2228224`) và an toàn cho file save:**
   - Là bản **Localize thuần túy**: chỉ chứa `Font/ScalableFont.sarc.zs`, `11` gói `Message/*_USen.sarc.zs` và `System/Resource/ResourceSizeTable.srsizetable`, không trộn mod gameplay, cheat hay file rác hệ thống.
   - Toàn bộ `120.498` nhãn vượt qua kiểm tra đọc ngược MSBT/SARC/Zstd với `0` lỗi thẻ `{TAG:...}` hay ký tự nút bấm Switch (PUA), đồng thời bảng RSTC được vá trực tiếp từ bản gốc `v2228224` với khoảng dự phòng `256 KB` để tránh lỗi tràn bộ đệm gây crash.

---

## Demo các đoạn hội thoại trong game

Dưới đây là trích đoạn nguyên văn tiếng Việt có trong bản mod (các cụm trong ngoặc vuông như `[Tên đảo]`, `[Tên bạn]` là thẻ biến động được game tự động điền theo tên thật của người chơi và hòn đảo):

1. **Timmy & Tommy (Quầy làm thủ tục mở đầu - `Tutorials_Prologue1_Airport`)**
   - **Bản gốc (USen):** *"Ah, but before we depart, I have just one final question for you... If you could only bring ONE thing with you to a deserted island, what would it be? ...what would it be? ... Nook Inc. will fully cover all of your basic needs! Yes, yes!"*
   - **Bản Việt hóa v5:**
     > *"À, trước khi chúng ta khởi hành, em còn đúng một câu hỏi cuối cùng dành cho mình đây... Nếu chỉ được mang DUY NHẤT một món đồ ra đảo hoang cùng mình, thì đó sẽ là món gì thế? ...món gì thế?"*
     > *"Ôi! Em xin lỗi, đó chỉ là một câu hỏi đặt ra để giả định thôi nhé. Nook Inc. sẽ lo trọn gói mọi nhu cầu cơ bản của mình! Vâng, vâng!"*

2. **Tom Nook (Giới thiệu chương trình Nook Miles - `SP_rco_01_StartingMaingame`)**
   - **Bản gốc (USen):** *"Well, it's quite extraordinary, if I do say so myself. With the Nook Mileage Program, you can earn miles by simply living your life here on [Island]! I daresay, the more you enjoy your island life, the more Nook Miles you can earn."*
   - **Bản Việt hóa v5:**
     > *"À chà, nói ra thì đúng là tuyệt vời ông mặt trời. Với Chương trình Nook Miles, cậu có thể tích lũy điểm chỉ bằng cách sinh sống trên đảo [Tên đảo] này đấy! Tôi dám cá là càng tận hưởng cuộc sống trên đảo bao nhiêu, cậu càng kiếm được nhiều Nook Miles bấy nhiêu. Và cậu có thể dùng chúng để trả phí dọn đến ở... cùng nhiều thứ khác nữa!"*

3. **Blathers (Bảo tàng & Giám định hóa thạch - `SP_owl_00_Common`)**
   - **Bản gốc (USen):** *"Hooooo... WHO?! Hoo! I beg your pardon! I'm a bit of a night owl, don't you know."* / Lựa chọn *"Assess fossils."*
   - **Bản Việt hóa v5:**
     > *"Hô hô hô... AI THẾ?! Hô! Xin lỗi bạn nhé! Tôi thuộc dạng cú đêm, chắc bạn cũng biết rồi đấy. Ban ngày cứ ngái ngủ thế nào ấy."* (Lựa chọn: *"Giám định hóa thạch."*)

4. **Cư dân Cranky - Bác hàng xóm càu nhàu nhưng ấm áp (`KO_FreeB_Weather` & thư `MAIL_KO_ReLong`)**
   - *Ngắm cầu vồng đôi:*
     > *"Chà, nhìn thử xem kìa! Cầu vồng đôi đấy! Chẳng ngờ có ngày bác được tận mắt chứng kiến cảnh này. Khoan... đúng là có hai cái cầu vồng thật phải không? Không phải mắt bác hoa nên nhìn một hóa hai đấy chứ?"*
   - *Hồi âm lá thư dài:*
     > *"Cảm ơn lá thư của cháu nhé, nhóc. Mà nói thật, nó dài như cả một cuốn tiểu thuyết ấy chứ. Bác cảm nhận được tâm huyết qua từng trang viết, và món quà cũng rất tuyệt nữa. Bác thấy cháu xứng đáng nhận hồi âm tương xứng, nên gửi cháu món này đây."*

5. **Cư dân Sisterly - Bà chị thẳng tính (`AN_Quest_Delivery_After`)**
   > *"Bỏ cái tay ra xem nào! Em MỞ nó ra á?! Em không hiểu cái hộp đó có ý nghĩa thế nào đối với chị và [Tên cư dân] à? Giữa chị và [Tên cư dân] thì có thể xong chuyện rồi đấy, nhưng em với chị thì sắp rắc rối to đấy nhé, [Biệt danh]!"*

6. **Cư dân Peppy (`GE_FreeB_Weather`) & Normal (`FU_FreeA_Always`)**
   - *Peppy:* *"Ngoài trời đẹp quá, nhưng tủ quần áo của tớ thì khổng lồ và tớ hoàn toàn không biết nên mặc gì. Cậu nghĩ món nào sẽ hợp với một siêu sao tương lai như tớ, [Tên bạn]?"*
   - *Normal:* *"Mình đang đọc một cuốn tiểu thuyết trinh thám từ thư viện thì thấy một mảnh giấy kẹp giữa các trang sách!"*

7. **Cư dân Snooty - Quý cô tại quán cà phê (`OT_Spot_Cafe_Normal`)**
   > *"Nếu tuần nào đó mà bạn cảm thấy trôi qua chậm như rùa bò, hãy uống ngay một tách cà phê. Sẽ có tác dụng kỳ diệu đấy."*

8. **Kapp'n - Chèo thuyền ca hát khớp từng nhịp chữ (`SP_kpp_Song_Return1`)**
   > *"Nắng vàng và ánh trăng đôi khi làm chói cả mắt, nhưng chú thích ngắm hơn trời mây mù mịt mù. Mây mù báo bão, bão làm mất bữa cơm chiều nay. Nhóc thấy đấy, bão giông khiến người ta gầy tong teo!"*

9. **Redd - Lái buôn láu cá (`SP_fox_01_PreVisit`)**
   > *"Chà chà! Chú em ở quanh đây à? Chào nhé, ông anh tên là Redd. Chuyên doanh nghề buôn bán. Còn chú em tên là [Tên bạn]! Cái tên hay phết đấy! Thông minh. Mạnh mẽ. Nhìn qua là ông anh biết tụi mình sẽ thân thiết ngay. Không, không phải bạn bè... người một nhà! Rất hân hạnh được gặp chú em, [Tên bạn]!"*

10. **Pascal - Rái cá triết lý (`SP_seo_word`)**
    > *"Người ta bảo đừng khóc vì bát sữa đã đổ. Còn tôi thì bảo cứ khóc đi. Cứ khóc vì bất cứ điều gì cậu muốn. Bạn hiền ơi, cứ xả hết ra đi."*

---

## Hướng dẫn cài đặt nhanh (Switch & Giả lập)

1. Đảm bảo game đang ở đúng bản cập nhật **v3.0.3** (`v2228224`) và ngôn ngữ hệ thống đặt về **English (The Americas)** (`USen`).
2. **Sao lưu file save** trước khi cài (JKSV / Checkpoint trên Switch hoặc sao lưu thư mục save giả lập).
3. Tải `ACNH_VietHoa_v5_Switch_v3.0.3.zip` từ [**Releases**](https://github.com/hieutran0413/AnimalCrossing_VietHoa/releases/tag/v5.0-3.0.3):
   - **Nintendo Switch (Atmosphère / Hekate):** Giải nén thư mục `atmosphere` vào thư mục gốc thẻ nhớ `sdmc:/` (xóa mod `Font`/`Message`/`ResourceSizeTable.srsizetable` cũ trong `sdmc:/atmosphere/contents/01006F8002326000/` nếu từng cài trước đó).
   - **Giả lập (Ryujinx / Eden / Sudachi / Suyu / Yuzu):** Chép thư mục `romfs` bên trong `atmosphere/contents/01006F8002326000/` vào `VietHoa_v5/romfs/` trong thư mục Mod của game rồi bật mod trong Properties.
4. Xem hướng dẫn đầy đủ, danh sách SHA-256 và lưu ý cho người dùng macOS trong tệp `README.md` hoặc `README_HUONG_DAN_CAI_DAT.txt` đi kèm trong file ZIP.

---

## Nguyên Tắc Bản Dịch & Kiến Trúc Dự Án

1. **Hợp đồng phong cách:** Tuân thủ giọng văn, ma trận xưng hô từng NPC và quy chuẩn thuật ngữ tại [TRANSLATION_STYLE_CONTRACT.md](docs/design/TRANSLATION_STYLE_CONTRACT.md).
2. **Không Emoji:** Không chèn emoji thừa vào chuỗi văn bản trong game.
3. **Bảo Toàn Control Tag:** Các thẻ điều khiển của Nintendo (`\x0e...`, `\x0f...`, biến số, màu sắc, biểu tượng nút PUA, ngắt dòng) được mã hóa thành token `{TAG:hex}` và kiểm tra khớp `100%` qua `check_tags`.
4. **Phông Chữ & Bảng RSTC:** Sử dụng gói font Việt hóa `Font/ScalableFont.sarc.zs` và vá `System/Resource/ResourceSizeTable.srsizetable` từ RomFS gốc `v2228224`.
5. **Dịch bằng model AI local:** Tool `tools/local_translate.py` hỗ trợ dịch theo batch qua Ollama, giữ tag/glyph và lưu cache chạy tiếp (xem [hướng dẫn dịch local](docs/operations/LOCAL_TRANSLATION.md)).

### Cấu Trúc Thư Mục & Quy Mô Phân Hệ (`11/11` Archives)

- `tools/`: Công cụ giải mã, đóng gói MSBT/SARC và hỗ trợ dịch/kiểm tra (`msbt_sarc.py`, `dump_archive.py`, `build_archive.py`...).
- `raw/`: Văn bản gốc tiếng Anh bóc tách từ RomFS (`3.086` tệp `.msbt.json` / `120.498` nhãn).
- `translated/`: Văn bản tiếng Việt tương ứng theo từng tệp `.msbt.json`.

| Archive | Số MSBT | Số nhãn | Phạm vi |
|---|---|---|---|
| `Dialog_USen.sarc.zs` | 5 | 1.064 | Hộp thoại popup xác nhận, cảnh báo hệ thống |
| `LayoutMsg_USen.sarc.zs` | 198 | 2.022 | Giao diện UI, bàn phím ảo, menu, tùy chỉnh |
| `Mail_USen.sarc.zs` | 261 | 5.235 | Thư bưu điện của cư dân & NPC đặc biệt |
| `String_USen.sarc.zs` | 133 | 29.154 | Vật phẩm, sinh vật, công thức, chủ đề, danh bạ |
| `System_USen.sarc.zs` | 31 | 4.188 | Thông báo hệ thống, Nook Miles, hướng dẫn sinh hoạt |
| `TalkFtr_USen.sarc.zs` | 18 | 301 | Tương tác đồ nội thất & vật thể đặc biệt |
| `TalkNNpc_USen.sarc.zs` | 1.805 | 53.755 | Hội thoại cư dân theo 8 nhóm tính cách |
| `TalkObj_USen.sarc.zs` | 22 | 798 | Tương tác Nook Stop, hòm đồ, biển hiệu |
| `TalkSNpc_USen.sarc.zs` | 580 | 21.267 | Hội thoại NPC đặc biệt (Tom Nook, Isabelle, Blathers, Redd, Kapp'n...) |
| `TalkSys_USen.sarc.zs` | 22 | 2.220 | Hội thoại hệ thống, Đảo Giấc Mơ, lưu game |
| `Tutorials_USen.sarc.zs` | 11 | 494 | Hướng dẫn mở đầu sân bay, dựng lều, làm quen đảo |

**Tổng quy mô bản đóng gói `v5.0-3.0.3`:** `120.498` nhãn (`119.942` dòng có nội dung đã xử lý + `556` nhãn rỗng gốc), `0` lỗi thẻ `{TAG:...}` hay glyph PUA, đạt `88/88` tiêu chí kiểm tra tự động và đọc ngược MSBT/SARC/Zstd. Bản đóng gói chưa được chạy thử trực tiếp trên máy Nintendo Switch phần cứng thật trong phiên phát hành này.
