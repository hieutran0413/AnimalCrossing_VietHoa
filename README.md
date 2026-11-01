# Dự Án Việt Hóa Animal Crossing: New Horizons (3.0.3)

Dự án việt hóa hoàn chỉnh cho Animal Crossing: New Horizons (phiên bản 3.0.3, Nintendo Switch / NX Native iOS).

## Nguyên Tắc Bản Dịch
1. **Writing Style**: Tuân thủ phong cách tự nhiên, gần gũi, ấm áp của Animal Crossing theo hướng dẫn tại `/Volumes/My Data/Development/hughie-writing-style/profile/writing-style.vi.md`.
2. **Không Emoji**: Tuyệt đối không chèn emoji, biểu tượng thừa thãi vào chuỗi văn bản trong game.
3. **Bảo Toàn Control Tag**: Các thẻ định dạng của Nintendo (`\x0e...`, `\x0f...`, biến số, màu sắc, ngắt dòng) được mã hóa dưới dạng token `{TAG:hex}` và bảo toàn nguyên vẹn vị trí ngữ nghĩa.
4. **Phông Chữ**: Game sử dụng bộ font UTF-16LE có đầy đủ ký tự dấu tiếng Việt (`ScalableFont.sarc.zs`).

## Dịch bằng model AI local

Tool `tools/local_translate.py` dùng Ollama để dịch theo batch, giữ tag/glyph, lưu cache chạy tiếp và áp đúng nhãn kèm backup. Không gọi API trả phí; bản dịch tự sinh không tự được tính là đã nghiệm thu. Xem [hướng dẫn dịch local](docs/operations/LOCAL_TRANSLATION.md).

## Cấu Trúc Thư Mục

- `tools/`: Các công cụ giải mã và đóng gói bit-perfect (`msbt_sarc.py`, `dump_archive.py`, `build_archive.py`, `translate_phase1.py`, `translate_phase2.py`, `translate_phase3.py`, `translate_phase4.py`).
- `raw/`: Văn bản gốc tiếng Anh bóc tách trực tiếp từ RomFS (JSON theo từng file `.msbt`, đủ 100% 120.061 chuỗi trên 3.080 file).
- `translated/`: Văn bản tiếng Việt theo từng file `.msbt.json`.
- `output/`: Toàn bộ 11 file nén `*.sarc.zs` đã được build hoàn chỉnh có dấu tiếng Việt, sẵn sàng chép vào `RomFS/Message/`.

## Tiến Độ Các Phân Hệ (11/11 Archives - Hoàn thành 100%)
- [x] **LayoutMsg_USen** (Giao diện UI, Bàn phím ảo, Nút bấm - 198 file, 2.022 chuỗi): 100%
- [x] **Dialog_USen** (Hộp thoại popup xác nhận, cảnh báo - 5 file, 1.064 chuỗi): 100%
- [x] **Mail_USen** (Thư từ gửi/nhận, thư sự kiện, DLC - 261 file, 5.235 chuỗi): 100%
- [x] **String_USen** (Vật phẩm, bảo tàng, cá, sâu bọ, công thức, quần áo - 133 file, 29.154 chuỗi): 100%
- [x] **System_USen** (Thông báo hệ thống, sự kiện, bảng tin, Nook Miles - 31 file, 4.188 chuỗi): 100%
- [x] **TalkFtr_USen** (Tương tác đồ nội thất: tủ đồ, giường ngủ, bàn DIY - 18 file, 301 chuỗi): 100%
- [x] **TalkNNpc_USen** (Hội thoại dân làng theo 8 nhóm tính cách - 1.805 file, 53.755 chuỗi): 100%
- [x] **TalkObj_USen** (Tương tác ATM Nook Stop, hòm đồ, đài thể dục - 22 file, 798 chuỗi): 100%
- [x] **TalkSNpc_USen** (Hội thoại NPC đặc biệt: Tom Nook, Isabelle, Blathers, Brewster... - 580 file, 21.267 chuỗi): 100%
- [x] **TalkSys_USen** (Hội thoại hệ thống, Đảo Giấc Mơ, lưu game - 22 file, 2.220 chuỗi): 100%
- [x] **Tutorials_USen** (Mở đầu sân bay, làm quen đảo - 11 file, 494 chuỗi): 100%

**Tổng cộng:** 120.151 chuỗi tiếng Việt (~2.023.932 ký tự có dấu), 0 lỗi cú pháp nhị phân MSBT. Chuẩn hóa đồng nhất tiền tệ `Bells`, `Nook Miles` và `Poki`.
