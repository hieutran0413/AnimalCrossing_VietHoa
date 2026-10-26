# Translation quality audit — 2026-10-25

## Scope and rules

This is an ongoing game-wide review of machine-translation artifacts, meaning/context errors, and dialogue that does not fit its speaker. Read the English line together with adjacent lines and identify the speaker before editing. Follow the persona and tag requirements in the repository `AGENTS.md`. Make changes by exact file and label; never run bulk pronoun replacement.

The canonical style contract is established at `docs/design/TRANSLATION_STYLE_CONTRACT.md`. `AGENTS.md` and this contract serve as the governing sources for confirmed persona, tag, and idiom requirements. Hughie Writing Style is a general writing reference and is not used as a substitute game-localization contract.

## Confirmed edits in this milestone

| File / labels | Issue addressed |
| --- | --- |
| `TalkSNpc_USen/PublicAnnouncement/SP_PublicAnnouncement_01_Sza.msbt.json`: `008_10_05`, `008_10_06`, `008_10_07`, `008_10_08` | Isabelle's announcement used calques such as “đưa ra” and “kiểm tra họ ra ngoài”; rewrote all four variants with her `mình – mọi người` voice and preserved the event context. |
| `TalkSNpc_USen/PublicAnnouncement/SP_PublicAnnouncement_11_Sza_Once.msbt.json`: `126`, `129_02` | Replaced literal “bảo trợ” and “dấu chân hiện tại” constructions with natural copy about community support, the shop outgrowing its space, and added shelving. |
| `TalkSNpc_USen/spn/SP_spn_11_Commune_LandExpansion.msbt.json`: `003` | Rewrote Harriet's reaction to Harv and the player so “only you can call me that” and “I've heard all about you” retain their subjects and meaning. |
| `TalkSNpc_USen/owl/SP_owl_Comment_Fish.msbt.json`: `Fish_02216` | Matched the fish name to the in-game item term “cá mương”; removed duplicated name fragments and repaired the commentary. |
| `TalkSNpc_USen/owl/SP_owl_Comment_Insect.msbt.json`: `Insect_00649` | Matched “walker cicada” to the existing item name “ve sầu nhỏ” and rewrote the noisy/inconsiderate cicada passage naturally. |
| `TalkSNpc_USen/owl/SP_owl_Comment_Fossil.msbt.json`: `Fossil_00242`, `Fossil_00243`, `Fossil_00244` | Rewrote the repeated Triceratops commentary: combat adaptation, neck frill, temperature regulation, mate attraction, and Blathers' closing joke. |
| `TalkObj_USen/OBJ_Cafe_Telephone.msbt.json`: `110`; `TalkObj_USen/OBJ_RcoMachine.msbt.json`: `003` | Replaced the malformed “Cảm ơn bạn đã bảo trợ của bạn” with concise service acknowledgements. |
| `Mail_USen/MAIL_Tkk_BirthdayDemo.msbt.json`: `Msg_dod` | Recast the birthday greeting and Dodo Airlines slogan in idiomatic Vietnamese while retaining the airline/walking wordplay. |
| `TalkSys_USen/SYS_Get_Insect.msbt.json`: 81 exact labels (including `107`, `108`, species names, puns, and self-references) | Reworked the insect catch one-liners against their English source and item glossary: removed literal/mistranslated species names and awkward idioms, restored jokes such as Walker/walking, and used contract-standard `mình` in player monologue. Kept sound-only tag records untouched. |
| `TalkSys_USen/SYS_Get_Fish.msbt.json`: 18 labels (`Fish_02219`–`Fish_02246`, selected) | Corrected fish names against `String_USen` and recast the carp/carpool, smelt, stringfish/guitarfish and other jokes; aligned player self-reference with `mình` and preserved every ordered tag. |
| `TalkSys_USen/SYS_Get_DiveFish.msbt.json`: 40 labels | Corrected clearly literal/wrong-context aquatic-creature lines (barnacle, sea pig, mussel, kelp, shell puns, etc.), matched canonical item names, restored jokes in natural Vietnamese, and used `mình` for player self-reference; all source tags retained in order. |
| `TalkSys_USen/SYS_Get_DiveFish.msbt.json`, `SYS_Get_ShellFish.msbt.json`, `SYS_Get_Insect_Fish_Fes.msbt.json`: 12 additional labels | Used the adjacent completion dialogue for the diving collection; corrected completion/pun copy and standardized these system/player collection lines to `mình`, with source tags preserved. |
| `TalkSys_USen/SYS_Door.msbt.json`: `Sleep_*` and `Out_*` for all eight personality groups (16 labels) | Rewrote door status messages in each group voice (`tớ`, `bác`, `tôi`, `mình`, `chị` as applicable), matched each English line, retained the trailing villager-name tag, and verified exact tag order. |
| `TalkSys_USen/SYS_CloseMenu.msbt.json`: `007`, `027`; `SYS_Common_AmiiboError.msbt.json`: `100_01`–`100_04` | Aligned player internal thoughts with `mình`; clarified four Amiibo restrictions by character and destination (The Roost, campsite, hotel), translated the tagged Villager name consistently, and verified source tag order. |
| Game-wide pronoun regressions & calques: 102 exact entries across 89 files (`TalkSNpc_USen`, `TalkNNpc_USen`, `Mail_USen`, `TalkSys_USen`) | Fixed 77 "you and me" / sibling / spouse regressions caused by prior regex corruption ("nhóc và nhóc", "cậu và cậu", "anh trai em và em", "chị gái tôi và tôi", "vợ tôi và tôi"), 6 hybrid pronoun entries ("chị cậu"), and 19 calques / mistranslations (e.g. "lấy ra khỏi đây", "bảo trợ", "lúc lại lúc không", "người giao tiếp", "phòng thi", "công việc sắp xếp", "game cân não"). Timmy & Tommy standardized to `hai anh em tụi em – mình / quý khách`. 100% exact tag counts, sequence, and code matching validated against `src`. Applied via `tools/apply_milestone_102_remediations.py`. |
| Milestone 2 Remediations: 96 exact entries across 68 files (`TalkSNpc_USen`, `TalkNNpc_USen`) | Remediated 96 critical MT calques and persona errors: 17 Nat (`SP_chm`) lines removing "đậu già"/"ông già đậu" (`old bean` -> `cậu bạn nhỏ`/`bạn hiền`), "kẻ bắt nạt" (`bully` -> `Tuyệt cú mèo!`), "bán tớ" (`sold me` -> `thuyết phục được ta`), "trượt ván ao" (`pondskater` -> `chú bọ gọng vó`); 6 C.J. (`SP_bey`) and Flick (`SP_chy`) "partner" calques changed to `cậu bạn cùng phòng / bạn chí cốt`; 17 Flick & villager "bug den / sorry" calques (removing "xin sâu bọ", restoring "thứ lỗi cho tôi / xin lỗi nhé"); 14 "check out" calques (removing "trả phòng" when browsing clothes/furniture, restoring "ghé ngó qua / chiêm ngưỡng"); 27 "technically" calques (naturalizing Tom Nook, Isabelle, Harvey, Smug villager lines); 13 villager duplicate pronouns and mistranslated contexts (including Bob `BO_Quest_LostProperty_Begin:012` "Ăn trộm" snack bag calque -> "nhâm nhi đồ ăn vặt", and Ruby `GE_Conv_BO:104` "LÁI LỰC VÀ CHÙM LASER" -> "SỰ ĐOÀN KẾT VÀ TIA LAZER"). 100% exact tag match validated. Applied via `tools/apply_milestone_round2.py`. |
| Milestone 3 Remediations: 165 exact entries across 88 files (`TalkNNpc_USen`, `TalkSNpc_USen`, `TalkObj_USen`, `Mail_USen`) | Remediated 165 high-impact MT calques, game-wide unpack errors, and villager idioms: **107 unpack calques** game-wide eliminating the absurd "giải nén" (zip extraction!) blunder when moving into houses across all 8 personality groups (`BO` 16, `HA` 9, `KO` 6, `ZK` 10, `FU` 18, `GE` 14, `OT` 9, `AN` 18), special NPCs (`tap`, `doc`, `rco`, `sza`) and devices (`OBJ_WherearenAmiiboDevice`, `OBJ_Cafe_Telephone`), replaced with contextual phrases (`dọn dẹp đồ đạc / dỡ thùng đồ / sắp xếp nhà mới / thu dọn đồ`); **58 core NPC & villager lines**: Celeste (`ows`) "hàn huyên tâm sự", K.K. Slider (`tkkB`) "đệm giai điệu nền / bắt trọn cảm xúc", Gullivarrr (`gulB`) hải tặc "Arrr / chẳng hiểu nhóc đang nói cái quái gì", Gulliver (`gul`) "vệt nước kỳ lạ", Chip (`bev_2`) "hương vị cá tươi", Joan (`boa`) bà cụ củ cải "lưng còng gối mỏi", Redd (`fox`) người anh em chí cốt "bàn chuyện làm ăn béo bở", Blathers (`owl`) "nhà bảo trợ nghệ thuật / kẻ bắt nạt đội lốt thiên thần", Flick (`chy`) "vị thần bảo trợ mang lớp vỏ kitin / Khoan đã", Harvey (`spn`) "ghé ủng hộ các quầy hàng", Isabelle (`sza`) "tre trúc lọt vào mắt xanh", Tom Nook (`rco`) "cất giữ cẩn thận", Snowman (`OBJ_Snowman`) "học chế đồ thủ công DIY", Harriet (`poo`) "để bác giữ hộ", Phineas (`fsl`) "chăm sóc vườn tược", Cyrus & Reese (`alw`) "tiếp lửa cho bữa tiệc", Label (`hgc`) 6 thư chuẩn hóa "vé tiệm may" và 3.000 Bells; cùng các lời thoại đặc trưng tính cách villager (Jock, Cranky, Smug, Normal, Peppy, Snooty, Sisterly, Lazy) sửa calque "bắt kịp" -> "tán gẫu / hàn huyên", "chán nản thời tiết" -> "không được khỏe", "kẻ bắt nạt" -> "cực kỳ mê", v.v. 100% exact tag count, code, and sequence matching verified against source. Applied via `tools/apply_milestone_round3.py`. |
| Milestone 4 Remediations: 104 exact entries across 79 files (`TalkNNpc_USen`, `TalkSNpc_USen`, `TalkSys_USen`) | Remediated 104 high-impact MT calques, idiom errors, and persona misalignments: **24 catch_up entries** eliminating literal "bắt kịp" in favor of natural conversational phrases ("hàn huyên / tán gẫu / buôn chuyện / ôn lại kỷ niệm xưa", "đuổi kịp điểm số", "bắt kịp xu hướng"); **32 check_out entries** fixing absurd "trả phòng" when inspecting furniture/clothes/designs ("ghé ngắm / chiêm ngưỡng / ngó nghiêng / xem thử") and standardizing genuine hotel checkouts for Phyllis and Kapp'n (`chú - cháu/nhóc`, dọn sạch phòng); **29 look_forward entries** replacing robotic "nhìn về phía trước" with context-appropriate anticipation ("mong đợi / háo hức / trông ngóng / nhìn xa trông rộng"); **19 idiom & calque entries** repairing "takes my breath away" -> "đẹp đến nghẹt thở" (Cranky), "down to earth" -> "mộc mạc, bình dị" (Smug), "folk" calques -> "cư dân đảo hảo tâm" (Blathers), "phần thừa của mọi người" (Bob), "chữ Demotic / chữ bình dân" (Rosetta stone `SYS_Museum_Art`), và "holler/yell/scream" calques -> "gọi mình một tiếng nha" (Leif), "nói thật to" (Sisterly trời mưa), "ới to lên một tiếng / mặc kệ ánh mắt liếc xéo" (Sisterly quán cà phê), "hét toáng lên" (Cranky, Peppy). 100% exact tag match validated. Applied via `tools/apply_milestone_round4.py`. |

