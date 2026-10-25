#!/usr/bin/env python3
import os, sys, json, re

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRANSLATED_DIR = os.path.join(REPO_ROOT, "translated")

# 1. DICTIONARY OF DIRECT TRANSLATIONS FOR UNTRANSLATED SYSTEM/OBJECT STRINGS
DIRECT_TRANSLATIONS = {
    # TalkObj_USen/OBJ_RcoMachine
    "OBJ_RcoMachine": {
        "002_b": "Nook Shopping",
        "002_c": "Máy rút tiền ABD",
        "002_01_a": "Nook Shopping",
        "002_01_b": "Máy rút tiền ABD",
        "005": "Vui lòng chọn dịch vụ bạn muốn:",
        "005_b": "Nook Shopping",
        "005_c": "Máy rút tiền ABD",
        "007_b": "Nook Shopping",
        "007_c": "Máy rút tiền ABD",
        "008": "Vui lòng chọn dịch vụ bạn muốn:",
        "008_a": "Nook Shopping",
        "008_b": "Máy rút tiền ABD",
        "013_a": "Đổi thưởng",
        "014": "Yêu cầu đổi quà của bạn đã được xử lý xong!\nMón đồ sẽ được gửi qua bưu điện về hòm thư nhà bạn.",
        "015": "Bạn có muốn chọn thêm món đồ nào khác không?",
        "021": "Hội viên Nook Miles+ có thể đổi vé du lịch đặc biệt gọi là {TAG:0e000000030002000100}{TAG:0e00320000000400000403cd}Vé Nook Miles{TAG:0e00000003000200ffff}.\nVui lòng ghé quầy dịch vụ tại sân bay để biết thêm chi tiết.",
        "027_a": "Đổi thưởng",
        "028_a": "Đổi thưởng",
        "031": "Đơn đặt hàng của bạn đã được in xong.",
        "072": "Ứng dụng đã được cài đặt vào máy! Chúc bạn có những trải nghiệm tuyệt vời cùng dịch vụ Nook Shopping.",
        "101": "{TAG:0e000000030002000000}Mỗi ngày ghé Nook Stop, bạn sẽ được nhận thêm Nook Miles thưởng điểm danh.{TAG:0e00000003000200ffff}",
        "102_01": "{TAG:0e000000030002000000}Thông báo từ Chương trình Tích lũy Nook Miles:{TAG:0e00000003000200ffff}",
        "102_02": "{TAG:0e000000030002000000}Lời chúc mừng năm mới từ Chương trình Nook Miles:{TAG:0e00000003000200ffff}",
        "104": "{TAG:0e000000030002000000}Để bù đắp cho sự gián đoạn này, chúng tôi xin tặng 500 Nook Miles cho tất cả cư dân ghé Nook Stop hôm nay.{TAG:0e00000003000200ffff}",
        "105": "{TAG:0e000000030002000000}Đồng thời, mốc điểm danh ngày mai của bạn sẽ tự động được tính là 7+ ngày liên tiếp.{TAG:0e00000003000200ffff}",
        "106_01": "{TAG:0e000000030002000000}Rất mong bạn sẽ tiếp tục đồng hành cùng Nook Stop và chương trình Nook Miles trong thời gian tới!{TAG:0e00000003000200ffff}",
        "106_02": "{TAG:0e000000030002000000}Kính chúc bạn năm mới ngập tràn niềm vui và tiếp tục gắn bó cùng Nook Stop!{TAG:0e00000003000200ffff}",
        "501": "Với tính năng này, bạn có thể mời dân làng ghé khu cắm trại bằng {TAG:0e000000030002000100}thẻ amiibo Animal Crossing{TAG:0e00000003000200ffff}.",
        "512": "Bạn có muốn dùng thẻ amiibo để mời khách tới khu cắm trại không?",
        "512_a": "Có, mình muốn!",
        "515": "Hẹn sớm gặp lại bạn nhé!",
        "516": "Cảm ơn bạn đã luôn tin tưởng và sử dụng dịch vụ.",
        "521": "Vui lòng chuẩn bị thẻ amiibo của nhân vật bạn muốn mời tới khu cắm trại.",
        "529_a": "Dừng lại.",
        "529_b": "Quét lại.",
        "532": "Thẻ amiibo này dùng để mời {TAG:0e0073000100020000cd}. Bạn có muốn mời bạn ấy tới khu cắm trại không?",
        "533": "Thẻ amiibo này dùng để mời {TAG:0e0073000100020000cd}, nhưng bạn ấy hiện đã có mặt tại khu cắm trại rồi.",
        "535": "Họ hiện đã có mặt ở khu cắm trại rồi.",
        "541": "Mỗi ngày bạn chỉ có thể mời một khách tới khu cắm trại thôi. Hãy quay lại vào ngày mai nhé.",
        "550": "Bạn có muốn dùng thẻ amiibo khác để mời ai đó tới khu cắm trại không?",
        "550_a": "Có, mình muốn!",
        "590_a": "Đổi thưởng",
        "901": "{TAG:0e000000030002000000}(Ngày 1: Thưởng 50 miles){TAG:0e00000003000200ffff}",
        "902": "{TAG:0e000000030002000000}(2 ngày liên tiếp: Thưởng 80 miles){TAG:0e00000003000200ffff}",
        "903": "{TAG:0e000000030002000000}(3 ngày liên tiếp: Thưởng 100 miles){TAG:0e00000003000200ffff}",
        "904": "{TAG:0e000000030002000000}(4 ngày liên tiếp: Thưởng 150 miles){TAG:0e00000003000200ffff}",
        "905": "{TAG:0e000000030002000000}(5 ngày liên tiếp: Thưởng 200 miles){TAG:0e00000003000200ffff}",
        "906": "{TAG:0e000000030002000000}(6 ngày liên tiếp: Thưởng 250 miles){TAG:0e00000003000200ffff}",
        "907": "{TAG:0e000000030002000000}(7+ ngày liên tiếp: Thưởng 300 miles){TAG:0e00000003000200ffff}",
    },
    # TalkFtr_USen/FTR_WorkingTable
    "FTR_WorkingTable": {
        "001_b": "Tùy biến món đồ.",
        "001_c": "Lúc khác nhé.",
        "001_01_b": "Lúc khác nhé.",
        "002": "Bàn chế tạo này dùng cho các dự án DIY.",
        "011": "Mình có nên mượn bàn chế tạo của {TAG:0e000000030002000300}Tom Nook{TAG:0e00000003000200ffff} để làm đồ không nhỉ?",
        "011_a": "{TAG:0e0028000000040001cd0000}Cùng chế tạo nào!",
        "011_b": "{TAG:0e0028000000040001cd0000}Để sau vậy.",
        "011_01": "Mình có nên mượn bàn chế tạo của {TAG:0e000000030002000300}Tom Nook{TAG:0e00000003000200ffff} để làm đồ không nhỉ?",
        "011_01_a": "{TAG:0e0028000000040001cd0000}Cùng chế tạo nào!",
        "011_01_b": "Tùy biến món đồ.",
        "011_01_c": "{TAG:0e0028000000040001cd0000}Để sau vậy.",
        "011_02": "Mình có nên mượn bàn chế tạo của {TAG:0e000000030002000300}Tom Nook{TAG:0e00000003000200ffff} để làm đồ không nhỉ?",
        "011_02_a": "{TAG:0e0028000000040001cd0000}Cùng chế tạo nào!",
        "011_02_b": "Tham gia buổi hướng dẫn.",
        "011_02_c": "{TAG:0e0028000000040001cd0000}Để sau vậy.",
        "031_a": "{TAG:0e0028000000040000cd0000}Chế tạo tiếp nào!",
        "031_b": "{TAG:0e0028000000040000cd0000}Xong hết rồi.",
        "031_01_a": "{TAG:0e0028000000040000cd0000}Chế tạo tiếp nào!",
        "031_01_b": "{TAG:0e0028000000040000cd0000}Xong hết rồi.",
        "031_02_a": "{TAG:0e0028000000040000cd0000}Chế tạo tiếp nào!",
        "031_02_b": "{TAG:0e0028000000040000cd0000}Xong hết rồi.",
        "031_03_a": "{TAG:0e0028000000040000cd0000}Chế tạo tiếp nào!",
        "031_03_b": "{TAG:0e0028000000040000cd0000}Xong hết rồi.",
        "032_a": "{TAG:0e0028000000040000cd0000}Tùy biến tiếp.",
        "032_b": "{TAG:0e0028000000040000cd0000}Tạm thời xong rồi.",
        "051": "Đang có khách ở đây nên để lát nữa mình hẵng tham gia buổi hướng dẫn nhé.",
        "053": "{TAG:0e000000030002000300}Tom Nook{TAG:0e00000003000200ffff} hiện không có ở đây, để lúc khác mình tham gia hướng dẫn vậy.",
    },
    # TalkFtr_USen/FTR_Chest
    "FTR_Chest": {
        "003": "Ôi! Trống trơn luôn!",
        "005": "Chà! Cả một bộ sưu tập quần áo đồ sộ!",
        "006": "Nhiều quần áo quá chừng...",
        "010": "He he. Trong này có bộ trang phục tên là \"{TAG:0e000000030002000100}{TAG:0e0073000600020000cd}{TAG:0e00000003000200ffff}\".",
        "008_a": "Thay đồ.",
        "008_b": "Không đổi.",
        "009_a": "Thay đồ.",
        "009_b": "Chỉnh trang phục đũa phép.",
        "009_c": "Không đổi.",
        "011_a": "Thay đồ.",
        "011_b": "Không đổi.",
        "012": "Không thể chỉnh đồ khi đang biến hình bằng đũa phép.",
        "013": "Không thể thay đồ khi đang mặc trang phục đũa phép.",
        "014": "Không thể cất thêm đồ vì kho chứa đã chật kín rồi!",
        "016": "Không thể lấy đồ ra lúc này vì túi đồ của mình đã đầy rồi.",
        "017": "Không thể chỉnh đồ khi đang dùng ứng dụng Kiến thiết Đảo.",
        "018": "Không thể thay đồ khi đang dùng ứng dụng Kiến thiết Đảo.",
        "019": "Đang mặc bộ đồ lặn thì không thay quần áo được.",
        "020": "Đang mặc bộ đồ lặn thì không chỉnh trang phục được.",
        "022": "Mình có nên dùng tủ này để thay đồ không nhỉ?",
        "022_a": "Đổi quần áo.",
        "022_b": "Chỉnh đồng phục đi làm.",
        "022_c": "Chỉnh trang phục đũa phép.",
        "022_d": "Không đổi.",
        "023": "Mình có nên dùng tủ này để thay đồ không nhỉ?",
        "023_a": "Đổi quần áo.",
        "023_b": "Chỉnh đồng phục đi làm.",
        "023_c": "Không đổi.",
        "024": "Mình có nên đổi đồng phục không?",
        "024_a": "Đổi đồng phục.",
        "024_b": "Không đổi.",
        "100": "Không thể thay đồ khi đang mặc trang phục mượn từ khu nghỉ dưỡng.",
        "101": "Không thể chỉnh trang phục khi đang mặc đồ mượn từ khu nghỉ dưỡng.",
    },
    # Dialog_USen/DIALOG_Msg
    "DIALOG_Msg": {
        "0011_a": "{TAG:0e000000030002000600}Xóa.{TAG:0e00000003000200ffff}",
        "0012_a": "{TAG:0e000000030002000600}Xóa.{TAG:0e00000003000200ffff}",
        "8123_a": "{TAG:0e000000030002000600}Xóa bỏ.{TAG:0e00000003000200ffff}",
        "8132_a": "{TAG:0e000000030002000600}Xóa bỏ.{TAG:0e00000003000200ffff}",
    },
    # Dialog_USen/DIALOG_Mouse
    "DIALOG_Mouse": {
        "0010": "{TAG:0e000000030002000000}Về điều khiển bằng chuột{TAG:0e00000003000200ffff}",
    },
    # TalkObj_USen/OBJ_WherearenMncBox
    "OBJ_WherearenMncBox": {
        "001_a": "Bỏ nguyên liệu vào hộp.",
        "001_b": "Xem danh sách nguyên liệu.",
        "001_c": "Đọc mẩu giấy nhắn.",
        "001_d": "Không có gì.",
        "002": "Có vẻ như chiếc hộp này đựng được rất nhiều đồ đấy.",
        "003_a": "Bỏ nguyên liệu vào hộp.",
        "003_b": "Xem danh sách nguyên liệu.",
        "003_c": "Đọc mẩu giấy nhắn.",
        "003_d": "Không có gì.",
        "010": "Toàn bộ nguyên liệu cần thiết đều đã có sẵn bên trong rồi.",
        "011": "Không còn mẩu giấy nhắn nào khác ở đây.",
    },
    # TalkObj_USen/OBJ_WherearenAmiiboDevice
    "OBJ_WherearenAmiiboDevice": {
        "001_01": "Để lúc khác mình tìm khách hàng mới vậy. Hiện mình đang bận phụ trách nhà cho {TAG:0e0073000100020001cd} rồi.",
        "001_02": "Để lúc khác mình tìm khách hàng mới vậy. Hiện mình đang bận phụ trách nhà cho {TAG:0e0073000100020001cd} rồi.",
        "002": "Mình đang có việc khác cần làm rồi, để lúc khác hẵng tìm khách hàng mới vậy.",
        "101_a": "Liên hệ ai đó.",
        "101_b": "Thôi, để lúc khác.",
        "102_a": "Tìm bạn cùng phòng.",
        "102_b": "Thôi, để lúc khác.",
        "303_01": "Không thể kết nối với khách hàng này.",
        "303_02": "Không thể kết nối với những khách hàng này.",
        "307": "Không thể mời vị khách đó tới công trình này!",
        "401": "Bạn có muốn kết nối với khách hàng này không?",
        "402": "Bạn có muốn kết nối với một khách hàng khác không?",
        "404": "Bạn có muốn kết nối với một người đại diện trong cặp đôi này không?",
        "405": "Bạn muốn kết nối với ai trong cặp đôi này?",
        "405_c": "Mình đổi ý rồi.",
        "501": "Cảm ơn bạn đã tin tưởng sử dụng dịch vụ.",
    },
    # TalkObj_USen/OBJ_TradeBox
    "OBJ_TradeBox": {
        "001": "Hộp gửi đồ hiện tại chưa thể sử dụng được.",
        "051": "Hộp gửi đồ hiện tại chưa thể sử dụng được.",
    }
}

