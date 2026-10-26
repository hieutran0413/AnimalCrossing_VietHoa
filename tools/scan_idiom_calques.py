import os, json, re

patterns = {
    "dân gian": re.compile(r"dân gian", re.IGNORECASE),
    "ngón tay cái": re.compile(r"ngón tay cái", re.IGNORECASE),
    "dưới thời tiết": re.compile(r"dưới thời tiết", re.IGNORECASE),
    "treo ở đó": re.compile(r"treo ở đó", re.IGNORECASE),
    "cắn viên đạn": re.compile(r"cắn (?:vào )?viên đạn", re.IGNORECASE),
    "đổ hạt đậu": re.compile(r"đổ (?:các )?hạt đậu", re.IGNORECASE),
    "gãy chân": re.compile(r"gãy chân", re.IGNORECASE),
    "gọi nó là một ngày": re.compile(r"gọi nó là một ngày", re.IGNORECASE),
    "rung chuông": re.compile(r"rung chuông", re.IGNORECASE),
    "thắt nút": re.compile(r"thắt nút", re.IGNORECASE),
    "kéo chân": re.compile(r"kéo chân", re.IGNORECASE),
    "trên hàng rào": re.compile(r"trên hàng rào", re.IGNORECASE),
    "ra khỏi màu xanh": re.compile(r"ra khỏi màu xanh", re.IGNORECASE),
    "xuống trái đất": re.compile(r"xuống trái đất", re.IGNORECASE),
    "đá cái xô": re.compile(r"đá cái xô", re.IGNORECASE),
    "bướm trong bụng/dạ dày": re.compile(r"bướm trong (?:dạ dày|bụng)", re.IGNORECASE),
    "ngủ trên đó": re.compile(r"ngủ trên đó", re.IGNORECASE),
    "giữ ngựa": re.compile(r"giữ ngựa", re.IGNORECASE),
    "lấy hơi thở": re.compile(r"lấy hơi thở", re.IGNORECASE),
    "chân lạnh": re.compile(r"chân lạnh", re.IGNORECASE),
    "đập vào bao tải": re.compile(r"(?:đập|đánh) vào bao tải", re.IGNORECASE),
    "hét lên nếu": re.compile(r"(?:hãy |cứ )?hét lên nếu", re.IGNORECASE),
    "đừng đổ mồ hôi": re.compile(r"đừng đổ mồ hôi", re.IGNORECASE),
    "trả phòng": re.compile(r"trả phòng", re.IGNORECASE),
    "nhìn về phía trước": re.compile(r"nhìn về phía trước", re.IGNORECASE),
    "bắt kịp": re.compile(r"bắt kịp", re.IGNORECASE),
}

hits = {k: [] for k in patterns}

for root, dirs, files in os.walk("translated"):
    for f in files:
        if f.endswith(".msbt.json"):
            p = os.path.join(root, f)
            rel_p = os.path.relpath(p, "translated")
            try:
                with open(p, "r", encoding="utf-8") as fp:
                    data = json.load(fp)
                entries = data.get("entries", [])
                if isinstance(entries, dict):
                    entries = [{"label": k, **v} for k, v in entries.items()]
                for entry in entries:
                    dst = entry.get("dst", "")
                    src = entry.get("src", "")
                    lbl = entry.get("label", "")
                    for k, pat in patterns.items():
                        if pat.search(dst):
                            hits[k].append({"file": rel_p, "label": lbl, "src": src, "dst": dst})
            except Exception as e:
                pass

for k, items in hits.items():
    if items:
        print(f"=== {k}: {len(items)} hits ===")
        for it in items[:3]:
            fn = it['file']
            lb = it['label']
            print(f"  {fn}:{lb}")
            print(f"    SRC: {it['src'][:80]}")
            print(f"    DST: {it['dst'][:80]}")

with open("tools/idiom_calques_found.json", "w", encoding="utf-8") as out:
    json.dump(hits, out, ensure_ascii=False, indent=2)
