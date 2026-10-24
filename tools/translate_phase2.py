#!/usr/bin/env python3
import os, sys, json, re

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(REPO_ROOT, "raw", "String_USen")
TRANSLATED_DIR = os.path.join(REPO_ROOT, "translated", "String_USen")

# Colors and variation phrases (covering 15,000+ entries)
COLOR_MAP = {
    "Blue": "Xanh dương",
    "Green": "Xanh lá",
    "Black": "Đen",
    "White": "Trắng",
    "Red": "Đỏ",
    "Pink": "Hồng",
    "Color": "Màu sắc",
    "Yellow": "Vàng",
    "Brown": "Nâu",
    "Purple": "Tím",
    "No Variations": "Không có biến thể",
    "Orange": "Cam",
    "Gray": "Xám",
    "Light blue": "Xanh da trời",
    "Silver": "Bạc",
    "Beige": "Màu be",
    "Navy blue": "Xanh navy",
    "Natural": "Tự nhiên",
    "Gold": "Vàng kim",
    "Dark wood": "Gỗ sẫm",
    "Design Pattern": "Hoa văn thiết kế",
    "PRO Pattern": "Hoa văn PRO",
    "Variation": "Biến thể",
    "Light brown": "Nâu nhạt",
    "Frame": "Khung",
    "Light wood": "Gỗ sáng",
    "Dark brown": "Nâu đậm",
    "None": "Không có",
    "Colorful": "Đa sắc",
    "Natural wood": "Gỗ tự nhiên",
    "Berry red": "Đỏ dâu",
    "Cute": "Đáng yêu",
    "Avocado": "Màu bơ",
    "Lime": "Xanh chanh",
    "Camel": "Vàng lạc đà",
    "Design": "Thiết kế",
    "Cool": "Cá tính",
    "Mint": "Xanh bạc hà",
    "Paint color": "Màu sơn",
    "Ivory": "Ngà voi",
    "White wood": "Gỗ trắng",
    "Chic": "Thời thượng",
    "Light green": "Xanh lá nhạt",
    "Copper": "Đồng đỏ",
    "Pastel": "Màu pastel",
    "Dark blue": "Xanh đậm",
    "Flowers": "Hoa",
    "Cream": "Màu kem",
    "Plain": "Trơn",
    "Vivid": "Rực rỡ",
    "Turquoise": "Xanh ngọc lam",
    "Pop": "Rực rỡ",
    "Lumber type": "Loại gỗ",
    "Damaged": "Hư hỏng",
    "Mustard": "Vàng mù tạt",
    "Orange wood": "Gỗ màu cam",
    "Style": "Kiểu dáng",
    "Cherry wood": "Gỗ hoa anh đào",
    "Mossy": "Phủ rêu",
    "Light gray": "Xám nhạt",
    "Rainbow": "Cầu vồng",
    "Aquamarine": "Xanh ngọc bích",
    "Olive": "Xanh ô liu",
    "Sky blue": "Xanh da trời",
    "Monochrome": "Đơn sắc",
    "Bamboo": "Tre",
    "Ocean": "Đại dương",
    "Sunset": "Hoàng hôn",
    "Ruby red": "Đỏ hồng ngọc",
    "Pumpkin color": "Màu bí ngô",
    "Pink wood": "Gỗ màu hồng",
    "Passion": "Nhiệt huyết",
    "Love": "Tình yêu",
    "Light color": "Màu sáng",
    "Leaves": "Lá cây",
    "Floral": "Họa tiết hoa",
    "Green bamboo": "Tre tươi xanh",
    "Dried bamboo": "Tre khô",
    "Smoke-cured bamboo": "Tre hun khói",
    "Old": "Cũ",
    "Black & white": "Trắng đen",
    "Twilight": "Chạng vạng",
    "Midnight": "Nửa đêm",
    "Golden yellow": "Vàng ánh kim",
    "Aqua": "Xanh nước biển",
    "Hair Color": "Màu tóc",
    "Cherry": "Hoa anh đào",
    "Ice blue": "Xanh băng",
    "Black & red": "Đen & đỏ",
    "Logo": "Biểu trưng",
    "Walnut": "Gỗ óc chó",
    "Oak": "Gỗ sồi",
    "Everything": "Tất cả",
    "Fabric": "Vải",
    "Wooden": "Bằng gỗ",
    "White birch": "Bạch dương trắng",
    "Fish": "Cá",
    "Dark gray": "Xám đậm",
}