# 2. PHRASAL & COLLOQUIAL POLISHING REPLACEMENTS (NATURAL WESTERN TONE)
PHRASE_REPLACEMENTS = [
    # Remove accidental repeated tokens
    (r'\bTiệm Tiệm Nook\'s Cranny\b', "Tiệm Nook's Cranny"),
    (r'\bTiệm Nook\'s Cranny\b', "Tiệm Nook's Cranny"),
    
    # Tom Nook / Orientation fixes
    (r'Tôi có thể vui lòng không gặp bạn\??', "Cho tôi xin vài phút trao đổi nhé?"),
    (r'Tôi có thể vui lòng không', "Tôi có thể xin phép"),
    (r'bạn có thể vui lòng không', "bạn có thể giúp tôi một chút được không"),
    (r'vui lòng không gặp', "xin phép làm phiền"),
    (r'\bbon mồm quá rồi\b', "lại thao thao bất tuyệt mất rồi"),
    (r'\bChủ tịch Nook\b', "Tom Nook"),
    
    # "No pressure!" -> natural Vietnamese
    (r'Không có áp lực!?', "Cứ thong thả nhé!"),
    (r'không có áp lực', "không phải vội đâu"),
    
    # "We go way back" -> natural Vietnamese
    (r'Chúng ta quay lại thôi nào\.?', "Tụi tôi chơi thân với nhau từ hồi nào tới giờ."),
    
    # "Could I please have a word" / "traveling all the way here"
    (r'đi suốt chặng đường ở đây từ một hòn đảo khác', "lặn lội đường xa từ hòn đảo khác tới đây"),
    (r'đi suốt chặng đường ở đây', "lặn lội đường xa tới đây"),
    (r'đi suốt chặng đường', "lặn lội đường xa"),
    
    # Amiibo phone call greeting: "You have reached Wisp"
    (r'Bạn đã đạt đến\s+(\{TAG:[0-9a-fA-F]+\}[^\}]+\{TAG:[0-9a-fA-F]+\})', r'\1 xin nghe đây ạ!'),
    (r'Bạn đã đạt đến\s+([A-ZÀ-Ỹa-zà-ỹ0-9\s]+)', r'\1 xin nghe đây ạ!'),
    
    # Event reactions & Slang
    (r'Tôi không thể vượt qua\s+(\{TAG:[0-9a-fA-F]+\}Timmy\{TAG:[0-9a-fA-F]+\}\s+và\s+\{TAG:[0-9a-fA-F]+\}Tommy\{TAG:[0-9a-fA-F]+\})', r'Trời ơi, \1 cưng xỉu luôn á'),
    (r'Họ trông RẤT TRƯỚC trong bộ trang phục', "Trông hai đứa đáng yêu ghê trong bộ đồ"),
    (r'Họ trông RẤT TRƯỚC', "Trông hai đứa đáng yêu ghê"),
    (r'đóng đinh nó', "chuẩn không cần chỉnh"),
    (r'người bạn độc ác đâu rồi làm vỡ bong bóng', "ai nỡ lòng nào bắn vỡ bóng bay thế này"),
    (r'thiết bị đầu cuối này', "thiết bị này"),
    (r'khách sạn ở đây bây giờ', "khu nghỉ dưỡng ở đây"),
    (r'công việc kinh doanh đang bùng nổ', "Cửa hàng buôn may bán đắt ghê"),
    (r'tức là về\s+(\{TAG:[0-9a-fA-F]+\})nếu bạn có thời gian', r'về việc này nếu bạn có thời gian rảnh'),
    (r'Tôi có chuyện muốn nói chuyện', "Tôi có chuyện này muốn trao đổi"),
    (r'Bạn có phải không\?\s*chắc chắn về điều này\?', "Bạn có chắc chắn về điều này không?"),
    
    # Clean robotic grammar
    (r'\bđược lưu lại\b', "được lưu"),
    (r'\bđược lưu thành công\b', "đã lưu thành công"),
    (r'\bvới sự giúp đỡ của bạn với\b', "với sự giúp đỡ nhiệt tình của bạn"),
    (r'\bsự giúp đỡ của bạn với\b', "sự hỗ trợ của bạn dành cho"),
    (r'chăm sóc bạn', "tiếp đón bạn"),
]

