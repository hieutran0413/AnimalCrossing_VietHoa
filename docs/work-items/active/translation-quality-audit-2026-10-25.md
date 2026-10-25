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

## Verification

- Confirmed each changed JSON file parses while editing its exact entry.
- Compared the ordered `{TAG:...}` sequence against `raw/` for every edited entry that has source tags. All edited tagged entries match exactly; the two service acknowledgements and birthday demo have no source tags.
- The full-game prose audit is not complete. Existing automated quality checks cover a fixed set of known issues and do not prove every line is correct.

## Remaining work

Continue through all archives and entries, auditing consecutive dialogue in context and tracking confirmed fixes separately from candidates. Do not claim 100% until every translated entry has been reviewed, every applicable tag sequence is verified, and two clean quality passes report no new findings.
