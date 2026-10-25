#!/usr/bin/env python3
import os, sys, json, re

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRANSLATED_DIR = os.path.join(REPO_ROOT, "translated")
STRING_DIR = os.path.join(TRANSLATED_DIR, "String_USen")

TAG_RE = re.compile(r"\{TAG:[0-9a-fA-F]+\}")

def clean_tag(s):
    return TAG_RE.sub("", s).strip()

def standardize_item_files():
    print("Standardizing specialized Item files...")
    
    # 1. Music (110 KK songs -> 100% original English)
    music_p = os.path.join(STRING_DIR, "Item", "STR_ItemName_82_Music.msbt.json")
    if os.path.exists(music_p):
        d = json.load(open(music_p, "r", encoding="utf-8"))
        for e in d.get("entries", []):
            e["dst"] = e["src"]
        with open(music_p, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
        print("  - Restored 110 K.K. Slider music titles to English.")

    # 2. Gyroids (36 Gyroids -> 100% original English)
    gyroid_p = os.path.join(STRING_DIR, "Item", "STR_ItemName_35_Gyroid.msbt.json")
    if os.path.exists(gyroid_p):
        d = json.load(open(gyroid_p, "r", encoding="utf-8"))
        for e in d.get("entries", []):
            e["dst"] = e["src"]
        with open(gyroid_p, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
        print("  - Restored 36 Gyroid names to English.")

    # 3. Photos (STR_ItemName_84_Bromide -> "Ảnh của {Name}")
    photo_p = os.path.join(STRING_DIR, "Item", "STR_ItemName_84_Bromide.msbt.json")
    if os.path.exists(photo_p):
        d = json.load(open(photo_p, "r", encoding="utf-8"))
        count = 0
        for e in d.get("entries", []):
            clean_s = clean_tag(e["src"])
            m = re.match(r"^(.*?)'s photo$", clean_s)
            if m:
                name = m.group(1).strip()
                # Keep original tag if present
                tags = TAG_RE.findall(e["src"])
                prefix = "".join(tags)
                e["dst"] = f"{prefix}Ảnh của {name}" if prefix else f"Ảnh của {name}"
                count += 1
        with open(photo_p, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
        print(f"  - Standardized {count} villager/NPC photos to 'Ảnh của {{Name}}'.")

    # 4. Posters (STR_ItemName_86_Poster -> "Áp phích của {Name}")
    poster_p = os.path.join(STRING_DIR, "Item", "STR_ItemName_86_Poster.msbt.json")
    if os.path.exists(poster_p):
        d = json.load(open(poster_p, "r", encoding="utf-8"))
        count = 0
        for e in d.get("entries", []):
            clean_s = clean_tag(e["src"])
            m = re.match(r"^(.*?)'s poster$", clean_s)
            if m:
                name = m.group(1).strip()
                tags = TAG_RE.findall(e["src"])
                prefix = "".join(tags)
                e["dst"] = f"{prefix}Áp phích của {name}" if prefix else f"Áp phích của {name}"
                count += 1
        with open(poster_p, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
        print(f"  - Standardized {count} villager/NPC posters to 'Áp phích của {{Name}}'.")

    # 5. Furniture sets & special brands in STR_ItemName_00_Ftr.msbt.json
    ftr_p = os.path.join(STRING_DIR, "Item", "STR_ItemName_00_Ftr.msbt.json")
    if os.path.exists(ftr_p):
        d = json.load(open(ftr_p, "r", encoding="utf-8"))
        count = 0
        for e in d.get("entries", []):
            s = e.get("src", "")
            t = e.get("dst", "")
            old_t = t
            
            # Sanrio brands
            t = re.sub(r"giai điệu của tôi", "My Melody", t, flags=re.IGNORECASE)
            t = re.sub(r"Bảng My Melody", "Bàn My Melody", t)
            t = re.sub(r"bảng My Melody", "bàn My Melody", t)
            
            # Ironwood set
            if "ironwood" in s.lower():
                # Fix ironwood translated as gỗ lim
                t = re.sub(r"gỗ lim", "Ironwood", t, flags=re.IGNORECASE)
                t = re.sub(r"bằng gỗ lim", "Ironwood", t, flags=re.IGNORECASE)
                if "ironwood" not in t.lower():
                    # If not present, append/insert Ironwood
                    pass
            
            # Workbenches
            if s.lower().endswith("diy workbench"):
                if "ironwood" in s.lower():
                    t = re.sub(r".*?(bàn.*|diy.*|ironwood.*)", "bàn chế tạo DIY Ironwood", t, flags=re.IGNORECASE)
                elif "simple" in s.lower():
                    t = re.sub(r".*?(bàn.*|diy.*|đơn giản.*)", "bàn chế tạo DIY đơn giản", t, flags=re.IGNORECASE)
                elif "mini" in s.lower():
                    t = re.sub(r".*?(bàn.*|diy.*|mini.*)", "bàn chế tạo DIY mini", t, flags=re.IGNORECASE)
                elif "lego" in s.lower():
                    t = re.sub(r".*?(bàn.*|diy.*|lego.*)", "bàn chế tạo DIY LEGO", t, flags=re.IGNORECASE)
                else:
                    t = re.sub(r".*?(bàn.*|diy.*)", "bàn chế tạo DIY", t, flags=re.IGNORECASE)
            elif "cute diy table" in s.lower():
                t = re.sub(r".*?(bàn.*|diy.*)", "bàn Cute DIY", t, flags=re.IGNORECASE)

            if t != old_t:
                e["dst"] = t
                count += 1
        with open(ftr_p, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
        print(f"  - Updated {count} iconic furniture items (Sanrio, Ironwood, DIY workbenches).")

def standardize_text(orig, txt):
    if not txt or not orig:
        return txt
    
    new_txt = txt
    
    # 1. Turnip / Turnips / Stalk Market
    if re.search(r"\bturnips?\b", orig, re.IGNORECASE):
        new_txt = re.sub(r"củ cải (hư|hỏng)", "Turnip hỏng", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"(\d+)\s+củ cải", r"\1 Turnip", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"giá củ cải", "giá Turnip", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"Giá củ cải", "Giá Turnip", new_txt)
        new_txt = re.sub(r"(thị trường|chợ)\s+củ cải", r"\1 Turnip", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"người bán củ cải", "người bán Turnip", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"\bcủ cải\b", "Turnip", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"\bCủ cải\b", "Turnip", new_txt)
        
    if re.search(r"\bstalk market\b", orig, re.IGNORECASE):
        new_txt = re.sub(r"thị trường rình rập", "Stalk Market", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"(thị trường|chợ)\s+(củ cải|cuống)", "thị trường Stalk Market", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"\bStalk Market\b", "Stalk Market", new_txt, flags=re.IGNORECASE)

    # 2. Gyroid / Gyroids
    if re.search(r"\bgyroids?\b", orig, re.IGNORECASE):
        new_txt = re.sub(r"những con quay hồi chuyển", "các Gyroid", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"con quay hồi chuyển", "Gyroid", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"(đoạn|mảnh|mảnh vỡ)\s+hồi chuyển", r"\1 Gyroid", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"\bhồi chuyển\b", "Gyroid", new_txt, flags=re.IGNORECASE)

    # 3. Dream Address
    if re.search(r"\bdream address\b", orig, re.IGNORECASE):
        new_txt = re.sub(r"[Đđ]ịa chỉ (mơ ước|trong mơ|Giấc [Mm]ơ|giấc mơ)", "Dream Address", new_txt)

    # 4. Nook Miles / Miles / Miles+
    if re.search(r"\bnook miles\+\b", orig, re.IGNORECASE):
        new_txt = re.sub(r"Ngóc ngách\+", "Nook Miles+", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"dặm Nook\+", "Nook Miles+", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"Nook dặm\+", "Nook Miles+", new_txt, flags=re.IGNORECASE)
    if re.search(r"\bnook miles?\b", orig, re.IGNORECASE):
        new_txt = re.sub(r"dặm Nook", "Nook Miles", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"Nook dặm", "Nook Miles", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"vé dặm Nook", "vé Nook Miles", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"Vé dặm Nook", "Vé Nook Miles", new_txt)
    if re.search(r"\bmiles?\b", orig, re.IGNORECASE):
        new_txt = re.sub(r"(\d+[\d,.]*)\s*dặm", r"\1 Miles", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"\bkiếm dặm\b", "kiếm Miles", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"\bđổi dặm\b", "đổi Miles", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"\bchương trình dặm\b", "chương trình Miles", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"\bChỉ Dặm\+\b", "Chỉ Miles+", new_txt)
        new_txt = re.sub(r"^Dặm$", "Miles", new_txt.strip())

    # 5. DIY / DIY Recipes / DIY workbench
    if re.search(r"\bdiy recipes\+\b", orig, re.IGNORECASE):
        new_txt = re.sub(r"công thức DIY\+", "Công thức DIY+", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"bí quyết tự làm\+", "Công thức DIY+", new_txt, flags=re.IGNORECASE)
    elif re.search(r"\bdiy recipes?\b", orig, re.IGNORECASE):
        new_txt = re.sub(r"(công thức|bí quyết)\s+tự làm", "công thức DIY", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"Bí quyết tự làm", "Công thức DIY", new_txt)
        new_txt = re.sub(r"Công thức tự làm", "Công thức DIY", new_txt)
        new_txt = re.sub(r"^công thức DIY$", "Công thức DIY", new_txt.strip())

    if re.search(r"\bdiy workbench\b", orig, re.IGNORECASE):
        new_txt = re.sub(r"bàn làm việc DIY", "bàn chế tạo DIY", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"bàn (làm việc\s+)?tự làm", "bàn chế tạo DIY", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"Bàn làm việc tự làm", "Bàn chế tạo DIY", new_txt)
        new_txt = re.sub(r"Bàn làm việc DIY", "Bàn chế tạo DIY", new_txt)

    if re.search(r"\bdiy\b", orig, re.IGNORECASE):
        new_txt = re.sub(r"dự án tự làm", "dự án DIY", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"bài học tự làm", "bài học DIY", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"yêu cầu tự làm", "yêu cầu DIY", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"\btự làm lấy\b", "chế tạo DIY", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"\btự làm cho người mới bắt đầu\b", "DIY cho người mới bắt đầu", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"\btự làm \(DIY\)", "DIY", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"\bchế tạo \(DIY\)", "chế tạo DIY", new_txt, flags=re.IGNORECASE)

    # 6. Amiibo hallucination
    if re.search(r"\bamiibo\b", orig, re.IGNORECASE):
        new_txt = re.sub(r"\bbạn trai\b", "amiibo", new_txt, flags=re.IGNORECASE)

    # 6.1. Sanrio & Special Brands
    if re.search(r"\bhello kitty\b", orig, re.IGNORECASE):
        new_txt = re.sub(r"xin chào mèo con", "Hello Kitty", new_txt, flags=re.IGNORECASE)
    if re.search(r"\bmy melody\b", orig, re.IGNORECASE):
        new_txt = re.sub(r"giai điệu của tôi", "My Melody", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"Giai điệu của tôi", "My Melody", new_txt)
    if re.search(r"\bcinnamoroll\b", orig, re.IGNORECASE):
        new_txt = re.sub(r"khay bánh quế", "Khay Cinnamoroll", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"ghế quế", "ghế Cinnamoroll", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"Ghế quế", "Ghế Cinnamoroll", new_txt)

    # 7. Nook proper places & brands
    if re.search(r"\bnook'?s cranny\b", orig, re.IGNORECASE):
        new_txt = re.sub(r"ngóc ngách của Nook", "Nook's Cranny", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"Ngóc ngách của Nook", "Nook's Cranny", new_txt)
        new_txt = re.sub(r"Ngóc ngách", "Nook's Cranny", new_txt)
    if re.search(r"\bnook stop\b", orig, re.IGNORECASE):
        new_txt = re.sub(r"điểm dừng ngóc ngách", "Nook Stop", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"điểm dừng Nook", "Nook Stop", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"Điểm dừng ngóc ngách", "Nook Stop", new_txt)
        new_txt = re.sub(r"Điểm dừng Nook", "Nook Stop", new_txt)
    if re.search(r"\bnook shopping\b", orig, re.IGNORECASE):
        new_txt = re.sub(r"mua sắm ngóc ngách", "Nook Shopping", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"ngóc ngách mua sắm", "Nook Shopping", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"Mua sắm ngóc ngách", "Nook Shopping", new_txt)
        new_txt = re.sub(r"Ngóc ngách mua sắm", "Nook Shopping", new_txt)
        new_txt = re.sub(r"mua sắm Nook", "Nook Shopping", new_txt, flags=re.IGNORECASE)
    if re.search(r"\bbank of nook\b", orig, re.IGNORECASE):
        new_txt = re.sub(r"ngóc ngách ngân hàng", "Ngân hàng Nook", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"Ngóc ngách ngân hàng", "Ngân hàng Nook", new_txt)
    if re.search(r"\bnookphone\b", orig, re.IGNORECASE):
        new_txt = re.sub(r"điện thoại ngóc ngách", "NookPhone", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"điện thoại Nook", "NookPhone", new_txt, flags=re.IGNORECASE)

    # 8. Custom Designs / Pro Designs
    if re.search(r"\bcustom designs?\b", orig, re.IGNORECASE):
        new_txt = re.sub(r"thiết kế tùy chỉnh", "Custom Designs", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"Cổng thông tin thiết kế tùy chỉnh", "Cổng thông tin Custom Designs", new_txt, flags=re.IGNORECASE)
    if re.search(r"\bpro designs?\b", orig, re.IGNORECASE):
        new_txt = re.sub(r"thiết kế chuyên nghiệp", "Pro Designs", new_txt, flags=re.IGNORECASE)

    # 9. MenuDevice exact matches
    if orig == "Nook Miles+":
        new_txt = "Nook Miles+"
    elif orig == "DIY Recipes":
        new_txt = "Công thức DIY"
    elif orig == "DIY Recipes+":
        new_txt = "Công thức DIY+"
    elif orig == "Nook Shopping":
        new_txt = "Nook Shopping"
    elif orig == "Call Resident":
        new_txt = "Gọi cư dân"
    elif orig == "Best Friends List":
        new_txt = "Danh sách Bạn thân"
    elif orig == "Island Designer":
        new_txt = "Thiết kế đảo"
    elif orig == "Room Sketch":
        new_txt = "Phác thảo phòng"
    elif orig == "Island Life 101":
        new_txt = "Đời sống trên đảo 101"
    elif orig == "Pro Camera":
        new_txt = "Máy ảnh Pro"

    return new_txt

def run():
    print(f"Standardizing ACNH terminology across: {TRANSLATED_DIR}")
    standardize_item_files()
    
    total_files = 0
    modified_files = 0
    total_strings = 0
    modified_strings = 0
    modified_by_archive = {}

    for root, dirs, files in os.walk(TRANSLATED_DIR):
        for f in sorted(files):
            if not f.endswith(".json"):
                continue
            p = os.path.join(root, f)
            total_files += 1
            
            try:
                data = json.load(open(p, "r", encoding="utf-8"))
            except Exception as e:
                print(f"Error loading {p}: {e}")
                continue

            file_modified = False
            entries = data.get("entries", [])
            for entry in entries:
                total_strings += 1
                is_src_dst = "dst" in entry
                src = entry.get("src", entry.get("original", ""))
                dst = entry.get("dst", entry.get("text", ""))
                
                new_dst = standardize_text(src, dst)
                if new_dst != dst:
                    if is_src_dst:
                        entry["dst"] = new_dst
                    else:
                        entry["text"] = new_dst
                    modified_strings += 1
                    file_modified = True

            if file_modified:
                modified_files += 1
                arc = data.get("archive", os.path.basename(os.path.dirname(p)))
                modified_by_archive[arc] = modified_by_archive.get(arc, 0) + 1
                with open(p, "w", encoding="utf-8") as out_f:
                    json.dump(data, out_f, ensure_ascii=False, indent=2)

    print(f"\nCompleted terminology standardization:")
    print(f"  Files modified: {modified_files:,} / {total_files:,}")
    print(f"  Strings updated: {modified_strings:,} / {total_strings:,}")
    print("\nModified files by archive:")
    for arc, count in sorted(modified_by_archive.items()):
        print(f"  - {arc:20}: {count} files")

if __name__ == "__main__":
    run()
