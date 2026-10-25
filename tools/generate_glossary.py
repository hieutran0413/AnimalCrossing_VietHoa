#!/usr/bin/env python3
import os, sys, json, re

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS_DIR = os.path.join(REPO_ROOT, "docs")
TRANSLATED_DIR = os.path.join(REPO_ROOT, "translated")
STRING_DIR = os.path.join(TRANSLATED_DIR, "String_USen")
ITEM_DIR = os.path.join(STRING_DIR, "Item")
NPC_DIR = os.path.join(STRING_DIR, "Npc")

TAG_RE = re.compile(r"\{TAG:[0-9a-fA-F]+\}")

def clean_str(s):
    if not s:
        return ""
    # Strip TAG tags
    s = TAG_RE.sub("", s)
    # Strip non-printable / control codes
    s = s.replace("\ue265", "®").replace("\u0000", "").replace("\n", " ")
    return s.strip()

SECTIONS = [
    ("Sinh vật: Cá (Fish)", "STR_ItemName_31_Fish.msbt.json", "Cá"),
    ("Sinh vật: Côn trùng (Insects)", "STR_ItemName_30_Insect.msbt.json", "Côn trùng"),
    ("Sinh vật: Sinh vật biển lặn (Sea Creatures)", "STR_ItemName_32_DiveFish.msbt.json", "Sinh vật biển"),
    ("Dụng cụ & Bàn chế tạo (Tools & Workbenches)", "STR_ItemName_20_Tool.msbt.json", "Công cụ"),
    ("Nguyên liệu chế tạo (Crafting Materials)", "STR_ItemName_70_Craft.msbt.json", "Nguyên liệu"),
    ("Cây trồng, Hoa & Nông sản (Plants & Flowers)", "STR_ItemName_40_Plant.msbt.json", "Thực vật"),
    ("Turnip & Kinh tế chợ rau (Turnips)", "STR_ItemName_41_Turnip.msbt.json", "Turnip"),
    ("Vỏ sò bãi biển (Shells)", "STR_ItemName_33_Shell.msbt.json", "Vỏ sò"),
    ("Hóa thạch (Fossils)", "STR_ItemName_34_Fossil.msbt.json", "Hóa thạch"),
    ("Tác phẩm Nghệ thuật & Tượng điêu khắc (Art)", "STR_ItemName_01_Art.msbt.json", "Nghệ thuật"),
    ("Tượng Gyroid (Gyroids)", "STR_ItemName_35_Gyroid.msbt.json", "Gyroid"),
    ("Đĩa nhạc của K.K. Slider (Music)", "STR_ItemName_82_Music.msbt.json", "Âm nhạc"),
    ("Món ăn & Ẩm thực (Dishes & Cooking)", "STR_ItemName_02_Dishes.msbt.json", "Món ăn"),
    ("Ô & Dù che mưa nắng (Umbrellas)", "STR_ItemName_19_Umbrella.msbt.json", "Ô dù"),
    ("Hàng rào (Fences)", "STR_ItemName_83_Fence.msbt.json", "Hàng rào"),
    ("Cầu & Dốc đá (Bridges & Inclines)", "STR_ItemName_85_BridgeSlope.msbt.json", "Công trình"),
    ("Ngoại thất & Hộp thư (House Exterior & Mailbox)", "STR_ItemName_62_HousePost.msbt.json", "Ngoại thất"),
    ("Trang trí cửa nhà (Door Decorations)", "STR_ItemName_61_HouseDoorDeco.msbt.json", "Trang trí"),
    ("Mô hình Côn trùng của Flick (Insect Models)", "STR_ItemName_36_InsectToy.msbt.json", "Mô hình"),
    ("Mô hình Cá của C.J. (Fish Models)", "STR_ItemName_37_FishToy.msbt.json", "Mô hình"),
    ("Vật phẩm Sự kiện & Lễ hội (Event Items)", "STR_ItemName_81_Event.msbt.json", "Sự kiện"),
    ("Tiền tệ & Túi chuông Bells (Money & Bells)", "STR_ItemName_90_Money.msbt.json", "Tiền tệ"),
    ("Vật phẩm Đa dụng & Cầm tay (Etc & Handheld)", "STR_ItemName_80_Etc.msbt.json", "Vật phẩm"),
    ("Tường phòng (Room Wallpaper)", "STR_ItemName_50_RoomWall.msbt.json", "Tường"),
    ("Sàn nhà (Room Flooring)", "STR_ItemName_51_RoomFloor.msbt.json", "Sàn"),
    ("Thảm trải sàn (Room Rugs)", "STR_ItemName_52_RoomRug.msbt.json", "Thảm"),
    ("Ảnh Cư dân & NPC (Villager Photos)", "STR_ItemName_84_Bromide.msbt.json", "Ảnh"),
    ("Áp phích Cư dân & NPC (Villager Posters)", "STR_ItemName_86_Poster.msbt.json", "Áp phích"),
    ("Nội thất & Bộ sưu tập tên riêng (Furniture)", "STR_ItemName_00_Ftr.msbt.json", "Nội thất"),
]