| Milestone 7 Remediations: 37 entries (26 remediated + 11 context/no-change verified) across 21 files (`Mail_USen`, `TalkNNpc_USen`, `TalkSNpc_USen`) | Remediated 26 high-impact MT errors, broken idioms, and unnatural lines: **Cranky & Smug letters** (`MAIL_KO_*`, `MAIL_ZK_*`) replaced robotic "người bạn của tôi" with persona-aligned "Gửi nhóc {Name}" / "Gửi người bạn / bạn hiền", and harsh "Chết tiệt" (`Dagnabit/Consarnit`) with natural "Rõ khổ / Bực cả mình"; **Lazy nickname** (`BO_ApproachB_NickName:105`) fixed broken MT "ĐÃ gọi cậu là gì"; **Jock & Sisterly comics** (`HA_FreeD_RumorP_Favorite:101_03`, `AN_FreeD_RumorP_Favorite:100_03`, `101_03`, `GE_FreeD_RumorP_Favorite:101_03`) fixed "loại gì truyện tranh"; **Smug** (`ZK_FreeA_AlwaysA:002`, `ClothesP:016_02`, `RumorOP_Action:006`, `Watching_DFish:003`) eliminated absurd calques "lái xe mọi người phát điên" -> "khiến mọi người xung quanh phát điên lên", "xung quanh cậu món đồ" -> "phối xoay quanh món đồ", and "lobster claw deejaying" -> "làm DJ với đôi càng tôm hùm khổng lồ"; **Peppy** (`GE_ApproachA_Emoticons:QuestionMark`, `React_First_Stranger:002_01`, `202_01`) recast curiosity emotion with canonical "Biểu cảm Tò mò", fixed neat as "xịn xò" and "mời đến di chuyển đến đây"; **Snooty** (`OT_FreeA_AlwaysA:103_03`, `AlwaysB:022`, `023_01`-`023_03`, `024`, `HotelGuest:301_04`, `React_First_Acquaintance:021`, `221`) corrected "cloud around silver gleam" -> "trong niềm vui lại có một chút gợn lòng", cleaner's as "tiệm giặt ủi", chocolates, and friend moving away; **Sisterly** (`AN_Force_Flea:005`, `AN_GEvent_Carnival:018`) fixed "tốt thứ xung quanh cậu" -> "may mà có nhóc ở đây", and carnival confetti. All 37 entries recorded in ledger with contract SHA-256 and 100% exact tag matching against raw/. |

