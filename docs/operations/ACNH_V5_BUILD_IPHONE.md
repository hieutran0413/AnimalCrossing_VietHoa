# Pipeline ACNH v5: dịch, build và cài mod iPhone

Tài liệu này mô tả quy trình đang dùng cho Animal Crossing: New Horizons 3.0.3, title `01006F8002326000`. Các đường dẫn và thiết bị bên dưới là cấu hình đã quan sát ngày 06/11/2026. Xác nhận lại mỗi lần phát hành. Đây là bản build tiến độ: `draft` chưa đồng nghĩa đã duyệt ngữ nghĩa.

## 1. Đầu vào và nguyên tắc

- CSV gốc: `workbench/csv-review/acnh-master-2026-11-03/all.csv`.
- Checkpoint: `workbench/csv-review/acnh-master-2026-11-03/all.edited.v5.csv`.
- Sổ sửa: `v5_editorial_overrides.json` và `v5_live_audit_overrides.json` cùng thư mục CSV. `file` và `label` xác định một dòng; đối chiếu `source`, tag và glyph trước khi áp.
- Hợp đồng: `docs/workbench/STYLE_CONTRACT.md`, ma trận trong `AGENTS.md`. Duyệt ngữ cảnh, không thay đại từ hàng loạt.
- Nền dữ liệu: `workbench/build-v5-progress/translated` là ảnh chụp bản dịch đã dùng ở lần build tiến độ trước. Dòng không có proposal đủ điều kiện giữ bản nền; không hiểu `pending` là đã hiệu đính. Ghi rõ nguồn nền và số dòng trong manifest.
- Archive nhị phân đích phải khớp title, ngôn ngữ và phiên bản game. Đường dẫn `.../01006F8002326000_build/extract/v2228224/RomFS/Message` được dùng trong lần gần nhất là cây đang tồn tại tại máy này; cần xác minh hash và nguồn của nó, không mặc định coi là vanilla. `build_archive.py` có đường dẫn mặc định cũ, phải cấu hình rõ trước khi chạy.
- Font và các mod khác lấy từ bộ mod nền đã được chọn, không chỉ lấy 11 archive Message. Không ghi đè `save`, `save.work`, `aoc` hoặc cấu hình không liên quan.

## 2. Chốt checkpoint và hiệu đính

1. Nếu cần dữ liệu cuối cùng, dừng translator nhẹ nhàng, chờ tiến trình kết thúc và kiểm tra lock bằng `fcntl.flock(LOCK_EX | LOCK_NB)` trên `<csv>.lock`. Sự tồn tại của file lock không chứng minh lock đang bị giữ. Khi translator còn chạy, chỉ build từ bản chụp và ghi rõ thời điểm, hash; không áp sổ vào CSV đang chạy.
2. Sao lưu CSV trước khi sửa. Chụp CSV và cả hai sổ vào một thư mục build riêng. Ghi SHA-256, thời gian chụp, số trạng thái và phiên bản tool/contract.
3. Xem và áp sổ theo đúng thứ tự editorial rồi live bằng `tools/apply_csv_editorial_overrides.py --csv <snapshot.csv> --ledger <ledger.json>`; thêm `--apply` khi kết quả xem trước hợp lệ. Công cụ kiểm tra lock, nguồn, tag và glyph rồi ghi thay thế nguyên tử. Công cụ hiện đọc `new_proposal` hoặc `current`; một số bản ghi live cũ dùng `proposal`. Chuẩn hóa bản sao của sổ sang `new_proposal` sau khi kiểm tra dữ liệu, không sửa sổ gốc. Nếu sổ có cùng nhãn, live được áp sau editorial. Giữ báo cáo số dòng thay đổi và xử lý lỗi trước khi tiếp tục.
4. Nếu cần ghi lại CSV chính, chỉ áp sau khi translator đã dừng, lock rảnh và đã có bản sao lưu. Bảo đảm không khởi động translator khác cho đến khi hoàn tất. CSV trong thư mục build luôn là bản chụp bất biến của lần build đó.

## 3. Tạo cây bản dịch và build Message