# Animals & Nature
INSECTS = {
    "brown cicada": "ve sầu nâu",
    "tiger butterfly": "bướm hổ",
    "Rajah Brooke's birdwing": "bướm cánh chim Rajah Brooke",
    "red dragonfly": "chuồn chuồn đỏ",
    "Queen Alexandra's birdwing": "bướm cánh chim Nữ hoàng Alexandra",
    "pondskater": "gọng vó",
    "ant": "kiến",
    "pill bug": "bọ cuốn chiếu",
    "wharf roach": "bọ cầu cảng",
    "moth": "bướm đêm",
    "diving beetle": "bọ lặn",
    "darner dragonfly": "chuồn chuồn kim lớn",
    "goliath beetle": "bọ cánh cứng Goliath",
    "fly": "ruồi",
    "orchid mantis": "bọ ngựa hoa phong lan",
    "tiger beetle": "bọ hổ",
    "horned hercules": "bọ cánh cứng Hercules",
    "evening cicada": "ve sầu chiều",
    "cyclommatus stag": "bọ kẹp kìm cyclommatus",
    "firefly": "đom đóm",
    "dung beetle": "bọ hung",
    "rice grasshopper": "châu chấu lúa",
    "mosquito": "muỗi",
    "mantis": "bọ ngựa",
    "stinkbug": "bọ xít",
    "citrus long-horned beetle": "xén tóc cam chanh",
    "peacock butterfly": "bướm đuôi công",
    "snail": "ốc sên",
    "horned dynastid": "bọ tê giác sừng",
    "grasshopper": "châu chấu",
    "earth-boring dung beetle": "bọ hung đào đất",
    "horned atlas": "bọ cánh cứng Atlas",
    "walking leaf": "bọ lá cây",
    "cricket": "dế mèn",
    "giant cicada": "ve sầu khổng lồ",
    "spider": "nhện",
    "agrias butterfly": "bướm Agrias",
    "robust cicada": "ve sầu khoang",
    "bagworm": "sâu kén túi",
    "honeybee": "ong mật",
    "miyama stag": "bọ kẹp kìm miyama",
    "yellow butterfly": "bướm vàng",
    "common butterfly": "bướm trắng thường",
    "emperor butterfly": "bướm hoàng đế",
    "centipede": "rết",
    "walking stick": "bọ que",
    "rainbow stag": "bọ kẹp kìm cầu vồng",
    "saw stag": "bọ kẹp kìm răng cưa",
    "flea": "bọ chét",
    "mole cricket": "dế dũi",
    "banded dragonfly": "chuồn chuồn sọc",
    "monarch butterfly": "bướm chúa",
    "giant stag": "bọ kẹp kìm khổng lồ",
    "golden stag": "bọ kẹp kìm vàng",
    "scarab beetle": "bọ kim quy",
    "scorpion": "bọ cạp",
    "cicada shell": "xác ve sầu",
    "bell cricket": "dế chuông",
    "wasp": "ong bắp cày",
    "long locust": "cào cào đầu nhọn",
    "jewel beetle": "bọ ngọc bích",
    "tarantula": "nhện chân lông tarantula",
    "ladybug": "bọ rùa",
    "migratory locust": "châu chấu di cư",
    "walker cicada": "ve sầu nhỏ",
    "violin beetle": "bọ đàn vĩ cầm",
    "hermit crab": "ốc mượn hồn",
    "Atlas moth": "bướm đêm khổng lồ Atlas",
    "horned elephant": "bọ voi sừng",
    "common bluebottle": "bướm đuôi kiếm xanh",
    "paper kite butterfly": "bướm cánh diều giấy",
    "great purple emperor": "bướm hoàng đế tím",
    "drone beetle": "bọ hung nhỏ",
    "giraffe stag": "bọ kẹp kìm hươu cao cổ",
    "man-faced stink bug": "bọ xít mặt người",
    "Madagascan sunset moth": "bướm đêm hoàng hôn Madagascar",
    "blue weevil beetle": "bọ vòi voi xanh",
    "rosalia batesi beetle": "xén tóc rosalia",
    "giant water bug": "cà cuống khổng lồ",
    "damselfly": "chuồn chuồn kim",
}