## Verification

- Milestone 102 remediations applied: 102/102 entries updated across 89 files with 0 assertion errors.
- Milestone 2 remediations applied: 96/96 entries updated across 68 files with 0 assertion errors.
- Milestone 3 remediations applied: 165/165 entries updated across 88 files with 0 assertion errors (cumulative: 363 high-impact items).
- Independent Audit Remediation: 16/16 entries remediated across 16 files resolving 11 defect groups.
- Milestone 7: 37 entries (26 remediations + 11 verified) audited and recorded in ledger with 100% exact tag matching against raw/.
- Ledger coverage: 53 entries context_reviewed under TRANSLATION_STYLE_CONTRACT.md v1.1 (SHA-256: 3846cc6c...).
- Every edited tagged entry verified to have 100% exact tag count, code, and sequence matching with source (`src`).
- Rebuilt modified archives: `TalkNNpc_USen.sarc.zs`, `TalkSNpc_USen.sarc.zs`, `TalkObj_USen.sarc.zs`, `Mail_USen.sarc.zs`.
- Patched memory buffer in `ResourceSizeTable.srsizetable` (`TalkNNpc` buffer increased to 15,841,280 bytes; `Mail` buffer to 1,211,392 bytes; `TalkObj` buffer to 389,888 bytes).
- Staged and deployed all 11 `.sarc.zs` archives and patched `ResourceSizeTable.srsizetable` to iPhone (`00008120-00111CEE22A0C01E`, App ID `org.nxnative.acnh.hieu`) via `xcrun devicectl`. All 11 archives copied successfully.
- Confirmed each changed JSON file parses while editing its exact entry.
- Compared the ordered `{TAG:...}` sequence against `raw/` for every edited entry that has source tags. All edited tagged entries match exactly; the two service acknowledgements and birthday demo have no source tags.
- The insect catch group in `SYS_Get_Insect` has been reviewed for translated text entries, 18 selected catch-fish lines and 40 sea-creature lines plus 12 collection/reward lines across diving, shellfish, and event catches were audited against source/context and item glossary; the full-game prose audit is not complete. The eight villager voices in `SYS_Door` are now covered for the sleep/away message pair only; this does not establish persona compliance elsewhere in TalkSys or TalkNNpc. The fixed-scope quality verifier reported 74/74 named criteria on both consecutive runs; its trailing diagnostics also print one `False`, so this is not a clean whole-game convergence proof and the script does not inspect every line. The latest TalkSys build reports 139/2,001 strings differing from source. That count describes strings differing from original English, not total translation coverage or manual review. Do not infer game-wide completion from archive packaging.

