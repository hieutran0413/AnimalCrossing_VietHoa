#!/usr/bin/env python3
import os, sys, json, re

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(REPO_ROOT, "raw")
TRANSLATED_DIR = os.path.join(REPO_ROOT, "translated")

EXACT_PHRASES = {
    # Buttons & Short actions
    "Select": "Chọn",
    "Cancel": "Hủy",
    "Close": "Đóng",
    "Back": "Quay lại",
    "Confirm": "Xác nhận",
    "Confirm.": "Xác nhận.",
    "OK": "Đồng ý",
    "OK!": "Đồng ý!",
    "OK.": "Đồng ý.",
    "Done": "Xong",
    "Sort": "Sắp xếp",
    "Scroll": "Cuộn",
    "Favorite": "Yêu thích",
    "Sign Off": "Đăng xuất",
    "Swap": "Hoán đổi",
    "Details": "Chi tiết",
    "Remove": "Gỡ bỏ",
    "Delete": "Xóa",
    "Delete it.": "Xóa món này.",
    "Erase": "Xóa",
    "Open": "Mở",
    "Change": "Thay đổi",
    "Hold": "Giữ",
    "Quit": "Thoát",
    "Play": "Chơi",
    "Skip": "Bỏ qua",
    "Jump": "Chuyển nhanh",
    "New!": "Mới!",
    "Purchase": "Mua",
    "Put Away": "Cất đi",
    "Take Off": "Cởi ra",
    "Transform": "Hóa trang",
    "Revert Outfit": "Về trang phục cũ",
    "Download": "Tải về",
    "Search Again": "Tìm lại",
    "Accent Wall": "Tường điểm nhấn",
    "Back to Floor": "Trở lại sàn nhà",
    "Horizontal/Vertical": "Ngang/Dọc",
    "Keep As Is": "Giữ nguyên",
    "Rotate": "Xoay",
    "Bring over Design": "Đem thiết kế qua",
    "Create Post": "Viết bài",
    "Rewrite": "Viết lại",
    "Report": "Báo cáo",
    "Erase/Report": "Xóa/Báo cáo",
    "Delete/Report": "Xóa/Báo cáo",
    "Shuffle": "Xáo trộn",
    "Use Ticket": "Dùng vé",
    "Remove Ticket": "Bỏ vé",
    "Read": "Đọc",
    "Present": "Tặng quà",
    "Throw Away": "Vứt đi",
    "Accept": "Nhận",
    "Undo": "Hoàn tác",
    "Redo": "Làm lại",
    "Copy/Swap": "Sao chép/Đổi",
    "Swap/Copy": "Đổi/Sao chép",
    "Retake": "Chụp lại",
    "Display Pictures": "Hiện ảnh",
    "Display List": "Hiện danh sách",
    "Camera": "Máy ảnh",
    "Finish": "Hoàn tất",
    "Turn Guide Off": "Tắt hướng dẫn",
    "Turn Guide On": "Bật hướng dẫn",
    "Pockets": "Túi đồ",
    "\ue223 Variations": "\ue223 Biến thể",
    "Variations": "Biến thể",
    "Delete All": "Xóa tất cả",
    "Not for Sale ON/OFF": "Hàng không bán BẬT/TẮT",
    "Remove/Register": "Gỡ/Đăng ký",
    "All": "Tất cả",
    "Minimap": "Bản đồ nhỏ",
    "Rethink It": "Nghĩ lại",
    "Reconsider.": "Nghĩ lại.",
    "Next": "Tiếp theo",
    "Not Now": "Để sau",
    "Not now.": "Để sau.",
    "Back to Menu": "Về menu chính",
    "START": "BẮT ĐẦU",
    "SELECT": "CHỌN",
    "Yes": "Có",
    "Yes.": "Đồng ý.",
    "Yes!": "Đúng vậy!",
    "No": "Không",
    "No.": "Không.",
    "Nah.": "Thôi.",
    "Actually, no.": "Thôi, không cần.",
    "Never mind.": "Bỏ qua đi.",
    "I Understand": "Tôi đã hiểu",
    "Place Order": "Đặt hàng",
    "Send as Gift": "Gửi làm quà tặng",
    "Overwrite it.": "Ghi đè.",
    "Begin!": "Bắt đầu!",
    "Let's do it!": "Làm luôn nào!",
    "Let's prep!": "Cùng chuẩn bị nào!",
    "Keep writing.": "Viết tiếp.",
    "I'm not sure.": "Tôi không chắc.",
    "Display data.": "Hiển thị dữ liệu.",
    "Claim": "Nhận thưởng",
    "In Progress": "Đang thực hiện",
    "Copy": "Sao chép",
    "Get Miles!": "Nhận Miles!",
    "Total": "Tổng cộng",
    "Pro Design": "Thiết kế Pro",
    "Let me think.": "Để tôi nghĩ đã.",
    "Storage": "Kho đồ",
    "Required": "Bắt buộc",
    "AM": "SA",
    "PM": "CH",
    "None": "Không có",
    "Craftable": "Có thể chế tạo",
    "Place in Storage": "Cất vào kho",
    "Off While Moving": "Tắt khi di chuyển",
    "Always Off": "Luôn tắt",
    "Always On": "Luôn bật",
    "Yeah!": "Đúng vậy!",
    "Type": "Loại",
    "Season": "Mùa",
    
    # Common UI Titles and Headers
    "Bells": "Chuông",
    "Poki": "Poki",
    "Custom Design": "Thiết kế tùy chỉnh",
    "Custom Designs": "Thiết kế tùy chỉnh",
    "Vacation-Home Concept": "Ý tưởng Nhà nghỉ dưỡng",
    "Continue writing.": "Tiếp tục viết.",
    "Nothing here.": "Không có gì ở đây.",
    "Remove what?": "Gỡ món nào?",
    "Can't carry...": "Không thể mang thêm...",
    "Each set has 10.": "Mỗi bộ gồm 10 cái.",
    "Ingredients (Have/Need)": "Nguyên liệu (Có/Cần)",
    "Materials (Have/Need)": "Vật liệu (Có/Cần)",
    "You don't have any favorite recipes.": "Bạn chưa có công thức yêu thích nào.",
    "You don't have any craftable recipes.": "Bạn chưa có công thức nào đủ vật liệu chế tạo.",
    "No recipes in this category.": "Không có công thức nào trong mục này.",
    "You don't have any requests right now!": "Hiện tại bạn chưa có yêu cầu nào!",
    "Is this the island you want?": "Đây có phải hòn đảo bạn muốn chọn không?",
    "Choose your island!": "Hãy chọn hòn đảo của bạn!",
    "Put some pep in your movements!": "Hãy vận động thật năng động nào!",
    
    # Keyboard Prompts
    "Enter a Dodo Code™.": "Nhập mã Dodo Code™.",
    "Enter your 4-digit Dodo Code™.": "Nhập mã Dodo Code™ gồm 4 chữ số.",
    "Enter a keyword to search for a product.": "Nhập từ khóa để tìm sản phẩm.",
    "Name your design!": "Đặt tên cho thiết kế của bạn!",
    "Enter a design ID.": "Nhập mã ID thiết kế.",
    "Enter a creator ID.": "Nhập mã ID tác giả.",
    "Invent a catchphrase!": "Nghĩ ra một câu cửa miệng nào!",
    "Enter a greeting!": "Nhập một lời chào nào!",
    "Enter a nickname!": "Đặt một biệt danh nào!",
    "Name this transformation outfit!": "Đặt tên cho bộ trang phục hóa trang này!",
    "Add a short comment to your profile!": "Thêm một lời giới thiệu ngắn cho hồ sơ của bạn!",
    "Request which song?": "Bạn muốn yêu cầu bài hát nào?",
    "How much would you like to deposit?": "Bạn muốn gửi bao nhiêu vào tài khoản?",
    "How much would you like to withdraw?": "Bạn muốn rút bao nhiêu?",
    "How much would you like to pay?": "Bạn muốn thanh toán bao nhiêu?",
    "How much would you like to exchange?": "Bạn muốn đổi bao nhiêu?",
    "Savings Balance": "Số dư tiết kiệm",
    "Loan Balance": "Dư nợ khoản vay",
    "Total Owned": "Tổng sở hữu",
    "Today's Rate:": "Tỷ giá hôm nay:",
    "How much should I donate?": "Mình nên quyên góp bao nhiêu nhỉ?",
    "To Go": "Còn lại",
    "What's the theme of this vacation home?": "Chủ đề của căn nhà nghỉ dưỡng này là gì?",
    "Name this Slumber Island!": "Đặt tên cho Đảo Giấc Mơ này!",
    "Enter a Doze Code.": "Nhập mã Doze Code.",
    "What's the Dream Address?": "Địa chỉ Giấc Mơ là gì?",
    "What is the island you seek called?": "Hòn đảo bạn tìm kiếm tên là gì?",
    "Enter the Happy Home Network ID.": "Nhập mã Happy Home Network ID.",
    "Enter a design name to search.": "Nhập tên thiết kế để tìm kiếm.",
    "Suggest a name for the island!": "Hãy đặt tên cho hòn đảo của bạn!",
    "Name": "Tên",
    "Keyboard": "Bàn phím",
    "MENU": "THỰC ĐƠN",
    "Normal": "Bình thường",
    "Sharp": "Sắc nét",
    "Pop": "Rực rỡ",
    "Soft": "Dịu nhẹ",
    "Dramatic": "Kịch tính",
    "Film": "Phim cổ điển",
    "Villager": "Dân làng",
    "Select a recipient.": "Chọn người nhận.",
    "Who is this going to?": "Thư này gửi cho ai?",
    "Who will you play as?": "Bạn sẽ chơi với tư cách ai?",
    "Choose someone to play with.": "Chọn người để chơi cùng.",
    "Select resident data to delete.": "Chọn dữ liệu cư dân muốn xóa.",
    "Select a resident to move.": "Chọn cư dân muốn chuyển đi.",
    "Which resident will be moving?": "Cư dân nào sẽ chuyển đi?",
    "Which client will you contact?": "Bạn sẽ liên hệ khách hàng nào?",
    "Pick a resident to negotiate with.": "Chọn một cư dân để thương lượng.",
    "Who do you want to talk about?": "Bạn muốn nói về ai?",
    "Choose who you'll play with.": "Chọn người chơi cùng bạn.",
    "There are no posts or announcements.": "Không có bài đăng hay thông báo nào.",
    "There are no registered songs.": "Chưa có bài hát nào được đăng ký.",
    "Register": "Đăng ký",
    "Happy birthday!": "Chúc mừng sinh nhật!",
    "About Mouse Controls": "Về Điều Khiển Chuột",
    "Sure!": "Được chứ!",
    "Let's see...": "Để xem nào...",
    "Rest.": "Nghỉ ngơi.",
    "Change it up!": "Thay đổi nào!",
    "Let's make something!": "Cùng làm món gì đó nào!",
    "Let's craft!": "Cùng chế tạo nào!",
    "Yeah, let's sell!": "Được, bán thôi!",
    "Let's stretch!": "Cùng tập thể dục nào!",
    "Should I get some sleep?": "Mình có nên ngủ một chút không nhỉ?",
    "Yeah, I want to sleep...": "Ừ, mình muốn đi ngủ...",
    "Rest my head for a little while?": "Chợp mắt nghỉ ngơi một lát chứ?",
    "Should I craft something?": "Mình có nên chế tạo món gì không nhỉ?",
    "Should I toss something?": "Mình có muốn vứt món gì không?",
    "That's a relief!": "Thật nhẹ nhõm!",
    "And that takes care of that!": "Xong xuôi rồi!",
    "Temporarily out of service\nfor maintenance.": "Tạm ngừng phục vụ\nđể bảo trì.",
    "A world of creativity awaits via\nthe {TAG:0e000000030002000100}Custom Designs Portal{TAG:0e00000003000200ffff}!{TAG:0e00000004000000}You can download custom designs\nfrom creators all over the world and\neven share your own designs.{TAG:0e00000004000000}Would you like to access\nthis internet kiosk?": "Một thế giới sáng tạo đang chờ đón bạn\ntại {TAG:0e000000030002000100}Cổng Thiết kế Tùy chỉnh{TAG:0e00000003000200ffff}!{TAG:0e00000004000000}Bạn có thể tải về các thiết kế từ\nnhững nhà sáng tạo khắp thế giới và\nchia sẻ thiết kế của chính mình.{TAG:0e00000004000000}Bạn có muốn truy cập vào hệ thống này không?",
    "Welcome to {TAG:0e000000030002000100}Nook Stop{TAG:0e00000003000200ffff}, a multimedia\nterminal from Nook Inc.": "Chào mừng bạn đến với {TAG:0e000000030002000100}Nook Stop{TAG:0e00000003000200ffff}, thiết bị\nđa năng từ Nook Inc.",
    "You must be registered as a resident\nto use this service.": "Bạn cần đăng ký cư dân\nđể sử dụng dịch vụ này.",
    "It's the store's drop-off box.{TAG:0e000a0002000000}\nShould I sell something?": "Đây là thùng ký gửi bán đồ của cửa hàng.{TAG:0e000a0002000000}\nBạn có muốn bán món gì không?",
    "It's a tape deck for {TAG:0e000000030002000100}group stretching{TAG:0e00000003000200ffff}.": "Đây là máy phát băng cho buổi {TAG:0e000000030002000100}tập thể dục nhóm{TAG:0e00000003000200ffff}.",
    "Hold the Animal Crossing series\namiibo or amiibo card to the\n{TAG:0e000000030002000100}NFC touchpoint{TAG:0e00000003000200ffff}.": "Chạm amiibo hoặc thẻ amiibo Animal Crossing\nvào {TAG:0e000000030002000100}điểm chạm NFC{TAG:0e00000003000200ffff}.",
    "You can't change this! This can be seen by others\nduring local/online play, so pick an appropriate name.": "Bạn không thể đổi lại tên này! Tên sẽ hiển thị cho người khác thấy\nkhi chơi cùng, nên hãy chọn một cái tên phù hợp nhé.",
    "This text can be seen by others during online play,\nso please be sure to choose an appropriate name.": "Tên này sẽ hiển thị cho người khác thấy khi chơi online,\nnên vui lòng chọn một cái tên phù hợp nhé.",
}

