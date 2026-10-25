import json
import re

TAG_REGEX = re.compile(r'\{TAG:[0-9a-fA-F]+\}')
def get_tags(text):
    return TAG_REGEX.findall(text)

fp = '/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/translated/TalkNNpc_USen/B2_Ha/Conv/HA_Conv_KO.msbt.json'
with open(fp, 'r', encoding='utf-8') as f:
    d = json.load(f)

SURGICAL = [
    ("001", "nghĩ tớ ấy có thể", "nghĩ bác ấy có thể"),
    ("001", "đưa tớ vào", "thách đấu tớ môn"),
    ("001", "Nói gì thế", "Cậu thấy sao"),
    ("001", "cần gì để đánh bại tớ", "đủ sức đánh bại tớ không"),
    ("001_a", "Không có cuộc thi", "Khỏi phải bàn cãi"),
    ("001_b", "Rất tiếc! Không đời nào!", "Úi chà! Không đời nào!"),
    ("002", "Gahaha!", "Khà khà khà!"),
    ("002", "không có gì ngoài không khí nóng!", "chỉ toàn chém gió bốc phét thôi!"),
    ("002", "Tớ đang ở thời kỳ đỉnh cao", "Bác đây đang ở thời kỳ hoàng kim"),
    ("002", "của mình,\nTớ nói cho cậu biết,", "đấy,\nbác nói cho mà biết,"),
    ("003", "Cậu thực sự nghĩ vậy à?", "Bác thực sự nghĩ vậy sao?"),
    ("003", "chúng tớ có thể đối đầu", "cháu với bác có thể so tài"),
    ("003", "nếu\ncậu muốn,", "nếu\nbác muốn,"),
    ("003", "nếu cậu bị bong gân gì đó, tớ sẽ\nnâng cậu lên trực thăng cứu hộ!", "nếu bác có trẹo hông hay bong gân, cháu sẽ\nvác bác chạy thẳng lên trực thăng cứu hộ luôn!"),
    ("004", "CÁI GÌ?! Cậu có chút can đảm đấy,\ncậu biết điều đó không?!", "CÁI GÌ CƠ?! Cháu to gan thật đấy,\nbiết chưa hả?!"),
    ("004", "Tớ sẽ cho cậu biết tớ đã từng", "bác cho cháu biết hồi xưa bác từng là"),
    ("004", "chủ tịch câu lạc bộ!", "chủ nhiệm câu lạc bộ lừng lẫy đấy!"),
    ("005", "ĐÃ có một tổng thống!", "lại có cả chủ nhiệm nữa đấy!"),
    ("006", "tớ sẽ cho cậu xem!", "để bác cho nhóc thấy!"),
    ("006", "Cậu và tớ! Đi thôi!", "Cháu với bác! Nhào vô!"),
    ("007", "Này, chậm lại thôi, {TAG:0e006e001f00020001cd}!", "Này, từ từ đã bác, {TAG:0e006e001f00020001cd}!"),
    ("007", "không muốn làm cậu {TAG:0e0028000900040000cd0000}bị tổn thương!", "đâu muốn làm bác {TAG:0e0028000900040000cd0000}bị thương đâu!"),
    ("007", "vinh quang trước đây", "vinh quang thời xưa"),
    ("008", "Cựu vinh quang?!", "Vinh quang THỜI XƯA á?!"),
    ("008", "Tớ đã từng là á quân", "Bác từng giành á quân"),
    ("008", "chung kết cấp cao của quận!", "chung kết giải lão tướng cả huyện đấy!"),
    ("008", "Tớ đã ở trên báo", "Bác lên cả trang nhất báo"),
    ("008", "Hãy mang nó đến,", "Nhào vô so tài đi,"),
    ("009", "A-cậu ổn chứ?!", "B-bác có sao không đấy?!"),
    ("009", "cậu đừng la hét như vậy", "bác đừng có hét toáng lên như thế"),
    ("009", "lưng của cậu", "lưng của bác"),
    ("101", "{TAG:0e006e001f00020001cd}, tớ vừa nghĩ ra", "Bác {TAG:0e006e001f00020001cd} ơi, cháu vừa nghĩ ra"),
    ("102", "ĐÓ thật bất ngờ! {TAG:0e000a00000002002800}{TAG:0e0028000d00040000cd0000}Được rồi", "Ồ, bất ngờ chưa kìa! {TAG:0e000a00000002002800}{TAG:0e0028000d00040000cd0000}Được rồi"),
    ("103", "Cậu biết đấy,", "Bác biết đấy,"),
    ("103", "người như tớ", "người giống hệt cháu"),
    ("104", "Tớ nghĩ có lẽ tớ đã, uh", "Bác cứ tưởng cháu định nói gì..."),
    ("104", "bằng cách nào đó làm cho toàn bộ vũ trụ trở nên tuyệt vời hơn?", "coi việc có thêm một đứa nghiện gym là điều kỳ diệu của vũ trụ đấy hả?"),
    ("105", "Chính xác!", "Chính xác ạ!"),
    ("106", "Cậu biết đấy,", "Nhóc à,"),
    ("107", "Đúng vậy, không gian thật tuyệt vời!", "Bác nói cũng phải! Phải luyện tập chăm chỉ hơn mới được!"),
    ("108", "Đó {TAG:0e006e0000000000} ừm {TAG:0e006e0000000000}ừ, {TAG:0e000a0002000000}", "Cái thằng nhóc này... {TAG:0e006e0000000000}{TAG:0e000a0002000000}"),
    ("109", "Dù cậu có tin hay không,", "Dù bác có tin hay không,"),
    ("110", "Hả! {TAG:0e000a0002000000}Không đời nào", "Hả! {TAG:0e000a0002000000}Không đời nào đâu nhóc ơi"),
    ("111", "CÁI GÌ? {TAG:0e000a00000002002800}{TAG:0e000a0002000000}{TAG:0e000a0009000000}Tớ sẽ cho cậu thấy!", "CÁI GÌ CƠ?! {TAG:0e000a00000002002800}{TAG:0e000a0002000000}{TAG:0e000a0009000000}Cháu sẽ chứng minh cho bác thấy!"),
    ("112", "Tha cho tớ đi! {TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Gahaha!", "Thôi thôi xin nhóc! {TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Khà khà khà!"),
    ("201", "Ôi, {TAG:0e006e001f00020001cd} nhìn khỏe quá!", "Ôi, bác {TAG:0e006e001f00020001cd} nhìn khỏe khoắn quá!"),
    ("202", "Ồ, tớ không làm gì đặc biệt cả", "Ồ, bác có tập tành gì đặc biệt đâu"),
    ("202", "Không bao giờ\nnghe nói về cái đó.", "Bác chưa bao giờ\nnghe nói về cái đó."),
    ("203", "không phải\nmột buổi tập luyện. {TAG:0e00000004000000}{TAG:0e00320003000000}{TAG:0e006e0005000000} chỉ là điều tớ nói thôi", "không phải\nlà bài tập đâu bác. {TAG:0e00000004000000}{TAG:0e00320003000000}{TAG:0e006e0005000000} chỉ là câu cửa miệng cháu hay nói"),
    ("203", "Lúc nào tớ cũng nói", "Lúc nào cháu cũng nói"),
    ("204", "Hừ! {TAG:0e000a0002000000} Một mặt, có thể cậu\nnên gặp bác sĩ về điều đó.", "Hừm! {TAG:0e000a0002000000}Một mặt thì có khi nhóc\nnên đi khám bác sĩ xem sao."),
    ("204", "cậu sẽ khó chịu lắm nếu\nTớ bắt đầu hét lên", "nhóc có khó chịu không nếu\nbác bắt đầu hét lên"),
    ("205", "Tất cả là của tớ", "Nhường bác dùng luôn đấy"),
    ("205", "khiến tớ\nnói {TAG:0e006e0005000000} bớt", "khiến cháu\nbớt buột miệng nói {TAG:0e006e0005000000}"),
    ("205", "Nhưng hãy cẩn thận nhé.", "Nhưng bác phải cẩn thận nhé."),
    ("205", "có lẽ có suy nghĩ của nó\ncủa riêng,", "có khi tự điều khiển cả tâm trí bác luôn đấy,"),
    ("206", "Sẽ được, {TAG:0e006e0005000000}! {TAG:0e000a0002000000}Cảm ơn cậu\nvui lòng,", "Bác nhớ rồi, {TAG:0e006e0005000000}! {TAG:0e000a0002000000}Cảm ơn nhóc\nnhiều nhé,"),
    ("206", "Ờ, {TAG:0e006e0005000000}!", "Tiêu rồi nhóc ơi, {TAG:0e006e0005000000}!"),
]

applied = 0
for lbl, old_s, new_s in SURGICAL:
    for e in d.get('entries', []):
        if e.get('label') == lbl:
            orig = e.get('dst', '')
            if old_s in orig:
                orig_tags = get_tags(orig)
                cand = orig.replace(old_s, new_s)
                cand_tags = get_tags(cand)
                if orig_tags == cand_tags:
                    e['dst'] = cand
                    applied += 1
                else:
                    print(f"Tag mismatch on {lbl} with {old_s}!")
            else:
                print(f"Substring not found in {lbl}: {old_s}")

with open(fp, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=2)

print(f"Applied {applied}/{len(SURGICAL)} surgical fixes in HA_Conv_KO!")