## Remaining work

- Continue file-by-file and contiguous-dialogue review across all 11 archives (3,086 JSON files / 120,498 strings per the contract); prioritize confirmed calques and speaker/player persona mismatches.

Continue through all archives and entries, auditing consecutive dialogue in context and tracking confirmed fixes separately from candidates. Do not claim 100% until every translated entry has been reviewed, every applicable tag sequence is verified, and two clean quality passes report no new findings.


### 2026-10-26 — Audit hợp đồng v1.1

Sửa các quy định dễ tạo hồi quy: gán người nói theo thư mục, coi TalkObj/TalkFtr là độc thoại, khóa cứng ví dụ thành ngữ, suy scanner/Delta = 0 thành đúng toàn game, và nhầm Yaz0 với Zstd. Bổ sung nguồn đúng vùng, đọc mạch trước/sau, bằng chứng duyệt còn hiệu lực và nghiệm thu thiết bị. Giữ ma trận xưng hô đã chốt. Tiếp tục audit bản dịch theo [hợp đồng](../../design/TRANSLATION_STYLE_CONTRACT.md); những mapping chưa đủ bằng chứng vẫn cần xác minh, không tự áp đại từ.


### 2026-10-26 — Audit độc lập milestone 4 / bản nháp 5

Đọc sàng lọc 204 nhãn thay dst (104 milestone 4, 100 working tree), kiểm tag với raw: 204/204 khớp. Ghi nhận 11 nhóm lỗi nội dung/quy trình; chưa nghiệm thu. Xem [báo cáo chi tiết](../../quality/recent-work-audit-2026-10-26.md). Không sửa bản dịch trong lần audit này; chờ diff khắc phục để tái kiểm, kiểm thiết bị chưa thực hiện.

