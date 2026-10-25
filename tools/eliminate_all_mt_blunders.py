#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/eliminate_all_mt_blunders.py
Master audit and rectification engine for Animal Crossing New Horizons Vietnamese Translation.
Eliminates all nonsensical machine translations across all 3,086 JSON files in translated/.
Strictly restores personas (Tom Nook: tôi/chúng tôi - cậu, catchphrase "Vâng, vâng!").
"""

import json
import glob
import os
import re

REPO_DIR = "/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa"
TRANSLATED_DIR = os.path.join(REPO_DIR, "translated")

stats = {
    "files_scanned": 0,
    "files_modified": 0,
    "tom_nook_fixed": 0,
    "keyboard_fixed": 0,
    "charamake_fixed": 0,
    "dialog_msg_fixed": 0,
    "flower_plant_fixed": 0,
    "bug_off_fixed": 0,
    "stalk_market_fixed": 0,
    "assess_fossils_fixed": 0,
    "feathers_fixed": 0,
    "vanity_fixed": 0,
    "pocket_space_fixed": 0,
    "pockets_stuffed_fixed": 0,
    "fans_fixed": 0,
    "tanks_fixed": 0,
    "idioms_fixed": 0,
    "diy_recipe_fixed": 0,
}

def fix_tom_nook_prologue3():
    """Tutorials_Prologue3_Orientation1.msbt.json: Restore Tom Nook persona for 007-013, 103-112."""
    fpath = os.path.join(TRANSLATED_DIR, "Tutorials_USen", "Tutorials_Prologue3_Orientation1.msbt.json")
    if not os.path.exists(fpath): return
    with open(fpath, "r", encoding="utf-8") as f:
        d = json.load(f)
    
    modified = False
    for e in d.get("entries", []):
        lbl = e.get("label", "")
        dst = e.get("dst", "")
        # Tom Nook lines: 007-013, 103-112
        if lbl in ["008_02", "009", "010", "011", "012", "013", "103", "104", "105", "106", "107", "108", "109", "110", "111", "112"]:
            old_dst = dst
            # Specific label overrides for perfect natural Vietnamese
            if lbl == "008_02":
                dst = re.sub(r"Tên em là", "Tên tôi là", dst)
                dst = re.sub(r"và em là", "và tôi là", dst)
                dst = re.sub(r"hòn đảo mới của mình\.", "hòn đảo mới của các bạn.", dst)
            elif lbl == "103":
                dst = re.sub(r"cư dân mới của tụi em\?", "cư dân mới của chúng tôi?", dst)
                dst = re.sub(r"Chào mừng mình đến với!", "Chào mừng cậu đến với!", dst)
                dst = re.sub(r"Em là Tom Nook", "Tôi là Tom Nook", dst)
            else:
                # General Tom Nook replacements
                dst = re.sub(r"\bEm\b", "Tôi", dst)
                dst = re.sub(r"\bem\b", "tôi", dst)
                dst = re.sub(r"\btụi em\b", "chúng tôi", dst)
                dst = re.sub(r"\bmình\b", "cậu", dst)
            if dst != old_dst:
                e["dst"] = dst
                modified = True
                stats["tom_nook_fixed"] += 1
    
    if modified:
        with open(fpath, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
        stats["files_modified"] += 1

def fix_tom_nook_prologue4():
    """Tutorials_Prologue4_Orientation3.msbt.json: Tom Nook leads bonfire."""
    fpath = os.path.join(TRANSLATED_DIR, "Tutorials_USen", "Tutorials_Prologue4_Orientation3.msbt.json")
    if not os.path.exists(fpath): return
    with open(fpath, "r", encoding="utf-8") as f:
        d = json.load(f)
    
    modified = False
    for e in d.get("entries", []):
        dst = e.get("dst", "")
        old_dst = dst
        # Specific fixes
        dst = re.sub(r"Chào mừng mọi người quay trở lại! Em hi vọng", "Chào mừng mọi người quay trở lại! Tôi hi vọng", dst)
        dst = re.sub(r"Tụi em cần một vài món đồ cơ bản", "Chúng ta cần một vài món đồ cơ bản", dst)
        dst = re.sub(r"Vì tất cả tụi em sẽ cùng sinh sống", "Vì tất cả chúng ta sẽ cùng sinh sống", dst)
        dst = re.sub(r"và em sẽ đi nhặt củi", "và tôi sẽ đi nhặt củi", dst)
        dst = re.sub(r"em muốn bàn chút về", "tôi muốn bàn chút về", dst)
        dst = re.sub(r"Mình chưa rõ cành cây", "Cậu chưa rõ cành cây", dst)
        dst = re.sub(r"Em tin rằng", "Tôi tin rằng", dst)
        dst = re.sub(r"\bEm\b", "Tôi", dst)
        dst = re.sub(r"\bem\b", "tôi", dst)
        dst = re.sub(r"\btụi em\b", "chúng tôi", dst)
        if dst != old_dst:
            e["dst"] = dst
            modified = True
            stats["tom_nook_fixed"] += 1
            
    if modified:
        with open(fpath, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
        stats["files_modified"] += 1

def fix_rco_folder():
    """TalkSNpc_USen/rco/*.json: Fix residual em/anh/chi in Tom Nook dialogues."""
    rco_dir = os.path.join(TRANSLATED_DIR, "TalkSNpc_USen", "rco")
    for fpath in glob.glob(os.path.join(rco_dir, "*.json")):
        with open(fpath, "r", encoding="utf-8") as f:
            d = json.load(f)
        modified = False
        for e in d.get("entries", []):
            dst = e.get("dst", "")
            lbl = e.get("label", "")
            old_dst = dst
            
            # SP_rco_04_DonationReward.msbt.json label 012_07
            if "DonationReward" in fpath and "012_07" in lbl:
                dst = re.sub(r"Em vừa gửi cho anh một số DIY\s*công thức.*yêu cầu gỗ", "Tôi vừa gửi cho cậu một số công thức DIY cần gỗ", dst)
                dst = re.sub(r"Em vừa gửi cho anh", "Tôi vừa gửi cho cậu", dst)
            if "DonationReward" in fpath and "015_03" in lbl:
                dst = re.sub(r"Ừ, ừ", "Vâng, vâng!", dst)
                dst = re.sub(r"Em có nhớ không", "Cậu có nhớ không", dst)
            if "IslandDevelopment" in fpath and "163_01_01" in lbl:
                dst = re.sub(r"Em sẽ cố gắng hết sức", "Tôi sẽ cố gắng hết sức", dst)
            
            # Dialogue choice fixes when player answers Tom Nook
            if dst.strip() in ["Vâng, nhờ tụi em!", "Vâng, nhờ tụi em.", "{TAG:0e0028002500040000cd0000}Vâng, nhờ tụi em!"]:
                dst = dst.replace("nhờ tụi em", "nhờ bác")
            
            # Catchphrase enforcement
            dst = re.sub(r"\bỪ, ừ\b", "Vâng, vâng!", dst)
            
            if dst != old_dst:
                e["dst"] = dst
                modified = True
                stats["tom_nook_fixed"] += 1
                
        if modified:
            with open(fpath, "w", encoding="utf-8") as f:
                json.dump(d, f, ensure_ascii=False, indent=2)
            stats["files_modified"] += 1

def fix_keyboard_and_ui():
    """System_USen/ETC_Swkbd, LayoutMsg_USen/CharaMake, CharaMakeMap, CloudIslandMap."""
    # 1. Swkbd
    swkbd_path = os.path.join(TRANSLATED_DIR, "System_USen", "ETC_Swkbd.msbt.json")
    if os.path.exists(swkbd_path):
        with open(swkbd_path, "r", encoding="utf-8") as f:
            d = json.load(f)
        for e in d.get("entries", []):
            if e.get("label") == "006":
                e["dst"] = "Dấu cách"
                stats["keyboard_fixed"] += 1
        with open(swkbd_path, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
        stats["files_modified"] += 1
        
    # 2. CharaMake
    cm_path = os.path.join(TRANSLATED_DIR, "LayoutMsg_USen", "CharaMake.msbt.json")
    if os.path.exists(cm_path):
        with open(cm_path, "r", encoding="utf-8") as f:
            d = json.load(f)
        for e in d.get("entries", []):
            lbl = e.get("label", "")
            if lbl == "0499":
                e["dst"] = "Chọn thiết lập diện mạo."
                stats["charamake_fixed"] += 1
            elif lbl == "0501":
                e["dst"] = "Diện mạo này ổn rồi chứ?"
                stats["charamake_fixed"] += 1
            elif lbl == "0601":
                e["dst"] = "(Bạn có thể đổi lại diện mạo sau.)"
                stats["charamake_fixed"] += 1
            elif lbl == "0701":
                e["dst"] = "Chụp lại."
                stats["charamake_fixed"] += 1
            elif lbl == "1001":
                e["dst"] = "Họa mặt"
                stats["charamake_fixed"] += 1
        with open(cm_path, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
        stats["files_modified"] += 1
        
    # 3. Map selections: Nghĩ lại -> Chọn lại
    for mp in ["LayoutMsg_USen/CharaMakeMap.msbt.json", "LayoutMsg_USen/CloudIslandMap.msbt.json"]:
        fpath = os.path.join(TRANSLATED_DIR, mp)
        if os.path.exists(fpath):
            with open(fpath, "r", encoding="utf-8") as f:
                d = json.load(f)
            for e in d.get("entries", []):
                if e.get("dst") == "Nghĩ lại.":
                    e["dst"] = "Chọn lại."
                    stats["charamake_fixed"] += 1
            with open(fpath, "w", encoding="utf-8") as f:
                json.dump(d, f, ensure_ascii=False, indent=2)
            stats["files_modified"] += 1

def fix_dialog_msg():
    """Dialog_USen/DIALOG_Msg.msbt.json: Vanity, appearance, french cleanup, tips."""
    dlg_path = os.path.join(TRANSLATED_DIR, "Dialog_USen", "DIALOG_Msg.msbt.json")
    if not os.path.exists(dlg_path): return
    with open(dlg_path, "r", encoding="utf-8") as f:
        d = json.load(f)
    
    modified = False
    for e in d.get("entries", []):
        lbl = e.get("label", "")
        dst = e.get("dst", "")
        old_dst = dst
        
        # French residual strings
        if lbl in ["1330", "1334"]:
            dst = "Tên nhân vật và một số thành phần giao diện có thể khác nhau tùy ngôn ngữ. Bạn vẫn muốn bắt đầu chơi chứ?"
        
        # Tips
        if lbl == "2603_a" and "Giữ tiền boa" in dst:
            dst = "Tắt mẹo chơi"
        if lbl == "2603_b" and "tiền boa" in dst.lower():
            dst = "Bật mẹo chơi"
            
        # Vanity in mirror
        dst = re.sub(r"gương hoặc phù phiếm", "gương soi hoặc bàn trang điểm", dst)
        dst = re.sub(r"Thay đổi giao diện của bạn tại", "Đổi diện mạo của bạn trước", dst)
        
        if dst != old_dst:
            e["dst"] = dst
            modified = True
            stats["dialog_msg_fixed"] += 1
            
    if modified:
        with open(dlg_path, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
        stats["files_modified"] += 1

def fix_flowers_and_plants():
    """String_USen/Sp/STR_Flower and String_USen/Item/STR_ItemName_40_Plant."""
    # 1. STR_Flower.msbt.json
    fl_path = os.path.join(TRANSLATED_DIR, "String_USen", "Sp", "STR_Flower.msbt.json")
    if os.path.exists(fl_path):
        with open(fl_path, "r", encoding="utf-8") as f:
            d = json.load(f)
        for e in d.get("entries", []):
            lbl = e.get("label", "")
            if lbl == "001": # cosmos
                e["dst"] = "{TAG:0e00320000000400000103cd}hoa cánh bướm"
                stats["flower_plant_fixed"] += 1
            elif lbl == "008": # mum
                e["dst"] = "{TAG:0e00320000000400000103cd}hoa cúc"
                stats["flower_plant_fixed"] += 1
            elif lbl == "006": # windflower
                e["dst"] = "{TAG:0e00320000000400000103cd}hoa phong quỳ"
                stats["flower_plant_fixed"] += 1
            elif lbl == "007": # hyacinth
                e["dst"] = "{TAG:0e00320000000400000103cd}hoa dạ lan hương"
                stats["flower_plant_fixed"] += 1
            elif lbl == "105": # tea olive
                e["dst"] = "{TAG:0e00320000000400000103cd}hoa mộc tê"
                stats["flower_plant_fixed"] += 1
        with open(fl_path, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
        stats["files_modified"] += 1

    # 2. Plant items (STR_ItemName_40_Plant)
    p_path = os.path.join(TRANSLATED_DIR, "String_USen", "Item", "STR_ItemName_40_Plant.msbt.json")
    if os.path.exists(p_path):
        with open(p_path, "r", encoding="utf-8") as f:
            d = json.load(f)
        plant_mapping = {
            "white-azalea start": "cây giống đỗ quyên trắng",
            "white-azalea starts": "cây giống đỗ quyên trắng",
            "red-hibiscus start": "cây giống dâm bụt đỏ",
            "red-hibiscus starts": "cây giống dâm bụt đỏ",
            "holly start": "cây giống ô rô",
            "holly starts": "cây giống ô rô",
            "pink-azalea start": "cây giống đỗ quyên hồng",
            "pink-azalea starts": "cây giống đỗ quyên hồng",
            "yellow-hibiscus start": "cây giống dâm bụt vàng",
            "yellow-hibiscus starts": "cây giống dâm bụt vàng",
            "pink-hydrangea start": "cây giống cẩm tú cầu hồng",
            "pink-hydrangea starts": "cây giống cẩm tú cầu hồng",
            "blue-hydrangea start": "cây giống cẩm tú cầu xanh",
            "blue-hydrangea starts": "cây giống cẩm tú cầu xanh",
            "yellow-tea-olive start": "cây giống mộc tê vàng",
            "yellow-tea-olive starts": "cây giống mộc tê vàng",
            "orange-tea-olive start": "cây giống mộc tê cam",
            "orange-tea-olive starts": "cây giống mộc tê cam",
            "red-camellia start": "cây giống hoa trà đỏ",
            "red-camellia starts": "cây giống hoa trà đỏ",
            "pink-camellia start": "cây giống hoa trà hồng",
            "pink-camellia starts": "cây giống hoa trà hồng",
            "pink-plumeria start": "cây giống hoa sứ hồng",
            "pink-plumeria starts": "cây giống hoa sứ hồng",
            "white-plumeria start": "cây giống hoa sứ trắng",
            "white-plumeria starts": "cây giống hoa sứ trắng",
            "tomato start": "cây giống cà chua",
            "tomato starts": "cây giống cà chua",
            "wheat start": "cây giống lúa mì",
            "wheat starts": "cây giống lúa mì",
            "sugarcane start": "cây giống mía",
            "sugarcane starts": "cây giống mía",
            "carrot start": "cây giống cà rốt",
            "carrot starts": "cây giống cà rốt",
            "pumpkin start": "cây giống bí ngô",
            "pumpkin starts": "cây giống bí ngô",
        }
        for e in d.get("entries", []):
            src_clean = re.sub(r"\{TAG:[^}]+\}", "", e.get("src", "")).strip()
            if src_clean in plant_mapping:
                # keep tag prefix
                tag_match = re.match(r"^(\{TAG:[^}]+\})", e.get("dst", ""))
                tag_prefix = tag_match.group(1) if tag_match else ""
                e["dst"] = tag_prefix + plant_mapping[src_clean]
                stats["flower_plant_fixed"] += 1
        with open(p_path, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
        stats["files_modified"] += 1

    # 3. PhotoStudioList item names
    ps_path = os.path.join(TRANSLATED_DIR, "String_USen", "Item", "STR_ItemName_91_PhotoStudioList.msbt.json")
    if os.path.exists(ps_path):
        with open(ps_path, "r", encoding="utf-8") as f:
            d = json.load(f)
        for e in d.get("entries", []):
            src_clean = re.sub(r"\{TAG:[^}]+\}", "", e.get("src", "")).strip()
            if src_clean == "shrub start":
                tag_match = re.match(r"^(\{TAG:[^}]+\})", e.get("dst", ""))
                e["dst"] = (tag_match.group(1) if tag_match else "") + "cây bụi giống"
                stats["flower_plant_fixed"] += 1
            elif src_clean == "produce start":
                tag_match = re.match(r"^(\{TAG:[^}]+\})", e.get("dst", ""))
                e["dst"] = (tag_match.group(1) if tag_match else "") + "cây giống nông sản"
                stats["flower_plant_fixed"] += 1
        with open(ps_path, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
        stats["files_modified"] += 1

def scan_and_fix_all_files():
    """Iterate through all 3,086 JSON files and fix all remaining MT patterns."""
    all_files = glob.glob(os.path.join(TRANSLATED_DIR, "**/*.json"), recursive=True)
    stats["files_scanned"] = len(all_files)
    
    for fpath in all_files:
        with open(fpath, "r", encoding="utf-8") as f:
            try:
                d = json.load(f)
            except Exception:
                continue
                
        entries = d.get("entries", []) if isinstance(d, dict) else []
        modified = False
        
        for e in entries:
            dst = e.get("dst", "")
            src = e.get("src", "")
            lbl = e.get("label", "")
            old_dst = dst
            
            # 1. Bug-Off -> Hội thi Bắt sâu
            if re.search(r"\blỗi tắt\b", dst, re.I):
                dst = re.sub(r"\bLỗi tắt\b", "Hội thi Bắt sâu", dst)
                dst = re.sub(r"\blỗi tắt\b", "Hội thi Bắt sâu", dst)
                stats["bug_off_fixed"] += 1
                
            # 2. Stalk Market -> Chợ Turnip
            if re.search(r"thị trường rình rập", dst, re.I):
                dst = re.sub(r"[Tt]hị trường rình rập", "Chợ Turnip", dst)
                stats["stalk_market_fixed"] += 1
                
            # 3. Assess fossils -> Giám định hóa thạch
            if re.search(r"đánh giá hóa thạch", dst, re.I):
                dst = re.sub(r"[Đđ]ánh [Gg]iá [Hh]óa [Tt]hạch", "Giám Định Hóa Thạch", dst)
                dst = re.sub(r"[Đđ]ánh giá hóa thạch", "giám định hóa thạch", dst)
                dst = re.sub(r"[Đđ]ánh giá những hóa thạch", "giám định những hóa thạch", dst)
                stats["assess_fossils_fixed"] += 1
                
            # 4. By my feathers! -> Trời đất ơi!
            if re.search(r"lông vũ của tôi", dst, re.I):
                dst = re.sub(r"Lông vũ của tôi,?", "Trời đất ơi,", dst)
                dst = re.sub(r"Lông vũ của tôi!", "Trời đất ơi!", dst)
                dst = re.sub(r"lông vũ của tôi", "trời đất ơi", dst)
                stats["feathers_fixed"] += 1
                
            # 5. Vanity -> Bàn trang điểm
            if "phù phiếm" in dst.lower() and ("vanity" in src.lower() or "mirror" in src.lower() or "Ftr" in fpath):
                dst = re.sub(r"[Ss]ự phù phiếm của ngày Bunny", "Bàn trang điểm Bunny Day", dst)
                dst = re.sub(r"[Ss]ự phù phiếm đơn giản", "Bàn trang điểm đơn giản", dst)
                dst = re.sub(r"[Pp]hù phiếm", "bàn trang điểm", dst)
                dst = re.sub(r"[Ss]ự phù phiếm", "bàn trang điểm", dst)
                stats["vanity_fixed"] += 1
                
            # 6. Pocket space -> chỗ trống trong túi đồ
            if re.search(r"không gian (bỏ túi|trong túi)", dst, re.I):
                dst = re.sub(r"[Kk]hông gian bỏ túi", "chỗ trống trong túi đồ", dst)
                dst = re.sub(r"[Kk]hông gian trong túi( đồ)?", "chỗ trống trong túi đồ", dst)
                stats["pocket_space_fixed"] += 1
                
            # 7. Pockets are stuffed -> túi đồ đã chật ních / đầy ắp
            if re.search(r"nhồi bông", dst, re.I) and ("stuffed" in src.lower() or "pocket" in src.lower()):
                dst = re.sub(r"túi của mình rồi nhồi bông", "túi đồ của mình đã chật ních rồi", dst)
                dst = re.sub(r"túi.*bị nhồi bông", "túi đồ đã đầy ắp", dst)
                dst = re.sub(r"nhồi bông", "đầy ắp", dst)
                stats["pockets_stuffed_fixed"] += 1
                
            # 8. Uchiwa fan -> Quạt giấy Uchiwa
            if "Người hâm mộ uchiwa của Nook Inc." in dst:
                dst = dst.replace("Người hâm mộ uchiwa của Nook Inc.", "Quạt giấy Uchiwa Nook Inc.")
                stats["fans_fixed"] += 1
            elif "người hâm mộ uchiwa" in dst.lower():
                dst = re.sub(r"[Nn]gười hâm mộ [Uu]chiwa", "Quạt giấy Uchiwa", dst)
                dst = re.sub(r"những người hâm mộ uchiwa của họ", "những chiếc quạt Uchiwa của họ", dst)
                stats["fans_fixed"] += 1
            elif "fan uchiwa" in dst.lower():
                dst = re.sub(r"[Ff]an uchiwa", "Quạt giấy Uchiwa", dst)
                stats["fans_fixed"] += 1
            elif re.search(r"Những người hâm mộ đó thật tuyệt vời.*dễ rách", dst):
                dst = re.sub(r"Những người hâm mộ đó thật tuyệt vời\. Họ thật xinh đẹp, và chúng cực kỳ tiện dụng khi nó được nóng bức\. Giá như họ đừng dễ rách như vậy\.",
                             "Mấy chiếc quạt đó ngầu thật đấy. Vừa đẹp lại vừa cực kỳ tiện khi trời nóng. Giá mà chúng không dễ rách như vậy.", dst)
                stats["fans_fixed"] += 1
                
            # 9. Fish tank / Tank tops -> Bể cá / Áo ba lỗ
            if "trong xe tăng" in dst and "fish in a tank" in src.lower():
                dst = dst.replace("trong xe tăng", "trong bể cá")
                stats["tanks_fixed"] += 1
            if "chiếc xe tăng" in dst and "tank" in src.lower() and ("fish" in src.lower() or "underwater" in src.lower() or "Museum" in fpath):
                dst = dst.replace("chiếc xe tăng", "bể cá")
                dst = dst.replace("xe tăng", "bể cá")
                stats["tanks_fixed"] += 1
            if "xe tăng" in dst and re.search(r"tank\s*top", src, re.I):
                dst = re.sub(r"xe tăng\s+ngọn\s+xuất hiện trong tâm trí", "áo ba lỗ xuất hiện ngay trong đầu", dst)
                dst = re.sub(r"xe tăng\s+ngọn", "áo ba lỗ", dst)
                dst = re.sub(r"xe tăng", "áo ba lỗ", dst)
                stats["tanks_fixed"] += 1
                
            # 10. Flower Mum items: Mum cushion, crown, wreath
            if re.search(r"\b(đệm mẹ|vòng hoa mẹ|vương miện (của )?mẹ)\b", dst, re.I):
                dst = re.sub(r"[Đđ]ệm mẹ", "Đệm hoa cúc", dst)
                dst = re.sub(r"[Vv]òng hoa mẹ", "Vòng hoa cúc", dst)
                dst = re.sub(r"[Vv]ương miện (của )?mẹ", "Vương miện hoa cúc", dst)
                stats["flower_plant_fixed"] += 1
            if "cây đũa phép của mẹ" in dst and "mums wand" in src.lower():
                dst = dst.replace("cây đũa phép của mẹ", "Đũa hoa cúc")
                stats["flower_plant_fixed"] += 1
                
            # 11. Flower Cosmos items: Cosmos crown, shower, wreath, wand
            if re.search(r"\b(vương miện vũ trụ|cơn mưa vũ trụ|vòng hoa vũ trụ|đũa phép vũ trụ)\b", dst, re.I):
                dst = re.sub(r"[Vv]ương miện vũ trụ", "Vương miện hoa cánh bướm", dst)
                dst = re.sub(r"[Cc]ơn mưa vũ trụ", "Vòi sen hoa cánh bướm", dst)
                dst = re.sub(r"[Vv]òng hoa vũ trụ", "Vòng hoa cánh bướm", dst)
                dst = re.sub(r"[Đđ]ũa phép vũ trụ", "Đũa hoa cánh bướm", dst)
                stats["flower_plant_fixed"] += 1
            if "Mũ họa tiết vũ trụ" in dst and "Cosmos" in src:
                dst = dst.replace("Mũ họa tiết vũ trụ", "Mũ họa tiết hoa cánh bướm")
                stats["flower_plant_fixed"] += 1
            if "hoa tulip đẹp như hoa păng-xê và vũ trụ" in dst:
                dst = dst.replace("hoa tulip đẹp như hoa păng-xê và vũ trụ", "hoa tulip đẹp như hoa păng-xê và hoa cánh bướm")
                stats["flower_plant_fixed"] += 1
                
            # 12. Green thumb -> mát tay trồng cây / khéo làm vườn
            if re.search(r"ngón tay cái.*xanh", dst, re.I):
                dst = re.sub(r"Làm tốt lắm,\s*Ngón tay cái màu xanh lá cây!", "Làm tốt lắm, Tay Trồng cây Cừ khôi!", dst)
                dst = re.sub(r"những nụ ngón tay cái màu xanh lá cây!", "những người bạn cùng yêu cây cối!", dst)
                dst = re.sub(r"ngón tay cái xanh nhất xung quanh", "người quá mát tay làm vườn", dst)
                dst = re.sub(r"ngón tay cái xanh nhất bạn sẽ thấy", "mát tay làm vườn nhất bạn từng gặp", dst)
                dst = re.sub(r"một ngón tay cái xanh đầy tham vọng", "người đam mê làm vườn", dst)
                dst = re.sub(r"Ngón tay cái màu xanh lá cây của bạn đang lộ ra!", "Trông cậu rất có khiếu làm vườn đấy!", dst)
                dst = re.sub(r"có ngón tay cái màu xanh( lá cây)?", "rất khéo tay làm vườn", dst)
                dst = re.sub(r"ngón tay cái màu xanh( lá cây)?", "mát tay trồng cây", dst)
                dst = re.sub(r"ngón tay cái xanh", "mát tay làm vườn", dst)
                stats["idioms_fixed"] += 1
                
            # 13. Idioms
            # call it a day -> nghỉ ngơi thôi
            if re.search(r"gọi nó là một ngày", dst, re.I):
                dst = re.sub(r"Gọi nó là một ngày\?", "Hôm nay nghỉ ngơi thôi chứ?", dst)
                dst = re.sub(r"gọi nó là một ngày", "nghỉ ngơi cho xong việc hôm nay", dst)
                stats["idioms_fixed"] += 1
            # under the weather -> trong người không khỏe
            if re.search(r"dưới thời tiết", dst, re.I):
                dst = re.sub(r"đang cảm thấy khá\s+dưới thời tiết", "thấy trong người không được khỏe", dst)
                dst = re.sub(r"dưới thời tiết", "trong người không khỏe", dst)
                stats["idioms_fixed"] += 1
            # sweet tooth -> hảo ngọt
            if re.search(r"răng ngọt", dst, re.I):
                dst = re.sub(r"Cháu có\s+một chiếc răng ngọt ngào\?", "Cháu có thích đồ ngọt không?", dst)
                dst = re.sub(r"răng ngọt ngào", "thích đồ ngọt", dst)
                stats["idioms_fixed"] += 1
            # cut corners -> bớt xén
            if re.search(r"cắt góc", dst, re.I) and "corner" in src.lower():
                dst = re.sub(r"đừng cắt góc nào nhé", "đừng có làm ăn bớt xén đấy nhé", dst)
                dst = re.sub(r"cắt góc", "làm ẩu bớt xén", dst)
                stats["idioms_fixed"] += 1
            # on the house / spend on one's home
            if "trên ngôi nhà mơ ước của một người" in dst:
                dst = dst.replace("trên ngôi nhà mơ ước của một người", "cho ngôi nhà mơ ước của mình")
                stats["idioms_fixed"] += 1
            elif "trên ngôi nhà" in dst and "on the house" in src.lower():
                dst = re.sub(r"trên ngôi nhà", "quán đãi đấy", dst)
                stats["idioms_fixed"] += 1
            # bark at me (K.K.) -> nói tôi nghe nào
            if "Hãy sủa tôi đi" in dst and "Bark at me" in src:
                dst = dst.replace("Hãy sủa tôi đi", "Nói cho tôi nghe đi nào.")
                stats["idioms_fixed"] += 1
            # fire up imagination -> khơi gợi trí tưởng tượng
            if "cần sa thải" in dst and "fire" in src.lower():
                dst = re.sub(r"chính xác là thứ chị cần sa thải\s+khơi gợi trí tưởng tượng của chị", "thứ chị cần để khơi dậy nguồn cảm hứng sáng tạo", dst)
                dst = re.sub(r"cần sa thải\s+khơi gợi", "khơi dậy", dst)
                stats["idioms_fixed"] += 1
            # retake in otg WherearenFacility
            if "Chúng tôi sẽ thi lại" in dst or "We\'ll do a retake" in src:
                dst = re.sub(r"[Tt]hi lại", "chụp lại", dst)
                stats["charamake_fixed"] += 1
                
            # 14. DIY recipes requiring materials -> công thức DIY cần [vật liệu]
            if re.search(r"công thức nấu ăn.*(gỗ|đá|sắt|đất sét|cành cây|vỏ sò)", dst, re.I):
                dst = re.sub(r"công thức nấu ăn", "công thức chế tạo DIY", dst)
                stats["diy_recipe_fixed"] += 1
                
            if dst != old_dst:
                e["dst"] = dst
                modified = True
                
        if modified:
            with open(fpath, "w", encoding="utf-8") as f:
                json.dump(d, f, ensure_ascii=False, indent=2)
            stats["files_modified"] += 1

def main():
    print("=== STARTING MASTER RECTIFICATION ===")
    fix_tom_nook_prologue3()
    fix_tom_nook_prologue4()
    fix_rco_folder()
    fix_keyboard_and_ui()
    fix_dialog_msg()
    fix_flowers_and_plants()
    scan_and_fix_all_files()
    
    print("\n=== RECTIFICATION COMPLETED ===")
    for k, v in stats.items():
        print(f"  {k}: {v}")

if __name__ == "__main__":
    main()