def make_anchor(title):
    anchor = title.lower()
    anchor = re.sub(r"[^\w\s-]", "", anchor)
    anchor = re.sub(r"[\s_]+", "-", anchor)
    return anchor.strip("-")

def run():
    os.makedirs(DOCS_DIR, exist_ok=True)
    out_file = os.path.join(DOCS_DIR, "TRA_CUU_VAT_PHAM.md")
    print(f"Generating bilingual lookup glossary: {out_file}")

    md_lines = []
    md_lines.append("# BẢNG TRA CỨU SONG NGỮ VẬT PHẨM & NHÂN VẬT ANIMAL CROSSING: NEW HORIZONS")
    md_lines.append("")
    md_lines.append("> [!TIP]")
    md_lines.append("> **Hướng dẫn tìm kiếm:** Nhấn `Ctrl + F` (hoặc `Cmd + F` trên Mac / tìm trên trang của trình duyệt điện thoại) và gõ tên tiếng Anh hoặc tên tiếng Việt để tìm kiếm nhanh thông tin công thức chế tạo, mẹo bắt sinh vật hoặc wiki quốc tế.")
    md_lines.append("")
    md_lines.append("## MỤC LỤC TRA CỨU")
    md_lines.append("")
    md_lines.append("- [1. Thuật ngữ Hệ thống & Tính năng](#1-thuật-ngữ-hệ-thống--tính-năng)")
    md_lines.append("- [2. Nhân vật Đặc biệt (74 Special NPCs)](#2-nhân-vật-đặc-biệt-74-special-npcs)")
    md_lines.append("- [3. Cư dân Đảo (417 Dân làng / Villagers)](#3-cư-dân-đảo-417-dân-làng--villagers)")
    
    sec_num = 4
    for title, _, _ in SECTIONS:
        anchor = make_anchor(f"{sec_num}. {title}")
        md_lines.append(f"- [{sec_num}. {title}](#{anchor})")
        sec_num += 1
    
    md_lines.append("")
    md_lines.append("---")
    md_lines.append("")

    # Section 1: System & Mechanics
    md_lines.append("## 1. THUẬT NGỮ HỆ THỐNG & TÍNH NĂNG")
    md_lines.append("")
    md_lines.append("| Tên tiếng Anh (Search Key) | Tên tiếng Việt trong game | Ghi chú & Ý nghĩa |")
    md_lines.append("| :--- | :--- | :--- |")
    
    system_terms = [
        ("DIY", "DIY / Chế tạo DIY", "Hệ thống tự chế tạo đồ vật"),
        ("DIY Recipe(s)", "Công thức DIY", "Thẻ học công thức chế tạo đồ nội thất/công cụ"),
        ("DIY Recipes+", "Công thức DIY+", "Ứng dụng mở rộng nâng cao trên NookPhone"),
        ("DIY workbench", "Bàn chế tạo DIY", "Bàn dùng để chế tạo và tu sửa vật phẩm"),
        ("Simple DIY workbench", "Bàn chế tạo DIY đơn giản", "Bàn chế tạo ban đầu làm từ gỗ"),
        ("Mini DIY workbench", "Bàn chế tạo DIY mini", "Bàn chế tạo cỡ nhỏ 1 ô"),
        ("Ironwood DIY workbench", "Bàn chế tạo DIY Ironwood", "Bàn chế tạo cao cấp thuộc set Ironwood"),
        ("Bells", "Bells", "Đơn vị tiền tệ chính của game"),
        ("Poki", "Poki", "Đơn vị tiền tệ tại khu nghỉ dưỡng DLC Happy Home"),
        ("Nook Miles", "Nook Miles", "Điểm tích lũy khi hoàn thành nhiệm vụ đảo"),
        ("Nook Miles+", "Nook Miles+", "Hệ thống nhiệm vụ ngắn hạn tích lũy liên tục"),
        ("Nook Miles Ticket", "Vé Nook Miles", "Vé bay ra đảo hoang dã"),
        ("Turnip / Turnips", "Turnip", "Củ cải mua bán trên thị trường chứng khoán Sow Joan's"),
        ("Stalk Market", "Stalk Market", "Thị trường mua bán Turnip kiếm lời"),
        ("Nook's Cranny", "Nook's Cranny", "Cửa hàng bách hóa của Timmy & Tommy"),
        ("Nook Stop", "Nook Stop", "Cây ATM giao dịch tại Tòa thị chính"),
        ("Nook Shopping", "Nook Shopping", "Dịch vụ đặt hàng qua mạng Nook"),
        ("Bank of Nook", "Ngân hàng Nook", "Hệ thống gửi tiền và trả góp nhà"),
        ("NookPhone", "NookPhone", "Điện thoại thông minh cá nhân của người chơi"),
        ("Critterpedia", "Critterpedia", "Bách khoa toàn thư sinh vật đã bắt"),
        ("Dream Address (DA)", "Dream Address", "Địa chỉ giấc mơ thăm đảo người chơi khác"),
        ("Custom Designs", "Custom Designs", "Ứng dụng tự thiết kế hoa văn, trang phục"),
        ("Pro Designs", "Pro Designs", "Ứng dụng thiết kế chuyên nghiệp mở rộng"),
        ("Island Designer", "Thiết kế đảo", "Công cụ quy hoạch địa hình, sông hồ, vách núi"),
        ("The Roost", "The Roost", "Quán cà phê ấm cúng của bác bồ câu Brewster"),
        ("Dodo Airlines (DAL)", "Dodo Airlines", "Hãng hàng không đảo của Orville & Wilbur"),
    ]
    for eng, vie, note in system_terms:
        md_lines.append(f"| **{eng}** | {vie} | {note} |")
    md_lines.append("")

    # Section 2: Special NPCs
    md_lines.append("## 2. NHÂN VẬT ĐẶC BIỆT (74 SPECIAL NPCS)")
    md_lines.append("")
    md_lines.append("| Tên tiếng Anh (Search Key) | Tên tiếng Việt trong game | Vai trò / Đặc điểm |")
    md_lines.append("| :--- | :--- | :--- |")
    snpc_p = os.path.join(NPC_DIR, "STR_SNpcName.msbt.json")
    if os.path.exists(snpc_p):
        d = json.load(open(snpc_p, "r", encoding="utf-8"))
        for e in sorted(d.get("entries", []), key=lambda x: clean_str(x["src"])):
            eng = clean_str(e["src"])
            vie = clean_str(e.get("dst", e["src"]))
            md_lines.append(f"| **{eng}** | {vie} | Nhân vật đặc biệt ({e.get('label', '')}) |")
    md_lines.append("")

    # Section 3: Villagers
    md_lines.append("## 3. CƯ DÂN ĐẢO (417 DÂN LÀNG / VILLAGERS)")
    md_lines.append("")
    md_lines.append("| Tên tiếng Anh (Search Key) | Tên tiếng Việt trong game | Mã cư dân (ID) |")
    md_lines.append("| :--- | :--- | :--- |")
    nnpc_p = os.path.join(NPC_DIR, "STR_NNpcName.msbt.json")
    if os.path.exists(nnpc_p):
        d = json.load(open(nnpc_p, "r", encoding="utf-8"))
        for e in sorted(d.get("entries", []), key=lambda x: clean_str(x["src"])):
            eng = clean_str(e["src"])
            vie = clean_str(e.get("dst", e["src"]))
            md_lines.append(f"| **{eng}** | {vie} | Dân làng ({e.get('label', '')}) |")
    md_lines.append("")

    # Item Sections
    sec_num = 4
    total_items = 0
    for title, fname, cat in SECTIONS:
        md_lines.append(f"## {sec_num}. {title.upper()}")
        md_lines.append("")
        md_lines.append(f"| Tên tiếng Anh (Search Key) | Tên tiếng Việt trong game | Phân loại |")
        md_lines.append(f"| :--- | :--- | :--- |")
        
        fp = os.path.join(ITEM_DIR, fname)
        if os.path.exists(fp):
            d = json.load(open(fp, "r", encoding="utf-8"))
            entries = d.get("entries", [])
            seen = set()
            for e in entries:
                eng = clean_str(e["src"])
                vie = clean_str(e.get("dst", e["src"]))
                if not eng or (eng, vie) in seen:
                    continue
                seen.add((eng, vie))
                md_lines.append(f"| **{eng}** | {vie} | {cat} |")
                total_items += 1
        md_lines.append("")
        sec_num += 1

    with open(out_file, "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines) + "\n")

    print(f"Glossary generated successfully!")
    print(f"  Total items cataloged: {total_items:,}")
    print(f"  Total markdown lines: {len(md_lines):,}")
    print(f"  File size: {os.path.getsize(out_file):,} bytes")

if __name__ == "__main__":
    run()