### 2026-10-26 — Khắc phục 11 nhóm lỗi audit & ghi nhận sổ duyệt

Đã xử lý triệt để toàn bộ 11 nhóm lỗi từ báo cáo audit độc lập `recent-work-audit-2026-10-26.md` trên 16 nhãn cụ thể:
1. **Label (`SP_hgc.msbt.json:010`)**: Giữ biến chủ đề bổ nghĩa cho trang phục (`outfit`), thay “ton-sur-ton” bằng “phối hợp mọi thứ hài hòa từ đầu đến chân”. Khớp 14/14 tag raw.
2. **Snooty (`OT_FreeB_Furniture_Genre.msbt.json:033`)**: Giữ cảm nhận nhiệt độ/hơi ấm dễ chịu (“mà… thật ra cũng dễ chịu đấy chứ…”), loại bỏ nhận xét bằng mắt (“ngắm kỹ”). Khớp 18/18 tag raw.
3. **Blathers (`SP_owl_Comment_DiveFish.msbt.json:DiveFish_07303`)**: Giữ ý vị thuốc độc xua đuổi kẻ săn mồi (“Chú 'lợn con' này có vị chẳng khác nào thuốc độc!”), không bịa “chứa độc tố chết người”; đồng bộ tên `lợn biển sâu` khớp với `String_USen`. Khớp 12/12 tag raw.
4. **Kapp’n (`SP_kpp_Amiibo.msbt.json:101`)**: Xưng chú – nhóc nhất quán theo hợp đồng (“Chú sẽ giương buồm sang đó ngay để nghe chuyện của nhóc đây”), loại bỏ “phi thuyền” và “lão/lão già”. Khớp 14/14 tag raw.
5. **Isabelle (`SP_sza_50_IslandEvaluation.msbt.json:021`)**: Xưng “mình” với người chơi (“Và mình nghĩ chỉ có một cách duy nhất...”), chuyển câu ví von thành “khắp hòn đảo… từ suối ra tới biển” thay vì calque “từ đầu đến chân”. Khớp 11/11 tag raw.
6. **Lazy (`BO_Select_General.msbt.json:010`)**: Đổi 2 lần xưng hô “mình” thành “tớ” đúng chuẩn Lazy (`tớ – cậu`) khi trò chuyện cùng người chơi. Khớp 7/7 tag raw.
7. **Sinh nhật năm nhuận (`OT_GEvent_BirthdayP_G.msbt.json:016`)**: Khôi phục nghĩa ăn mừng bù các năm lỡ (“còn phải ăn mừng bù những lần trước nữa chứ”) thay vì “bù đắp lại cho nhau”. Khớp 8/8 tag raw.
8. **K.K. Slider (`SP_tkk.msbt.json:001`)**: Chuyển “all jammed out” thành “hôm nay tôi diễn đến đây thôi”, loại bỏ thông tin bịa đặt đã chơi hết danh mục bài. Khớp 2/2 tag raw.
9. **Smug (`ZK_FreeA_ClothesP.msbt.json:309`)**: Giữ từ lóng tự sáng chế “NOODLING” để giữ nguyên nét hài hước tự luyến đặc trưng của Smug và logic câu hỏi liền sau. Khớp 9/9 tag raw.
10. **Sisterly (7 nhãn)**: Loại bỏ triệt để đại từ “cưng” ngoài hợp đồng, đưa về xưng hô chuẩn `chị – em / nhóc`:
    - `AN_FreeA_ClothesP:308`: Xưng chị – em (né đòn đấu vật). Khớp 8/8 tag.
    - `AN_FreeA_First01:017` & `AN_FreeA_First02:017`: Xưng chị – nhóc (trời mưa to). Khớp 5/5 tag.
    - `AN_Game_HighLow:115`: Xưng chị – nhóc (an ủi thua game). Khớp 5/5 tag.
    - `AN_Facility_Cafe:024_01`: Xưng chị – em (quán cà phê). Khớp 3/3 tag.
    - `AN_Spot_WherearenMainField:117_02`: Xưng chị – em (ca làm việc). Khớp 5/5 tag.
    - `AN_Quest_CatchFishInsect_Begin:016`: Xưng chị – nhóc (bận rộn). Khớp 6/6 tag.