1. Tạo thư mục build mới, sao chép cây `translated` nền vào đó. Theo từng dòng checkpoint, chỉ đưa proposal có `status=draft`, source và proposal không rỗng vào đúng JSON `translated/<file>`, đúng `label`. Chạy `translation_review.check_tags(source, proposal)` trước khi ghi. Đếm dòng áp, pending, nguồn rỗng, sai tag/glyph, file hoặc label thiếu. Dừng nếu có dòng hợp lệ không map được hoặc lỗi tag/glyph; không bỏ qua âm thầm.
2. Kiểm tra snapshot theo hợp đồng, QA hai vòng n+1 và n+2 theo `AGENTS.md`; delta 0 chỉ chứng minh ổn định, không thay thế kiểm tra nội dung. Nếu đây là build tiến độ, lưu rõ các bước chưa đạt và không gọi là bản đã duyệt.
3. Build từng archive bằng `tools/build_archive.py`, với `TRANSLATED_DIR`, `OUTPUT_DIR`, `ROMFS_MSG` chỉ rõ tới cây snapshot, thư mục output mới và archive đích đã xác minh. Có thể import module và cấu hình các biến này trước khi gọi `build_single_archive`; không chạy mặc định rồi giả định đường dẫn đúng. Dừng nếu bất kỳ archive nào lỗi. Công cụ kiểm nhãn và tag/glyph, đọc ngược MSBT, SARC và Zstd. Kiểm đủ 11 archive `*_USen.sarc.zs` và lưu hash SHA-256.
4. Tạo staging từ bản sao bộ mod nền, thay đúng 11 file trong `romfs/Message`. Chạy `tools/patch_rstc.py <staging/romfs/System/Resource/ResourceSizeTable.srsizetable> <output>` và kiểm kích thước giải nén so với bảng sau vá. Không để file `.bak` được tạo tạm lọt vào mod. Giữ nguyên font và mod khác trong staging.
5. Tạo manifest gồm title, version, hash CSV/ledger/contract, nguồn nền và archive gốc, số trạng thái, số proposal được đưa vào, các lỗi/ngoại lệ, hash và kích thước từng file mod, lệnh và kết quả build. Đối chiếu 11 hash staging với output. Không tái sử dụng output còn sót từ lần build thất bại.

Ví dụ bước build sau khi đã tạo và kiểm tra cây `translated` của snapshot. Thay ba đường dẫn bằng đường dẫn của lần build, chạy từ gốc repo:

```sh
python3 - <<'PY'
import sys
from pathlib import Path
sys.path.insert(0, 'tools')
import build_archive as build

build.TRANSLATED_DIR = '/duong-dan/build/translated'
build.OUTPUT_DIR = '/duong-dan/build/output'
build.ROMFS_MSG = '/duong-dan/RomFS/Message'
archives = sorted(p.name for p in Path(build.TRANSLATED_DIR).iterdir() if p.is_dir())
if len(archives) != 11:
    raise SystemExit(f'Expected 11 archives, got {len(archives)}')
for name in archives:
    if not build.build_single_archive(name):
        raise SystemExit(f'Build failed: {name}')
PY
```

Kiểm danh sách tên archive với manifest của game, không chỉ dựa vào số lượng. Hiện chưa có một lệnh duy nhất trong repo thực hiện an toàn toàn bộ bước chụp CSV, gộp ledger, dựng cây snapshot và manifest; các bước này phải được thực hiện và ghi nhận riêng.

## 4. IPA và RomFS là hai đầu việc khác nhau

- **Chỉ cập nhật bản dịch:** nếu app đã cài nạp overlay, chỉ cập nhật mod trong `Documents/<overlay>/`; không cần build lại IPA hoặc RomFS. Phải kiểm tra cách app hiện tại nạp overlay và xác minh trong game.
- **Build app/IPA:** dùng `external/nxnative/scripts/build_ipa_from_nsp.py --help` và tài liệu `external/nxnative/docs/development.md`. `--romfs bundle` đóng dữ liệu game vào app; `--romfs separate` để dữ liệu ngoài và IPA có `romfs.id`. Lựa chọn, bundle ID, title, version và signing phải được ghi vào manifest. Xem nội dung IPA bằng `unzip -l`, không suy ra IPA có bản dịch chỉ từ tên file.
- **Đưa RomFS riêng:** dùng `external/nxnative/scripts/push_romfs.sh <device> <bundle-id> <RomFS.img>` khi cần cài hoặc đổi dữ liệu game. Script ghi `Documents/romfs.img`. Với app có `romfs.id`, xác nhận identity của ảnh khớp app; đóng gói lại ảnh có thể đổi identity. Sao lưu dữ liệu hiện tại và xác minh trước khi thay. Không thay RomFS chỉ vì cập nhật Message.
- Ghi chú cũ của bản v5 nói overlay Message từng tái hiện crash trên Mac. Lần cài 06/11 cho thấy iPhone có `DM_ROMFS_OVERLAY=mods-v5-only`, log đọc biến này và 12 file được đọc ngược khớp. Chưa có bằng chứng hoàn tất nghiệm thu hiển thị trong game; không coi log cấu hình là bằng chứng game đã mở archive mới.

## 5. Cài overlay trên iPhone và đọc ngược