# 3. ANTI-WUXIA PRONOUN REWRITES
PRONOUN_REWRITES = [
    # Elimination of "ngươi"
    (r'\bngươi không cần phải đứng\b', "bạn không cần phải đứng trơ"),
    (r'\bNhìn ngươi đi đi\b', "Nhìn bạn kìa"),
    (r'\bNhìn ngươi kìa\b', "Nhìn bạn kìa"),
    (r'\btát ngươi\b', "điểm mặt bạn"),
    (r'\bthanh lịch như\s*(\{TAG:[0-9a-fA-F]+\})?\s*ngươi\b', r'thanh lịch như \1bạn'),
    (r'\bcho ngươi\b', "cho bạn"),
    (r'\bvới ngươi\b', "với bạn"),
    (r'\bcủa ngươi\b', "của bạn"),
    (r'\bgặp ngươi\b', "gặp bạn"),
    (r'\bnhờ ngươi\b', "nhờ bạn"),
    (r'\bnhư ngươi\b', "như bạn"),
    (r'\bbảo ngươi\b', "bảo bạn"),
    (r'\bngươi có thể\b', "bạn có thể"),
    (r'\bngươi hãy\b', "bạn hãy"),
    (r'\bngươi sẽ\b', "bạn sẽ"),
    (r'\bngươi đã\b', "bạn đã"),
    (r'\bngươi đang\b', "bạn đang"),
    (r'\bngươi\b', "bạn"),
    
    # Elimination of "ta" (excluding chúng ta, người ta, tụi ta, bản thân ta, TA-DA)
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bTa khuyên cậu\b', "Tôi khuyên cậu"),
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bTa nghĩ\b', "Tôi nghĩ"),
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bTa muốn\b', "Tôi muốn"),
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bTa sẽ\b', "Tôi sẽ"),
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bTa biết\b', "Tôi biết"),
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bTa thấy\b', "Tôi thấy"),
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bTa e rằng\b', "Tôi e rằng"),
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bTa có\b', "Tôi có"),
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bTa chưa\b', "Tôi chưa"),
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bTa đã\b', "Tôi đã"),
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bTa đang\b', "Tôi đang"),
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bTa bảo\b', "Tôi bảo"),
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bta khuyên cậu\b', "tôi khuyên cậu"),
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bta nghĩ\b', "tôi nghĩ"),
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bta muốn\b', "tôi muốn"),
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bta sẽ\b', "tôi sẽ"),
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bta biết\b', "tôi biết"),
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bta thấy\b', "tôi thấy"),
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bta e rằng\b', "tôi e rằng"),
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bta có\b', "tôi có"),
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bta chưa\b', "tôi chưa"),
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bta đã\b', "tôi đã"),
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bta đang\b', "tôi đang"),
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bcho ta\b', "cho tôi"),
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bcủa ta\b', "của tôi"),
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bvới ta\b', "với tôi"),
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bgiúp ta\b', "giúp tôi"),
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bgọi ta\b', "gọi tôi"),
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bbảo ta\b', "bảo tôi"),
    
    # Generic isolated "ta" at sentence boundary or with punctuation
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bTa\b(?!-DA)(?!-da)(?!DA)', "Tôi"),
    (r'(?<![Cc]húng )(?<![Nn]gười )(?<![Tt]ụi )(?<![Tt]ất cả chúng )(?<![Bb]ản thân )\bta\b(?!-DA)(?!-da)(?!DA)', "tôi"),
    
    # Other wuxia artifacts
    (r'\btiểu tử\b', "cậu nhóc"),
    (r'\bcác hạ\b', "bạn"),
]