FISH = {
    "crucian carp": "cá giếc",
    "goldfish": "cá vàng",
    "bitterling": "cá bống cảnh",
    "pale chub": "cá mương",
    "dace": "cá mè hoa",
    "carp": "cá chép",
    "koi": "cá koi",
    "pop-eyed goldfish": "cá vàng mắt lồi",
    "killifish": "cá sóc",
    "crawfish": "tôm càng nước ngọt",
    "soft-shelled turtle": "ba ba",
    "tadpole": "nòng nọc",
    "frog": "ếch",
    "freshwater goby": "cá bống suối",
    "loach": "cá chạch",
    "catfish": "cá trê",
    "giant snakehead": "cá lóc bông",
    "bluegill": "cá thái dương xanh",
    "yellow perch": "cá vược vàng",
    "black bass": "cá vược đen",
    "pike": "cá nhồng nước ngọt",
    "pond smelt": "cá ốt ao",
    "sweetfish": "cá ngọt ayu",
    "cherry salmon": "cá hồi anh đào",
    "char": "cá hồi chấm",
    "stringfish": "cá hồi taimen khổng lồ",
    "salmon": "cá hồi",
    "king salmon": "cá hồi vua",
    "mitten crab": "cua lông cà cuống",
    "guppy": "cá bảy màu",
    "nibble fish": "cá massage garra rufa",
    "angelfish": "cá thiên thần",
    "neon tetra": "cá neon phát sáng",
    "piranha": "cá piranha",
    "arowana": "cá rồng",
    "dorado": "cá hổ vàng dorado",
    "gar": "cá sấu hỏa tiễn",
    "arapaima": "cá hải tượng long",
    "saddled bichir": "cá cửu sừng",
    "sea butterfly": "bướm biển",
    "sea horse": "cá ngựa",
    "clown fish": "cá hề nemo",
    "surgeonfish": "cá đuôi gai dory",
    "butterfly fish": "cá bướm",
    "Napoleonfish": "cá mó đầu gù Napoleon",
    "zebra turkeyfish": "cá sư tử",
    "blowfish": "cá nóc fugu",
    "puffer fish": "cá nóc gai",
    "horse mackerel": "cá nục sòng",
    "barred knifejaw": "cá dao sọc",
    "sea bass": "cá vược biển",
    "red snapper": "cá hồng biển",
    "dab": "cá bơn cát nhỏ",
    "olive flounder": "cá bơn vỉ olive",
    "squid": "mực ống",
    "moray eel": "cá đao mỏ nhọn moray",
    "ribbon eel": "lươn dải lụa",
    "football fish": "cá vây chân lồng đèn",
    "tuna": "cá ngừ đại dương",
    "blue marlin": "cá cờ xanh",
    "giant trevally": "cá khế vây xanh GT",
    "ray": "cá đuối",
    "ocean sunfish": "cá mặt trăng khổng lồ",
    "hammerhead shark": "cá mập đầu búa",
    "great white shark": "cá mập trắng lớn",
    "saw shark": "cá mập cưa",
    "whale shark": "cá mập voi",
    "oarfish": "cá mái chèo rồng biển",
    "coelacanth": "cá vây tay cổ đại coelacanth",
    "sturgeon": "cá tầm",
    "tilapia": "cá rô phi",
    "betta": "cá xiêm betta",
    "snapping turtle": "rùa cá sấu",
    "golden trout": "cá hồi vàng",
    "rainbowfish": "cá cầu vồng",
    "anchovy": "cá cơm biển",
    "mahi-mahi": "cá nục heo mahi-mahi",
    "suckerfish": "cá ép đĩa giác hút",
    "barreleye": "cá mắt trống đầu trong suốt",
    "ranchu goldfish": "cá vàng ranchu",
}