Thiết bị đã dùng: `00008120-00111CEE22A0C01E`; app `org.nxnative.acnh.hieu`; thư mục `Documents/mods-v5-only`. Đây là giá trị ví dụ, kiểm tra bằng `xcrun devicectl list devices`, `xcrun devicectl device info apps` và nội dung `Documents/env.txt` trước mỗi lần cài. Xác nhận app đã thoát để tránh đọc các file đang thay dở.

1. Dùng `xcrun devicectl device copy from` sao lưu toàn bộ thư mục overlay và lưu vị trí backup trong biên nhận.
2. Dùng `xcrun devicectl device copy to` chép 11 file `Message/*.sarc.zs` và `System/Resource/ResourceSizeTable.srsizetable` từ cùng staging vào đường dẫn tương ứng. Lệnh phải dừng ngay khi một file thất bại. Giữ các thư mục khác; không dùng `--remove-existing-content` cho toàn bộ Documents.
3. Dùng `copy from` đọc ngược 11 archive và RSTC sang thư mục kiểm tra; so SHA-256 từng file với manifest. Nếu có lỗi hoặc chép dở, khôi phục từ backup trước khi mở game. Đọc ngược khớp chỉ xác nhận file trên thiết bị, chưa chứng minh game dùng file.
4. Mở lại game, lưu log và kiểm tra tình huống có khác biệt đã đối chiếu giữa hai archive. Với bản 06/11, bộ lọc Camera `Pop`: cũ `Nổi bật`, mới `Rực rỡ`; `Soft`: cũ `Mềm mại`, mới `Dịu nhẹ`; `Film`: cũ `Phim`, mới `Màu phim`. Đây là kiểm tra `LayoutMsg`, không xác nhận toàn bộ thoại. Kiểm thêm ít nhất một thoại có tag động, glyph, xuống dòng và ngữ cảnh đã thay; lưu ảnh hoặc log, file, label và phiên bản.
5. Ghi biên nhận: thiết bị, bundle ID, overlay, hash manifest, backup, kết quả đọc ngược, log khởi động và các tình huống đã/chưa kiểm. Ghi rõ chưa nghiệm thu nếu chưa thấy trực tiếp trong game.

Ví dụ sao lưu overlay của thiết bị và app đã nêu ở trên:

```sh
xcrun devicectl device copy from \
  --device 00008120-00111CEE22A0C01E \
  --domain-type appDataContainer \
  --domain-identifier org.nxnative.acnh.hieu \
  --source Documents/mods-v5-only \
  --destination '/duong-dan/build/iphone-backup/mods-v5-only'
```

Ví dụ chép một archive từ staging và đọc ngược để đối chiếu; lặp cho đủ 11 archive và RSTC, thay đường dẫn tương ứng:

```sh
xcrun devicectl device copy to \
  --device 00008120-00111CEE22A0C01E \
  --domain-type appDataContainer \
  --domain-identifier org.nxnative.acnh.hieu \
  --source '/duong-dan/staging/romfs/Message/Dialog_USen.sarc.zs' \
  --destination Documents/mods-v5-only/Message/Dialog_USen.sarc.zs
xcrun devicectl device copy from \
  --device 00008120-00111CEE22A0C01E \
  --domain-type appDataContainer \
  --domain-identifier org.nxnative.acnh.hieu \
  --source Documents/mods-v5-only/Message/Dialog_USen.sarc.zs \
  --destination '/duong-dan/build/iphone-verify/Dialog_USen.sarc.zs'
shasum -a 256 '/duong-dan/staging/romfs/Message/Dialog_USen.sarc.zs' \
  '/duong-dan/build/iphone-verify/Dialog_USen.sarc.zs'
```

## 6. Lần chốt 06/11/2026

Checkpoint đã chốt có 82.439 dòng `draft`, 38.059 dòng `pending`, trong đó 37.503 pending có nguồn không rỗng. Áp 881 thay đổi từ sổ live; editorial không có thay đổi mới. Bản trước khi áp: `all.edited.v5.before-editorial-20261106.csv`. Build nằm ở `workbench/build-v5-final-20261106`, bộ mod ở `/Volumes/My Data/Development/Games/data/AnimalCrossing_Mod_VN_v5`, bản mod cũ có hậu tố `.backup-before-20261106-final`. Backup và bản đọc ngược iPhone nằm trong thư mục build. Cả 11 archive và RSTC đọc ngược đã khớp; hiển thị game chưa được xác nhận.

Các số trên là bằng chứng một lần chạy, không phải điều kiện mặc định cho các lần sau. Sổ live có thể tiếp tục thay đổi sau build; chỉ manifest và hash của lần build cho biết thiết bị đã được chép bản nào.