11. **Tooling & Sổ duyệt**: Ghi nhận toàn bộ 16 nhãn vào `docs/quality/translation_review_ledger.json` gắn mã SHA-256 của hợp đồng phong cách v1.1 (`3846cc6c...`), SHA-256 chuỗi gốc (`raw_src`) và chuỗi đích (`proposal`). Script `tools/apply_audit_remediation.py` có cơ chế chốt chặn `expected_old_dst` chống stale overwrite.
- Biên dịch thành công 11 archive SARC (`TalkSNpc_USen`, `TalkNNpc_USen`, v.v.), cập nhật bảng kích thước bộ nhớ `ResourceSizeTable.srsizetable` (Yaz0 nén 402.375 bytes), ký số Apple Developer và đồng bộ vào bản cài iPhone.

### 2026-10-26 — Milestone 7: Rà soát phát hiện Scanner & Mạch thư Cranky/Smug

- **Phạm vi xử lý:** 37 nhãn (26 nhãn hiệu đính + 11 nhãn xác thực hợp lệ giữ nguyên).
- **Nội dung hiệu đính:**
  - Sửa thư Cranky (`MAIL_KO_*`: 4 thư): sửa "Gửi đến người bạn của tôi" -> "Gửi nhóc {Name}".
  - Sửa thư Smug (`MAIL_ZK_*`: 3 thư): sửa "Gửi người bạn {Name}", "Gửi bạn hiền {Name}".
  - Sửa thư càu nhàu Cranky (`MAIL_RND_MsgC_KO`): loại bỏ cảm thán thô tục "Chết tiệt" (`Dagnabit/Consarnit`) -> "Rõ khổ / Bực cả mình", chuẩn hóa "miếng bánh pie anh đào".
  - Sửa Lazy nickname (`BO_ApproachB_NickName:105`): "Đó chẳng phải là tên tớ VẪN gọi cậu sao?...".
  - Sửa Jock, Sisterly, Peppy comics (`HA_FreeD_RumorP_Favorite:101_03`, `AN_FreeD_RumorP_Favorite:100_03`, `101_03`, `GE_FreeD_RumorP_Favorite:101_03`): sửa "loại gì truyện tranh" -> "thể loại truyện tranh nào".
  - Sửa Smug (`ZK_FreeA_AlwaysA:002`, `ClothesP:016_02`, `RumorOP_Action:006`, `Watching_DFish:003`): sửa MT "khiến mọi người xung quanh phát điên lên", "phối xoay quanh món đồ", FOMO, và làm DJ với đôi càng tôm hùm khổng lồ.
  - Sửa Peppy (`GE_ApproachA_Emoticons:QuestionMark`, `React_First_Stranger:002_01`, `202_01`): sửa "Biểu cảm Tò mò", "xịn xò", sửa "mời đến di chuyển đến đây".
  - Sửa Snooty (`OT_FreeA_AlwaysA:103_03`, `AlwaysB:022`, `023_01`-`023_03`, `024`, `HotelGuest:301_04`, `React_First_Acquaintance:021`, `221`): sửa đám mây ánh bạc, tiệm giặt ủi, hiệu sô-cô-la, máy Nook Stop, "Cưng à... VỪA MỚI chuyển đến... đùng đùng dọn đi mất tăm".
  - Sửa Sisterly (`AN_Force_Flea:005`, `AN_GEvent_Carnival:018`): sửa "may mà có nhóc ở đây", pháo hoa giấy lễ hội Carnival.
  - Xác thực hợp lệ 4 nhãn scanner nghi vấn: `GE_Quest_LostProperty_Begin:102` (bắt kịp xu hướng), `SP_kpm:602_05_02` & `7305_01_01` (khách trả phòng resort), `SP_plk_HotelGuest:201_04` (trả phòng khách sạn).