# 4. INVISIBLE TAG SPACING ENGINE 2.0
def fix_all_tag_spacing(s):
    if not s:
        return s
    
    # Rule 1: Move space inside color tag outside
    # e.g. {TAG:color}Timmy {TAG:reset} -> {TAG:color}Timmy{TAG:reset} 
    s = re.sub(r'(\{TAG:0e000000030002000[123]00\}[^\{]*?)[ \t]+(\{TAG:0e00000003000200ffff\})', r'\1\2 ', s)
    
    # Rule 2: Punctuation directly after any tag should NOT have leading space
    # e.g. {TAG:...} , -> {TAG:...},
    # e.g. {TAG:...} . -> {TAG:...}.
    s = re.sub(r'(\{TAG:[0-9a-fA-F]+\})[ \t]+([.,!?:;])', r'\1\2', s)
    
    # Rule 3: Word character + Open color tag OR Variable tag (player, villager, item) without space
    # Tags: 0e000000030002000[123]00 (color), 0e006e... (variable), 0e0073... (villager), 0e007d... (item), 0e005a... (number)
    s = re.sub(r'([a-zA-ZÀ-ỹ0-9])(\{TAG:(?:0e000000030002000[123]00|0e006e|0e0073|0e007d|0e005a)[0-9a-fA-F]*\})', r'\1 \2', s)
    
    # Rule 4: Close color tag (reset) OR Variable tag + Word character without space
    # e.g. {TAG:reset}hoặc -> {TAG:reset} hoặc
    # e.g. {TAG:0e0073...}có -> {TAG:0e0073...} có
    s = re.sub(r'(\{TAG:(?:0e00000003000200ffff|0e006e|0e0073|0e007d|0e005a)[0-9a-fA-F]*\})([a-zA-ZÀ-ỹ0-9])', r'\1 \2', s)
    
    # Rule 5: Pause tags and emotion/sound tags between words without any space
    # When tags like {TAG:0e000a...} (typewriter pause) or {TAG:0e0028...} sit between two words,
    # the game engine hides them, causing the words to glue together if there's no space.
    def fix_invisible_tag_glue(m):
        w1, tags, w2 = m.group(1), m.group(2), m.group(3)
        # Avoid breaking rainbow single letters (e.g. S{TAG}U{TAG}P{TAG}E{TAG}R)
        if len(w1) == 1 and len(w2) == 1 and w1.isupper() and w2.isupper():
            return m.group(0)
        return f'{w1} {tags}{w2}'
    
    prev = ""
    while prev != s:
        prev = s
        s = re.sub(r'([a-zA-ZÀ-ỹ0-9]{2,}|[a-zà-ỹ])((?:\{TAG:[0-9a-fA-F]+\})+)([a-zA-ZÀ-ỹ0-9]{2,}|[a-zà-ỹ])', fix_invisible_tag_glue, s)
        
    # Rule 6: Punctuation (.,!?) + tags + Word without space
    # e.g. đơn giản,{TAG}được -> đơn giản, {TAG}được
    s = re.sub(r'([.!?,:;])((?:\{TAG:[0-9a-fA-F]+\})+)([a-zA-ZÀ-ỹ0-9])', r'\1 \2\3', s)
    
    # Rule 7: Comma or punctuation immediately followed by letter (not digits):
    s = re.sub(r'(,)([a-zA-ZÀ-ỹ])', r'\1 \2', s)
    
    # Rule 8: Clean multiple spaces while preserving single newlines
    s = re.sub(r'[ ]{2,}', ' ', s)
    
    return s

