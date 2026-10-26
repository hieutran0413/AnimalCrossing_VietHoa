import json
import os
import re

base_dir = "translated"

patterns = [
    # Category 1: Explicit Banned Calques from Style Contract
    ("calque_bao_tro", re.compile(r"bảo trợ", re.IGNORECASE)),
    ("calque_tra_phong", re.compile(r"trả phòng", re.IGNORECASE)),
    ("calque_ra_khoi_tay", re.compile(r"(ra khỏi tay|lấy nó ra khỏi tay)", re.IGNORECASE)),
    ("calque_dau_gia", re.compile(r"(đậu già|ông già đậu)", re.IGNORECASE)),
    ("calque_ke_bat_nat", re.compile(r"kẻ bắt nạt", re.IGNORECASE)),
    ("calque_ban_to", re.compile(r"bán tớ", re.IGNORECASE)),
    ("calque_chuong_currency", re.compile(r"\b\d+\s+chuông\b", re.IGNORECASE)),
    ("calque_con_quay_gyroid", re.compile(r"con quay", re.IGNORECASE)),
    ("calque_bong_hoi", re.compile(r"bóng hôi", re.IGNORECASE)),
    ("calque_mat_ca_chan", re.compile(r"mắt cá chân", re.IGNORECASE)),
    ("calque_dat_len_toi", re.compile(r"đặt nó lên tôi", re.IGNORECASE)),
    ("calque_dua_ra", re.compile(r"(kiểm tra họ ra ngoài|kiểm tra nó ra|đưa họ ra ngoài)", re.IGNORECASE)),
    ("calque_xin_sau_bo", re.compile(r"xin sâu bọ", re.IGNORECASE)),
    ("calque_hoi_thao", re.compile(r"hội thảo", re.IGNORECASE)), # DIY workshop -> bàn chế tác/xưởng DIY
    ("calque_ve_tuyet_doi", re.compile(r"vẽ tuyệt đối", re.IGNORECASE)), # draw a blank -> đầu óc trống rỗng
    ("calque_khong_co_gi", re.compile(r"làm cho không có gì", re.IGNORECASE)), # make nothing of -> chẳng bận tâm

    # Category 2: Pronoun Anomalies & Duplicate Hybrid Pronouns
    ("hybrid_pronoun_chi_cau", re.compile(r"\b(chị cậu|nhóc cậu|anh cậu|em cậu)\b", re.IGNORECASE)),
    ("duplicate_pronoun_x_va_x", re.compile(r"\b(cậu và cậu|bạn và bạn|tôi và tôi|tớ và tớ|nhóc và nhóc|mình và mình|anh và anh|chị và chị|em và em)\b", re.IGNORECASE)),
    ("timmy_tommy_chau", re.compile(r"\b(cháu|tụi cháu|chúng cháu)\b", re.IGNORECASE)), # checked for rcm / rct
    ("cranky_chau_self", re.compile(r"\b(cháu|tụi cháu|chúng cháu)\b", re.IGNORECASE)), # checked for B3_Ko (Cranky must be bác/ta)
    ("lazy_peppy_toi", re.compile(r"\b(tôi)\b", re.IGNORECASE)), # checked for B1_Bo, B2_Ha, G2_Ge (should be tớ)
    ("smug_to_self", re.compile(r"\b(tớ)\b", re.IGNORECASE)), # checked for B4_Zk (Smug should be tôi)
    ("sisterly_toi_self", re.compile(r"\b(tôi)\b", re.IGNORECASE)), # checked for G4_An (should be chị)
]

findings = []

for root, dirs, files in os.walk(base_dir):
    for fname in sorted(files):
        if not fname.endswith(".json"):
            continue
        full_path = os.path.join(root, fname)
        rel_path = os.path.relpath(full_path, base_dir)
        
        with open(full_path, "r", encoding="utf-8") as f:
            try:
                data = json.load(f)
            except Exception as e:
                print(f"Error reading {rel_path}: {e}")
                continue
                
        entries = data.get("entries", [])
        for entry in entries:
            src = entry.get("src", "")
            dst = entry.get("dst", "")
            label = entry.get("label", "")
            
            # Check specific rules
            # 1. General patterns
            for rule_name, pat in patterns[:16]: # general calques and duplicate pronouns
                if pat.search(dst):
                    findings.append({
                        "file": rel_path,
                        "label": label,
                        "rule": rule_name,
                        "src": src,
                        "dst": dst
                    })
                    
            # 2. Timmy / Tommy (rcm, rct)
            if "SP_rcm" in rel_path or "SP_rct" in rel_path:
                if patterns[18][1].search(dst): # timmy_tommy_chau
                    findings.append({
                        "file": rel_path,
                        "label": label,
                        "rule": "timmy_tommy_chau",
                        "src": src,
                        "dst": dst
                    })
                    
            # 3. Cranky (B3_Ko)
            if "B3_Ko" in rel_path:
                if patterns[19][1].search(dst): # cranky_chau_self
                    findings.append({
                        "file": rel_path,
                        "label": label,
                        "rule": "cranky_chau_self",
                        "src": src,
                        "dst": dst
                    })
                    
            # 4. Lazy / Peppy / Jock (B1_Bo, G2_Ge, B2_Ha) - check if using "tôi"
            if any(p in rel_path for p in ["B1_Bo", "G2_Ge", "B2_Ha"]):
                # exclude quotes or specific idioms
                if patterns[20][1].search(dst):
                    findings.append({
                        "file": rel_path,
                        "label": label,
                        "rule": "lazy_peppy_jock_toi",
                        "src": src,
                        "dst": dst
                    })
                    
            # 5. Smug (B4_Zk) - check if using "tớ"
            if "B4_Zk" in rel_path:
                if patterns[21][1].search(dst):
                    findings.append({
                        "file": rel_path,
                        "label": label,
                        "rule": "smug_to_self",
                        "src": src,
                        "dst": dst
                    })

            # 6. Sisterly (G4_An) - check if using "tôi"
            if "G4_An" in rel_path:
                if patterns[22][1].search(dst):
                    findings.append({
                        "file": rel_path,
                        "label": label,
                        "rule": "sisterly_toi_self",
                        "src": src,
                        "dst": dst
                    })

print(f"Total findings: {len(findings)}")
by_rule = {}
for f in findings:
    by_rule[f["rule"]] = by_rule.get(f["rule"], 0) + 1

for r, count in sorted(by_rule.items(), key=lambda x: -x[1]):
    print(f"  {r}: {count}")

with open("tools/milestone3_scan_raw.json", "w", encoding="utf-8") as f:
    json.dump(findings, f, ensure_ascii=False, indent=2)