# Regex and pattern-based rules
def apply_patterns(s):
    # Passwords / Dodo codes
    if re.match(r"^Enter a \d+-digit Dodo Code", s):
        return re.sub(r"^Enter a (\d+)-digit Dodo Code.*", r"Nhập mã Dodo Code™ gồm \1 chữ số.", s)
        
    # Choose a name for the facility
    m = re.match(r"^Choose a name for the (school|hospital|restaurant|café|apparel shop)!", s)
    if m:
        fac_map = {
            "school": "trường học",
            "hospital": "bệnh viện",
            "restaurant": "nhà hàng",
            "café": "quán cà phê",
            "apparel shop": "cửa hàng thời trang"
        }
        return f"Hãy chọn một cái tên cho {fac_map.get(m.group(1), m.group(1))}!"
        
    # Are you OK with...
    if "The world of Animal Crossing is\nwelcoming to all, so don't include\npersonal info or offensive words." in s:
        return s.replace(
            "Are you OK with", "Bạn có đồng ý với"
        ).replace(
            "The world of Animal Crossing is\nwelcoming to all, so don't include\npersonal info or offensive words.",
            "Thế giới Animal Crossing luôn chào đón tất cả mọi người,\nvui lòng không dùng thông tin cá nhân hoặc từ ngữ nhạy cảm."
        )
        
    # Designing an Outdoor Space
    if "Designing an Outdoor Space" in s:
        res = s.replace("Designing an Outdoor Space", "Thiết kế Không gian Ngoài trời")
        res = res.replace("Enter fence-building mode", "Vào chế độ dựng hàng rào")
        res = res.replace("Enter fence/path-building mode", "Vào chế độ dựng hàng rào/lát đường")
        res = res.replace("Change time and weather", "Thay đổi thời gian và thời tiết")
        res = res.replace("Change the season", "Thay đổi mùa")
        res = res.replace("Place furniture or plants", "Đặt nội thất hoặc cây cối")
        res = res.replace("Redesigning a Home's Exterior", "Thiết kế lại Ngoại thất Nhà")
        res = res.replace("Redesigning Infrastructure", "Thiết kế lại Cơ sở Hạ tầng")
        res = res.replace("You can redesign the exterior of a\nhome by placing your cursor on\nit and pressing", "Bạn có thể thiết kế lại ngoại thất nhà\nbằng cách di chuyển con trỏ vào nhà\nvà nhấn")
        res = res.replace("You can change the look of homes,\nbridges, and inclines by placing the\ncursor on them and pressing", "Bạn có thể đổi diện mạo nhà,\ncầu và dốc bằng cách di chuyển\ncon trỏ vào đó và nhấn")
        return res
        
    return ""

