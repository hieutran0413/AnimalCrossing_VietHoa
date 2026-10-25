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

## Verification

- Confirmed each changed JSON file parses while editing its exact entry.
- Compared the ordered `{TAG:...}` sequence against `raw/` for every edited entry that has source tags. All edited tagged entries match exactly; the two service acknowledgements and birthday demo have no source tags.
- The insect catch group in `SYS_Get_Insect` has been reviewed for translated text entries, 18 selected catch-fish lines and 40 sea-creature lines plus 12 collection/reward lines across diving, shellfish, and event catches were audited against source/context and item glossary; the full-game prose audit is not complete. The eight villager voices in `SYS_Door` are now covered for the sleep/away message pair only; this does not establish persona compliance elsewhere in TalkSys or TalkNNpc. The fixed-scope quality verifier reported 74/74 named criteria on both consecutive runs; its trailing diagnostics also print one `False`, so this is not a clean whole-game convergence proof and the script does not inspect every line. The latest TalkSys build reports 139/2,001 strings differing from source. That count describes strings differing from original English, not total translation coverage or manual review. Do not infer game-wide completion from archive packaging.

## Remaining work

- Continue file-by-file and contiguous-dialogue review across all 11 archives (3,086 JSON files / 120,498 strings per the contract); prioritize confirmed calques and speaker/player persona mismatches.

Continue through all archives and entries, auditing consecutive dialogue in context and tracking confirmed fixes separately from candidates. Do not claim 100% until every translated entry has been reviewed, every applicable tag sequence is verified, and two clean quality passes report no new findings.