def polish_entry(filename, label, dst, src):
    if not dst:
        # Check direct translation
        base = os.path.basename(filename).replace(".msbt.json", "").replace(".json", "")
        if base in DIRECT_TRANSLATIONS and label in DIRECT_TRANSLATIONS[base]:
            return DIRECT_TRANSLATIONS[base][label], True
        return dst, False
    
    orig = dst
    res = dst
    
    # 1. Direct translation override if label is matched
    base = os.path.basename(filename).replace(".msbt.json", "").replace(".json", "")
    if base in DIRECT_TRANSLATIONS and label in DIRECT_TRANSLATIONS[base]:
        res = DIRECT_TRANSLATIONS[base][label]
    
    # 2. Phrasal & colloquial polishing
    for pat, rep in PHRASE_REPLACEMENTS:
        res = re.sub(pat, rep, res)
        
    # 3. Persona / Anti-wuxia pronoun rewrites
    for pat, rep in PRONOUN_REWRITES:
        res = re.sub(pat, rep, res)
        
    # 4. Invisible tag spacing engine 2.0
    res = fix_all_tag_spacing(res)
    
    return res, (res != orig)

def run():
    print(f"=== Polishing Western Dialogue & Tag Spacing across {TRANSLATED_DIR} ===")
    
    total_files = 0
    modified_files = 0
    total_entries = 0
    modified_entries = 0
    mod_by_arc = {}
    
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
            
            entries = data.get("entries", []) if isinstance(data, dict) else data
            file_mod = False
            
            for entry in entries:
                if not isinstance(entry, dict):
                    continue
                total_entries += 1
                label = entry.get("label", "")
                src = entry.get("src", "")
                dst = entry.get("dst", entry.get("text", ""))
                
                new_dst, changed = polish_entry(f, label, dst, src)
                if changed:
                    if "dst" in entry:
                        entry["dst"] = new_dst
                    else:
                        entry["text"] = new_dst
                    file_mod = True
                    modified_entries += 1
            
            if file_mod:
                modified_files += 1
                arc = p.replace(TRANSLATED_DIR, "").strip(os.sep).split(os.sep)[0]
                mod_by_arc[arc] = mod_by_arc.get(arc, 0) + 1
                with open(p, "w", encoding="utf-8") as out_f:
                    json.dump(data, out_f, ensure_ascii=False, indent=2)
                    
    print("\n--- Polish Summary ---")
    print(f"Total files scanned:    {total_files}")
    print(f"Modified files:         {modified_files}")
    print(f"Total entries scanned:  {total_entries}")
    print(f"Modified entries:       {modified_entries}")
    print("\nModified files by archive:")
    for arc, cnt in sorted(mod_by_arc.items(), key=lambda x: -x[1]):
        print(f"  {arc:25}: {cnt} files")

if __name__ == "__main__":
    run()