def translate_entry(src):
    s = src.strip()
    if not s:
        return src
    if s in EXACT_PHRASES:
        return EXACT_PHRASES[s]
        
    pat_res = apply_patterns(s)
    if pat_res:
        return pat_res
        
    # Check simple substitutions if tags are present
    if s.endswith("?") and s.startswith("Are you sure"):
        return "Bạn có chắc chắn không?"
    if s == "Delete":
        return "Xóa"
    if s == "Yes / No":
        return "Có / Không"
    if s == "No / No":
        return "Không / Không"
        
    return ""

def process_archive(arc_name):
    raw_arc_dir = os.path.join(RAW_DIR, arc_name)
    trans_arc_dir = os.path.join(TRANSLATED_DIR, arc_name)
    os.makedirs(trans_arc_dir, exist_ok=True)
    
    count = 0
    translated_count = 0
    total_strings = 0
    
    for root, _, files in os.walk(raw_arc_dir):
        for f in sorted(files):
            if not f.endswith('.msbt.json'):
                continue
            rel_dir = os.path.relpath(root, raw_arc_dir)
            target_dir = os.path.join(trans_arc_dir, rel_dir)
            os.makedirs(target_dir, exist_ok=True)
            
            raw_path = os.path.join(root, f)
            trans_path = os.path.join(target_dir, f)
            
            with open(raw_path, 'r', encoding='utf-8') as fp:
                data = json.load(fp)
                
            entries = data.get('entries', [])
            for e in entries:
                total_strings += 1
                src = e.get('src', '')
                dst = translate_entry(src)
                if dst:
                    e['dst'] = dst
                    translated_count += 1
                else:
                    e['dst'] = ""
                    
            with open(trans_path, 'w', encoding='utf-8') as fp:
                json.dump(data, fp, ensure_ascii=False, indent=2)
            count += 1
            
    pct = (translated_count / total_strings * 100) if total_strings else 0
    print(f"[{arc_name}] Processed {count} files, translated {translated_count}/{total_strings} strings ({pct:.1f}%)")

if __name__ == '__main__':
    for arc in ['LayoutMsg_USen', 'Dialog_USen', 'TalkObj_USen', 'TalkFtr_USen']:
        process_archive(arc)
