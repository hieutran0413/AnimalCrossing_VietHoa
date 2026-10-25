import json
import glob
import re
import os

all_files = glob.glob('translated/**/*.json', recursive=True)

rules = [
    # Jock work out
    (r'thực sự đang làm việc\s*ra ngoài\.\s*(\{TAG:[^}]+\})Gần như tớ rồi!', r'tập luyện hăng say lắm! \1Chăm tập gym gần bằng tớ rồi đấy!'),
    
    # Cranky make sense / wild curves
    (r'Chưa bao giờ thấy việc làm có ý nghĩa gì\s*một kế hoạch cho năm tới\.\s*(\{TAG:[^}]+\}\{TAG:[^}]+\}\{TAG:[^}]+\})Ở đây đủ lâu để biết\s*không có kế hoạch nào cho tất cả\s*những đường cong hoang dã mà cuộc sống đã dành sẵn cho cháu\.',
     r'Bác chẳng bao giờ thấy việc lập kế hoạch cho năm mới có ích gì cả. \1Sống trên đời đủ lâu để hiểu rằng chẳng kế hoạch nào lường trước được những khúc quanh bất ngờ của cuộc đời đâu cháu.'),
    
    # Peppy celebrity look / call dibs
    (r'Nếu chúng tớ may mắn, một trong số họ sẽ nhìn\s*như một gương mặt nổi tiếng!\s*(\{TAG:[^}]+\})\s*(\{TAG:[^}]+\})Tớ gọi dibs vào\s*giơ nó lên để chụp ảnh,\s*\'K\?',
     r'Nếu tụi mình may mắn, biết đâu có củ quả mọc ra trông y hệt gương mặt của người nổi tiếng thì sao! \1\2Tớ xí phần cầm nó tạo dáng chụp ảnh đấy nhé, chịu không?'),
    
    # Snooty on a trip
    (r'và tôi đang ở trên một\s*chuyến đi nhỏ cùng nhau có một chuyến đi đáng yêu\s*thời gian\.',
     r'và tôi vừa có một chuyến du lịch ngắn ngày cùng nhau vô cùng tuyệt vời.'),
    
    # Normal take up on invitation
    (r'Mình đã\s*mong muốn đưa bạn lên trên loại của bạn\s*lời mời,',
     r'Mình rất nóng lòng muốn nhận lời mời chu đáo của cậu đấy,'),
    
    # Snooty loan / rumor
    (r'Lời trên đảo là\s*(\{TAG:[^}]+\}\{TAG:[^}]+\})họ đã quản lý\s*để hoàn thành việc trả lại một số loại\s*của khoản vay\.',
     r'Dân tình trên đảo đang đồn là \1họ vừa trả xong một khoản vay nợ đấy.'),
    (r'Hạ gục đủ loại\s*của bóng bay ngày hôm qua, phải không\?',
     r'Hôm qua bắn rụng đủ mọi loại bóng bay trên trời luôn, đúng không nào?'),
     
    # Peppy carpet / sweet as honeybee
    (r'Từ đó ngọt ngào như ong mật\s*Tớ đang tìm kiếm tấm thảm hoàn hảo\.',
     r'Tin này ngọt ngào như mật ong vậy, vì tớ đang đỏ mắt tìm kiếm tấm thảm hoàn hảo.'),
    (r'nhưng cũng có loại\s*của,\s*(\{TAG:[^}]+\})cậu biết đấy,\s*(\{TAG:[^}]+\})sức quyến rũ vượt thời gian\.',
     r'nhưng cũng phải mang \1nét duyên dáng, \2vừa cổ điển lại không bao giờ lỗi mốt cơ.'),

    # Garden / take care of
    (r'Chăm sóc của sân là gần như niềm vui như chăm sóc củ cải\.',
     r'Chăm sóc sân vườn cũng mang lại nhiều niềm vui chẳng kém gì chăm sóc những củ cải đâu cháu.'),
    (r'chăm sóc của bãi cỏ già,', 'chăm sóc bãi cỏ này giúp bác,'),
    (r'chăm sóc\s*của cái cây này', 'chăm sóc cái cây này'),
    (r'chăm sóc\s*của cây này', 'chăm sóc cây này'),
    (r'chăm sóc\s*của những cây này', 'chăm sóc những cây này'),
    
    # Go ahead and
    (r'Tôi sẽ đi trước và lấy nó ra khỏi tay bạn\.', 'Để tôi thu lại giúp bạn nhé.'),
    (r'Cậu cứ đi trước và làm bất cứ điều gì cậu thích!', 'Cháu cứ tự nhiên thiết kế theo ý thích nhé!'),
    (r'Chị đã đi trước và lấy nó cho nhóc\.', 'Chị liền mua luôn về tặng nhóc này.'),
    (r'Chị đã đi trước và có được thói quen của mình\.', 'Chị gọi luôn món quen thuộc của mình rồi.'),
    (r'mình đã đi trước và lấy cho cậu', 'mình đã tiện tay mua tặng cậu'),
    (r'Mình đã đi trước và đưa cho bạn', 'Mình đã bỏ sẵn vào túi cho cậu'),
    (r'Tôi đã đi trước và\s*đặt một số', 'Tôi đã tiện tay bỏ sẵn ít'),
    (r'Tôi đã đi trước và\s*bỏ một số', 'Tôi đã tiện tay bỏ sẵn ít'),
    
    # Take a trip (Countdown bathroom / snack)
    (r'Hãy để bác làm một chuyến đi nhanh tới\s*phòng tắm và tủ đồ ăn nhẹ',
     r'Để bác tạt nhanh qua nhà vệ sinh với lục lọi cái tủ đồ ăn vặt'),
    (r'Tớ sẽ làm một chuyến đi qua đêm\s*một ngày nào đó\.',
     r'Một ngày nào đó tớ sẽ đi du lịch nghỉ qua đêm cho xem.'),
    
    # Have a look / Take a look
    (r'Hãy để ol\' (\{TAG:[^}]+\})Zipper(\{TAG:[^}]+\}) lấy\s*một cái nhìn',
     r'Để lão \1Zipper\2 này xem qua chút nào'),
    (r'lấy một cái\s*nhìn vào những thứ', 'ngó qua các món đồ'),
    (r'lấy\s*một cái nhìn vào bên trong', 'ngó vào bên trong xem thử'),
    (r'có\s*một cái nhìn vào cuốn sách', 'ngắm nhìn cuốn sách'),
    (r'có một cái nhìn vào những bức ảnh', 'ngắm nhìn những bức ảnh'),
]

applied = 0
files_changed = set()

for fp in all_files:
    with open(fp, 'r', encoding='utf-8') as f:
        d = json.load(f)
        
    changed = False
    for e in d.get('entries', []):
        cur_dst = e.get('dst', '')
        if not cur_dst:
            continue
            
        new_dst = cur_dst
        for pat, repl in rules:
            new_dst = re.sub(pat, repl, new_dst)
            
        if new_dst != cur_dst:
            old_tags = re.findall(r'\{TAG:[^}]+\}', cur_dst)
            new_tags = re.findall(r'\{TAG:[^}]+\}', new_dst)
            assert old_tags == new_tags, f"Tag mismatch in {fp}::{e.get('label')}"
            e['dst'] = new_dst
            changed = True
            applied += 1
            
    if changed:
        with open(fp, 'w', encoding='utf-8') as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
        files_changed.add(fp)

print(f"Applied second wave calque fixes to {applied} entries across {len(files_changed)} files.")