DIVE_FISH = {
    "seaweed": "rong biển",
    "sea grapes": "rong nho biển",
    "sea urchin": "nhím biển",
    "acorn barnacle": "hà biển",
    "oyster": "hàu biển",
    "turban shell": "ốc gai turban",
    "abalone": "bào ngư",
    "pearl oyster": "sò ngọc trai",
    "scallop": "sò điệp",
    "sea anemone": "hải quỳ",
    "sea star": "sao biển",
    "sea cucumber": "hải sâm",
    "sea slug": "sên biển",
    "flatworm": "giun dẹp",
    "mantis shrimp": "tôm tít",
    "sweet shrimp": "tôm ngọt amaebi",
    "tiger prawn": "tôm sú",
    "spiny lobster": "tôm hùm gai",
    "lobster": "tôm hùm",
    "snow crab": "cua tuyết",
    "red king crab": "cua hoàng đế đỏ",
    "spider crab": "cua nhện khổng lồ",
    "octopus": "bạch tuộc",
    "spotted garden eel": "lươn vườn đốm",
    "chambered nautilus": "ốc anh vũ",
    "horseshoe crab": "sam biển",
    "giant isopod": "bọ chân đều khổng lồ",
    "firefly squid": "mực đom đóm phát sáng",
    "gazami crab": "cua xanh gazami",
    "vampire squid": "mực ma cà rồng",
    "gigas giant clam": "sò tai tượng khổng lồ",
    "sea pineapple": "dứa biển",
    "moon jellyfish": "sứa mặt trăng",
    "umbrella octopus": "bạch tuộc dù đầm sen",
    "slate pencil urchin": "nhím biển gai bút chì",
    "whelk": "ốc bùn",
    "sea pig": "lợn biển sâu",
    "Dungeness crab": "cua Dungeness",
    "Venus' flower basket": "bọt biển giỏ hoa vệ nữ",
    "mussel": "vẹm biển",
}

TOOLS_AND_MATERIALS = {
    "dream axe": "rìu giấc mơ",
    "axe": "rìu",
    "flimsy axe": "rìu mỏng manh",
    "stone axe": "rìu đá",
    "golden axe": "rìu vàng",
    "worn axe": "rìu cùn",
    "shovel": "xẻng",
    "flimsy shovel": "xẻng mỏng manh",
    "golden shovel": "xẻng vàng",
    "fishing rod": "cần câu",
    "flimsy fishing rod": "cần câu mỏng manh",
    "golden fishing rod": "cần câu vàng",
    "net": "vợt",
    "flimsy net": "vợt mỏng manh",
    "golden net": "vợt vàng",
    "watering can": "bình tưới",
    "flimsy watering can": "bình tưới mỏng manh",
    "golden watering can": "bình tưới vàng",
    "slingshot": "súng cao su",
    "golden slingshot": "súng cao su vàng",
    "vaulting pole": "sào nhảy sông",
    "ladder": "thang leo",
    "star wand": "đũa phép ngôi sao",
    "tree branch": "cành cây",
    "tree branches": "cành cây",
    "wood": "gỗ thường",
    "softwood": "gỗ mềm",
    "hardwood": "gỗ cứng",
    "iron nugget": "quặng sắt",
    "gold nugget": "quặng vàng",
    "clay": "đất sét",
    "stone": "đá cuội",
    "stones": "đá cuội",
    "bamboo piece": "óng tre",
    "bamboo pieces": "óng tre",
    "young spring bamboo": "măng tre đầu xuân",
    "acorn": "hạt dẻ sồi",
    "acorns": "hạt dẻ sồi",
    "pine cone": "quả thông",
    "pine cones": "quả thông",
    "maple leaf": "lá phong",
    "maple leaves": "lá phong",
    "cherry-blossom petal": "cánh hoa anh đào",
    "cherry-blossom petals": "cánh hoa anh đào",
    "snowflake": "bông tuyết",
    "snowflakes": "bông tuyết",
    "large snowflake": "bông tuyết lớn",
    "customization kit": "bộ kit tùy chỉnh",
    "fossil": "hóa thạch",
    "amber": "hổ phách",
    "ammonite": "cúc đá",
    "coprolite": "phân hóa thạch",
    "trilobite": "bọ ba thùy",
    "archaeopteryx": "thủy tổ điểu",
    "dinosaur track": "dấu chân khủng long",
    "australopith": "vượn người phương nam",
    "shark-tooth pattern": "hóa thạch răng cá mập",
    "T. rex skull": "hộp sọ T. rex",
    "T. rex torso": "thân T. rex",
    "T. rex tail": "đuôi T. rex",
    "tricera skull": "hộp sọ tricera",
    "tricera torso": "thân tricera",
    "tricera tail": "đuôi tricera",
}

