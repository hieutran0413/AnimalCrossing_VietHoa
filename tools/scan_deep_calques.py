import json
import os
import re

base_dir = "translated"

phrases = [
    ("calque_dao_boi_dig", re.compile(r"đào bới", re.IGNORECASE)), # "I dig" -> "đào bới"
    ("calque_ngu_tren_no", re.compile(r"ngủ trên (nó|đó)", re.IGNORECASE)), # sleep on it
    ("calque_dem_tren", re.compile(r"đếm trên", re.IGNORECASE)), # count on
    ("calque_dau_qua", re.compile(r"\bđầu qua\b", re.IGNORECASE)), # head over
    ("calque_treo_ra_ngoai", re.compile(r"treo (ra ngoài|ngoài)", re.IGNORECASE)), # hang out
    ("calque_mat_nhu_dua_chuot", re.compile(r"(mát|mát mẻ) như (một )?quả dưa chuột", re.IGNORECASE)), # cool as a cucumber
    ("calque_mot_mieng_banh", re.compile(r"một miếng bánh", re.IGNORECASE)), # piece of cake
    ("calque_rung_chuong_idiom", re.compile(r"rung (một cái |cái )?chuông", re.IGNORECASE)), # ring a bell
    ("calque_truot_vao", re.compile(r"trượt vào (bồn tắm|đôi giày|quần áo)", re.IGNORECASE)), # slip into
    ("calque_co_thoi_gian_tuyet_voi", re.compile(r"có một thời gian tuyệt vời", re.IGNORECASE)), # have a great time
    ("calque_dap_vao_mat", re.compile(r"(đập vào mắt|bắt gặp mắt) tôi", re.IGNORECASE)), # caught my eye
    ("calque_tam_cho_ban", re.compile(r"tắm cho bạn", re.IGNORECASE)), # shower you with
    ("calque_anh_em_ho_tam_toi", re.compile(r"người anh em họ", re.IGNORECASE)), # dark cousin
    ("calque_ke_chau_toi", re.compile(r"kể đây cháu tôi", re.IGNORECASE)), # telling my grandkids
    ("calque_tao_cam_giac_sense", re.compile(r"(tạo cảm giác|làm cho có ý nghĩa)", re.IGNORECASE)), # make sense
    ("calque_di_doc_theo", re.compile(r"đi dọc theo", re.IGNORECASE)), # get along
    ("calque_bat_kip_catch_up", re.compile(r"bắt kịp", re.IGNORECASE)), # catch up
    ("calque_cham_soc_no", re.compile(r"chăm sóc (nó|việc đó|chuyện đó|điều đó)", re.IGNORECASE)), # take care of it
    ("calque_nhin_vao_no", re.compile(r"nhìn vào (nó|việc đó|điều đó)", re.IGNORECASE)), # look into it
    ("calque_ban_co_the_noi_lai", re.compile(r"bạn có thể nói lại điều đó", re.IGNORECASE)), # you can say that again
    ("calque_duoi_thoi_tiet", re.compile(r"dưới thời tiết", re.IGNORECASE)), # under the weather
    ("calque_giu_lay_hold_on", re.compile(r"giữ lấy", re.IGNORECASE)), # hold on
]

results = []

for root, dirs, files in os.walk(base_dir):
    for fname in sorted(files):
        if not fname.endswith(".json"):
            continue
        full_path = os.path.join(root, fname)
        rel_path = os.path.relpath(full_path, base_dir)
        
        with open(full_path, "r", encoding="utf-8") as f:
            try:
                data = json.load(f)
            except:
                continue
                
        for entry in data.get("entries", []):
            src = entry.get("src", "")
            dst = entry.get("dst", "")
            label = entry.get("label", "")
            
            for rule_name, pat in phrases:
                if pat.search(dst):
                    results.append({
                        "file": rel_path,
                        "label": label,
                        "rule": rule_name,
                        "src": src,
                        "dst": dst
                    })

print(f"Total deep calque hits: {len(results)}")
counts = {}
for r in results:
    counts[r["rule"]] = counts.get(r["rule"], 0) + 1

for k, v in sorted(counts.items(), key=lambda x: -x[1]):
    print(f"  {k}: {v}")

with open("tools/deep_calque_results.json", "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

