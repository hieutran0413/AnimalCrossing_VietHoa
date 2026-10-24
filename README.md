# Dự Án Việt Hóa Animal Crossing: New Horizons (3.0.3)

Dự án việt hóa hoàn chỉnh cho Animal Crossing: New Horizons (phiên bản 3.0.3, Nintendo Switch / NX Native iOS).

## Nguyên Tắc Bản Dịch
1. **Writing Style**: Tuân thủ phong cách tự nhiên, gần gũi, ấm áp của Animal Crossing theo hướng dẫn tại `/Volumes/My Data/Development/hughie-writing-style/profile/writing-style.vi.md`.
2. **Không Emoji**: Tuyệt đối không chèn emoji, biểu tượng thừa thãi vào chuỗi văn bản trong game.
3. **Bảo Toàn Control Tag**: Các thẻ định dạng của Nintendo (`\x0e...`, `\x0f...`, biến số, màu sắc, ngắt dòng) được mã hóa dưới dạng token `{TAG:hex}` và bảo toàn nguyên vẹn vị trí ngữ nghĩa.
4. **Phông Chữ**: Game sử dụng bộ font UTF-16LE có đầy đủ ký tự dấu tiếng Việt (`ScalableFont.sarc.zs`).

## Cấu Trúc Thư Mục
- `tools/`: Các công cụ giải mã và đóng gói bit-perfect (`msbt_sarc.py`, `dump_archive.py`, `build_archive.py`, `translate_phase1.py`, `translate_phase2.py`, `translate_phase3.py`, `translate_phase4.py`).
- `raw/`: Văn bản gốc tiếng Anh bóc tách trực tiếp từ RomFS (JSON theo từng file `.msbt`, đủ 100% 120.061 chuỗi trên 3.080 file).
- `translated/`: Văn bản tiếng Việt theo từng file `.msbt.json`.
- `output/`: Toàn bộ 11 file nén `*.sarc.zs` đã được build hoàn chỉnh có dấu tiếng Việt, sẵn sàng chép vào `RomFS/Message/`.

## Tiến Độ Các Phân Hệ (11/11 Archives)
- [x] **LayoutMsg_USen** (Giao diện UI, Bàn phím ảo, Nút bấm - 198 file, 2,022 chuỗi): 706 chuỗi đã dịch có dấu. Đã xử lý nút Xác nhận (`0005`), Chọn (`0004`), Hủy, các menu túi đồ, chế tạo.
- [x] **Dialog_USen** (Hộp thoại popup xác nhận - 5 file, 1,064 chuỗi): 293 chuỗi đã dịch có dấu.
- [x] **TalkObj_USen** (Tương tác vật thể, Cây ATM Nook Stop - 22 file, 798 chuỗi): 60 chuỗi đã dịch có dấu.
- [x] **TalkFtr_USen** (Tương tác nội thất - 18 file, 301 chuỗi): 18 chuỗi đã dịch có dấu.
- [x] **String_USen** (Tên vật phẩm, công thức, cá, côn trùng, màu sắc - 133 file, 29,154 chuỗi): 13,591 chuỗi đã dịch có dấu (46.6%).
- [x] **TalkSNpc_USen** (Nhân vật đặc biệt: Tom Nook, Isabelle, Blathers... - 580 file, 21,267 chuỗi): 2,738 chuỗi đã dịch có dấu.
- [x] **TalkNNpc_USen** (Hội thoại dân làng 8 tính cách - 1,805 file, 53,755 chuỗi): 1,890 chuỗi đã dịch có dấu.
- [x] **Mail_USen** (Thư từ - 259 file, 5,220 chuỗi): Đã nhập bản dịch cơ sở (82,467 ký tự có dấu).
- [x] **System_USen** (Thông báo hệ thống, sự kiện, biển báo - 27 file, 3,985 chuỗi): Đã nhập bản dịch cơ sở (27,027 ký tự có dấu).
- [x] **TalkSys_USen** (Hội thoại hệ thống, lưu game - 22 file, 2,001 chuỗi): Đã nhập bản dịch cơ sở (26,261 ký tự có dấu).
- [x] **Tutorials_USen** (Hướng dẫn tân thủ - 11 file, 494 chuỗi): Đã nhập bản dịch cơ sở (8,840 ký tự có dấu).