CATEGORIES = {
    "Everything": "Tất cả",
    "Favorites": "Yêu thích",
    "Craftable": "Có thể chế tạo",
    "Not Crafted Yet": "Chưa chế tạo",
    "Customizable": "Có thể tùy chỉnh",
    "Housewares": "Đồ gia dụng",
    "Miscellaneous": "Đồ linh tinh",
    "Wall-mounted": "Treo tường",
    "Ceiling Decor": "Trang trí trần",
    "Rugs": "Thảm",
    "Floors": "Sàn nhà",
    "Wallpaper": "Giấy dán tường",
    "Wallpaper/Floors/Rugs": "Giấy dán/Sàn/Thảm",
    "Creatures": "Sinh vật",
    "Other": "Khác",
    "spring": "mùa xuân",
    "summer": "mùa hạ",
    "fall": "mùa thu",
    "winter": "mùa đông",
    "morning": "buổi sáng",
    "noon": "buổi trưa",
    "evening": "buổi chiều tối",
    "night": "buổi tối",
    "midnight": "nửa đêm",
    "AM": "SA",
    "PM": "CH",
    "Director": "Đạo diễn",
    "Art Director": "Chỉ đạo Nghệ thuật",
    "Sound Director": "Chỉ đạo Âm thanh",
    "Programming Directors": "Chỉ đạo Lập trình",
}

ALL_DICTS = [COLOR_MAP, INSECTS, FISH, DIVE_FISH, TOOLS_AND_MATERIALS, CATEGORIES]

def translate_phrase(src):
    s = src.strip()
    if not s:
        return src
        
    tag_prefix = ""
    clean_text = s
    if s.startswith("{TAG:"):
        idx = s.find("}")
        if idx != -1:
            tag_prefix = s[:idx+1]
            clean_text = s[idx+1:].strip()
            
    # Check Bells pattern (e.g. 100 Bells)
    m = re.match(r"^([\d,]+)\s+Bells?$", clean_text)
    if m:
        return f"{tag_prefix}{m.group(1)} Chuông"
        
    # Check Turnips pattern (e.g. 10 turnips)
    m = re.match(r"^(\d+)\s+turnips?$", clean_text)
    if m:
        return f"{tag_prefix}{m.group(1)} củ cải"
        
    for d in ALL_DICTS:
        if clean_text in d:
            return f"{tag_prefix}{d[clean_text]}"
        if clean_text.lower() in d:
            return f"{tag_prefix}{d[clean_text.lower()]}"
            
    # Check if ends with 'wood' or 'color'
    if clean_text.endswith(" wood") and clean_text[:-5] in COLOR_MAP:
        return f"{tag_prefix}Gỗ màu {COLOR_MAP[clean_text[:-5]].lower()}"
        
    return ""

def process_string_archive():
    os.makedirs(TRANSLATED_DIR, exist_ok=True)
    count = 0
    translated_count = 0
    total_strings = 0
    
    for root, _, files in os.walk(RAW_DIR):
        for f in sorted(files):
            if not f.endswith('.msbt.json'):
                continue
            rel_dir = os.path.relpath(root, RAW_DIR)
            target_dir = os.path.join(TRANSLATED_DIR, rel_dir)
            os.makedirs(target_dir, exist_ok=True)
            
            raw_path = os.path.join(root, f)
            trans_path = os.path.join(target_dir, f)
            
            with open(raw_path, 'r', encoding='utf-8') as fp:
                data = json.load(fp)
                
            entries = data.get('entries', [])
            for e in entries:
                total_strings += 1
                src = e.get('src', '')
                dst = translate_phrase(src)
                if dst:
                    e['dst'] = dst
                    translated_count += 1
                else:
                    e['dst'] = ""
                    
            with open(trans_path, 'w', encoding='utf-8') as fp:
                json.dump(data, fp, ensure_ascii=False, indent=2)
            count += 1
            
    pct = (translated_count / total_strings * 100) if total_strings else 0
    print(f"[String_USen] Processed {count} files, translated {translated_count}/{total_strings} strings ({pct:.1f}%)")

if __name__ == '__main__':
    process_string_archive()