- **Sổ duyệt:** Đạt 53 nhãn `context_reviewed` trong ledger. Commit `cff983e4`.

### 2026-10-26 — Milestone 8: Rà soát MT Calques diện rộng, Cảm thán & Hội thoại Villagers

- **Phạm vi xử lý:** 25 nhãn thuộc 16 files (`TalkSNpc_USen`, `TalkNNpc_USen`).
- **Nội dung hiệu đính:**
  - Chữa dứt điểm chùm lỗi dịch máy "Why, ..." -> "Tại sao vậy, xin chào" / "Tại sao, chào buổi tối": Label (`SP_hgc:001`), Phineas (`SP_CafeAmiibo_fsl:001_01`), Snooty (`OT_Spot_WherearenAmiibo:203`, `OT_HotelGuest:001_02`, `OT_React_FirstV_Stranger:001_01, 001_02, 002_01`, `OT_React_First_Stranger:002_01, 101, 502_03`, `OT_Greet_Field1:004`), Cranky (`KO_Dream_Room:001_02`, `KO_React_First_Stranger:302_01, 312`, `KO_Select_Present:401`).
  - Sửa lỗi thành ngữ lau kính "cleaner" -> "người dọn dẹp": Cranky (`KO_FreeA_AlwaysA:033_04`).
  - Sửa lỗi "some joker... talks me into movin' in... huckster up and moved away": Cranky (`KO_React_First_Acquaintance:222`) và Snooty (`OT_React_First_Acquaintance:321`).
  - Vá lỗi tag legacy tại `KO_React_First_Acquaintance:301_01` (tag mở màu bị đẩy xuống cuối câu, thẻ đóng lặp), khôi phục 20/20 tag đúng thứ tự nguyên tác.
  - Sửa lỗi thành ngữ "on display perks me up" dịch thành "trên màn hình mình dậy": Normal villager (`FU_FreeC_FurnitureN_Genre:041`).
  - Sửa chùm quà tặng của bác Cranky (`KO_Select_Present:401, 403, 405`): loại bỏ "chàng trai hoa mỹ" (`flowery kinda guy`), "ngôi nhà trong bụng bác" (`good home in my belly`), và nuôi thú cưng nhỏ.
  - Sửa chùm selfie và quản lý thời gian của quý cô Snooty (`OT_FreeA_AlwaysA:022_01, 022_03`, `OT_FreeA_Questions:006`): loại bỏ "tách trà của tôi" (`not my cup of tea`), "lấy ảnh của chính bạn", "thân yêu của tôi" (`my dear`), "ăn cắp ý tưởng của bạn" (`steal your idea`).
- **Sổ duyệt:** Đạt **78 nhãn context_reviewed** trong ledger (100% khớp SHA-256 mã nguồn, bản dịch và hợp đồng v1.1 `3846cc6c...`).
- **Build & Đóng gói:**
  - Build SARC: `TalkNNpc_USen.sarc.zs` và `TalkSNpc_USen.sarc.zs` thành công.
  - Vá RSTC: Cập nhật ResourceSizeTable ở cả 3 thư mục build, clean RomFS và Payload.
  - Codesign Apple Developer và xác thực hợp lệ trên `ac_install/Payload/DmIOS.app`.
- **QA & Kiểm thử:** 74/74 tiêu chí QA audit đạt 100%, 14/14 unit tests passed, Delta = 0, 100% tag integrity across all modified files.
