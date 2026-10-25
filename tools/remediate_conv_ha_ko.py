#!/usr/bin/env python3
import json
import re

TAG_REGEX = re.compile(r'\{TAG:[0-9a-fA-F]+\}')
def get_tags(text):
    return TAG_REGEX.findall(text)

fp = '/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/translated/TalkNNpc_USen/B2_Ha/Conv/HA_Conv_KO.msbt.json'
with open(fp, 'r', encoding='utf-8') as f:
    d = json.load(f)

REWRITES = {
    "001": '{TAG:0e0028000200040000cd0000}Này, {TAG:0e006e0003000000}, {TAG:0e000a0002000000}nghe này! {TAG:0e00000004000000}Bác {TAG:0e006e001f00020001cd} nghĩ bác ấy có thể ăn đứt tớ môn {TAG:0e0087000600020000cd} đấy. {TAG:0e000a00000002002800}{TAG:0e0014000200020007cd}{TAG:0e0028000800040003cd0000}{TAG:0e0028001400040000cd0000}Ha ha ha! {TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Cậu thấy sao, {TAG:0e006e0003000000}? {TAG:0e000a00000002002800}{TAG:0e0014000200020008cd}{TAG:0e0028000500040000cd0000}Cậu có nghĩ bác {TAG:0e006e001f00020001cd} đủ sức đánh bại tớ không?',
    "001_a": 'Chuẩn rồi! Khỏi phải bàn cãi!',
    "001_b": '{TAG:0e0028000000040001cd0000}Úi chà! Không đời nào!',
    "002": '{TAG:0e0028001400040000cd0000}Khà khà khà! {TAG:0e0028000b00040002cd0000}{TAG:0e000a00000002002800}{TAG:0e0028002900040000cd0000}Thấy chưa hả, {TAG:0e006e001f00020000cd}? {TAG:0e000a0002000000}Ngay cả cháu {TAG:0e006e0003000000} cũng biết nhóc chỉ toàn chém gió bốc phét thôi! {TAG:0e00000004000000}{TAG:0e0028003500040000cd0000}Bác đây đang ở thời kỳ hoàng kim về môn {TAG:0e0087000600020000cd} đấy, bác nói cho mà biết, {TAG:0e006e0005000000}! {TAG:0e0028000100040000cd0000}',
    "003": '{TAG:0e0028002700040000cd0000}Bác thực sự nghĩ vậy sao? {TAG:0e000a0002000000}Ý cháu là, {TAG:0e000a0002000000}được thôi—cháu với bác có thể so tài {TAG:0e0087000600020000cd} nếu bác muốn, {TAG:0e006e0005000000}. {TAG:0e00000004000000}{TAG:0e0028003700040000cd0000}Và này, {TAG:0e000a0002000000}nếu bác có trật khớp hay bong gân gì, {TAG:0e000a0002000000}cháu sẽ vác bác chạy thẳng lên trực thăng cứu hộ luôn nhé!',
    "004": '{TAG:0e0028000900040000cd0000}CÁI GÌ CƠ?! {TAG:0e000a0002000000}Cháu to gan thật đấy, biết chưa hả?! {TAG:0e00000004000000}{TAG:0e000a0009000000}{TAG:0e000a0002000000}{TAG:0e0028000800040000cd0000}Này nhé, {TAG:0e000a0002000000}bác cho cháu biết hồi xưa bác từng là chủ nhiệm câu lạc bộ {TAG:0e00320002000000}{TAG:0e0087000600020000cd} lừng lẫy đấy! {TAG:0e0028000100040000cd0000}',
    "005": '{TAG:0e0028001c00040000cd0000}ÚI CHÀ! {TAG:0e000a0002000000}Khoan đã, đỉnh quá bác ơi! {TAG:0e000a00000002002800}{TAG:0e0028000700040000cd0000}Cháu thậm chí còn không biết môn {TAG:0e0087000600020000cd} lại có cả chủ nhiệm nữa đấy! {TAG:0e0028000e00040003cd0000}{TAG:0e0028000100040003cd0000}{TAG:0e0028000100040000cd0000}',
    "006": '{TAG:0e0028001d00040000cd0000}CÁI GÌ?! {TAG:0e000a00000002005000}{TAG:0e0028000b00040000cd0000}Thôi đi {TAG:0e006e0000000000}{TAG:0e000a0002000000}nhóc à... {TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e006e001f00020000cd} có giỏi giang gớm ghê gì cho cam! {TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000}Đây, để bác cho nhóc thấy! {TAG:0e00000004000000}{TAG:0e0014000300020007cd}{TAG:0e0028000a00040000cd0000}{TAG:0e006e001f00020000cd}! {TAG:0e0014000300020005cd}{TAG:0e000a0002000000}Mười hai hiệp! {TAG:0e000a0002000000}Cháu với bác! {TAG:0e000a0002000000}Nhào vô! {TAG:0e0028000100040000cd0000}',
    "007": '{TAG:0e0028002700040000cd0000}Này, từ từ đã bác, {TAG:0e006e001f00020001cd}! {TAG:0e000a0002000000}Cháu đâu có muốn làm bác {TAG:0e0028000900040000cd0000}bị thương đâu! {TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Bác có tuổi rồi, hãy giữ gìn vinh quang thời xưa đi chứ!',
    "008": '{TAG:0e0028000900040000cd0000}Vinh quang THỜI XƯA á?! {TAG:0e000a0002000000}Bác cho nhóc biết, {TAG:0e000a0002000000}bác từng giành á quân giải lão tướng của cả huyện đấy nhé! {TAG:0e00000004000000}{TAG:0e0028000800040000cd0000}Tên bác lên cả trang nhất báo địa phương đàng hoàng! {TAG:0e000a0002000000}{TAG:0e0028002b00040000cd0000}Nhào vô so tài đi, {TAG:0e000a0002000000}nhóc con!',
    "009": 'B-bác có sao không đấy?! {TAG:0e00000004000000}{TAG:0e0028000800040003cd0000}Bác đừng có hét toáng lên như thế, {TAG:0e000a0002000000}kẻo lại trẹo hông đau lưng bây giờ! {TAG:0e0028000e00040000cd0000}',
    "101": '{TAG:0e0028000200040000cd0000}Bác {TAG:0e006e001f00020001cd} ơi, cháu vừa nghĩ ra một câu nói cực kỳ triết lý luôn nè!',
    "102": '{TAG:0e0028002000040000cd0000}Ồ, bất ngờ chưa kìa! {TAG:0e000a0002000000}Được rồi, thế nhóc nói thử xem câu triết lý cao siêu đó là gì nào?',
    "103": '{TAG:0e0028002500040000cd0000}Bác biết đấy, {TAG:0e000a0002000000}không gian vũ trụ thật rộng lớn khôn cùng. {TAG:0e000a0002000000}Vậy nên cháu nghĩ, {TAG:0e000a0002000000}{TAG:0e0028003100040000cd0000}có thể ở một hành tinh xa xôi nào đó... {TAG:0e00000004000000}{TAG:0e0028002400040000cd0000}cũng có một người giống hệt cháu đang hít đất miệt mài!',
    "104": '{TAG:0e0028003800040000cd0000}Bác cứ tưởng cháu định nói gì... {TAG:0e006e0000000000}{TAG:0e000a0001000000}{TAG:0e0028002700040000cd0000}Thế hóa ra nhóc coi việc có thêm một đứa nghiện gym nữa là điều kỳ diệu của vũ trụ đấy hả?',
    "105": '{TAG:0e0028000900040000cd0000}Chính xác ạ! {TAG:0e000a0002000000}Biết đâu ở vũ trụ song song đó, cháu phiên bản ngoài hành tinh còn tập tạ khỏe hơn cháu bây giờ thì sao!',
    "106": '{TAG:0e0028002900040000cd0000}Nhóc à, {TAG:0e000a0002000000}thay vì tơ tưởng đến vũ trụ xa xôi, sao nhóc không tập trung vào việc hít đất ở đây cho xong hiệp đi? {TAG:0e0028001400040000cd0000}Khà khà khà!',
    "107": '{TAG:0e0028002500040000cd0000}Bác nói cũng phải! Phải luyện tập chăm chỉ hơn nữa để không thua kém người ngoài hành tinh mới được! Cảm ơn bác đã truyền cảm hứng nhé!',
    "108": '{TAG:0e0028000b00040000cd0000}Cái thằng nhóc này... {TAG:0e006e0000000000}{TAG:0e000a0002000000}thôi thì miễn là nhóc thấy vui với việc đó là được rồi.',
    "109": 'Dù bác có tin hay không, {TAG:0e000a00000002002800}{TAG:0e0028000600040000cd0000}cháu tin chắc người ngoài hành tinh cũng thích tập cơ bắp như cháu thôi!',
    "110": '{TAG:0e0028001c00040000cd0000}Hả! {TAG:0e000a0002000000}Không đời nào đâu nhóc ơi. {TAG:0e0028001400040000cd0000}Khà khà khà!',
    "111": '{TAG:0e0028001c00040000cd0000}CÁI GÌ CƠ?! {TAG:0e000a00000002002800}{TAG:0e0028000900040000cd0000}Cháu sẽ chứng minh cho bác thấy! Cháu sẽ tập tạ khỏe đến mức bay thẳng lên vũ trụ luôn!',
    "112": '{TAG:0e0028001e00040000cd0000}{TAG:0e000a0002000000}Thôi thôi xin nhóc! {TAG:0e0028001400040000cd0000}Khà khà khà!',
    "201": '{TAG:0e0028002500040000cd0000}Ôi, bác {TAG:0e006e001f00020001cd} nhìn khỏe mạnh gân guốc quá! Bác có bí quyết tập luyện gì đặc biệt không ạ?',
    "202": '{TAG:0e0028000200040000cd0000}Ồ, bác có tập tành gì đặc biệt đâu... {TAG:0e006e0000000000}{TAG:0e000a00000002002800}{TAG:0e0028002000040000cd0000}Khoan đã nào. {TAG:0e000a0002000000}{TAG:0e00320003000000}{TAG:0e006e0005000000}? {TAG:0e000a0002000000}Bác chưa nghe câu khẩu hiệu đó bao giờ. {TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}Đó có phải là một trong mấy trò thể dục tân thời như yoga hay bóng chày không?',
    "203": '{TAG:0e0028001a00040000cd0000}Dạ? {TAG:0e000a0002000000}Ôi! {TAG:0e000a00000002002800}{TAG:0e0028000500040000cd0000}Không phải ạ. {TAG:0e000a0002000000}{TAG:0e00320003000000}{TAG:0e006e0005000000} không phải là bài tập đâu bác. {TAG:0e00000004000000}{TAG:0e00320003000000}{TAG:0e006e0005000000} chỉ là câu cửa miệng cháu hay thốt lên khi tập luyện thôi {TAG:0e006e0000000000}{TAG:0e000a0002000000}và cả lúc cháu không tập nữa, {TAG:0e006e0005000000}. {TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Lúc nào cháu cũng nói câu {TAG:0e006e0005000000} hết á. {TAG:0e000a0002000000}Nó như phản xạ cơ bắp rồi bác ơi, {TAG:0e006e0005000000}.',
    "204": '{TAG:0e0028000d00040000cd0000}Hừm! {TAG:0e000a0002000000}Một mặt thì có khi nhóc nên đi khám bác sĩ xem sao. {TAG:0e000a0002000000}Nhưng mặt khác thì nghe cũng vui tai phết đấy chứ. {TAG:0e00000004000000}{TAG:0e0028001e00040000cd0000}{TAG:0e000a0002000000}Này, {TAG:0e000a0002000000}nhóc có bực mình không nếu bác vừa hò hét {TAG:0e006e0005000000} vừa tập thể dục?',
    "205": '{TAG:0e0028003400040000cd0000}Nhường bác dùng luôn đấy... {TAG:0e006e0000000000}{TAG:0e000a0002000000}Có khi nghe người khác nói câu đó sẽ khiến cháu bớt buột miệng nói {TAG:0e006e0005000000} hơn cũng nên {TAG:0e006e0000000000}{TAG:0e006e0005000000}. {TAG:0e0028000100040000cd0000}{TAG:0e00000004000000}Nhưng bác phải cẩn thận nhé. {TAG:0e000a0002000000}{TAG:0e00320003000000}{TAG:0e006e0005000000} có khi tự điều khiển cả tâm trí bác luôn đấy, {TAG:0e006e0006000000}{TAG:0e006e0000000000}{TAG:0e0028000100040002cd0000}',
    "206": '{TAG:0e0028002200040000cd0000}Bác nhớ rồi, {TAG:0e006e0005000000}! {TAG:0e000a0002000000}Cảm ơn nhóc nhiều nhé, {TAG:0e006e0005000000}, ủa {TAG:0e006e0000000000}{TAG:0e00320003000000}{TAG:0e006e0006000000}? {TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}{TAG:0e006e0000000000}Tiêu rồi nhóc ơi, {TAG:0e006e0005000000}!',
}

succ = 0
for e in d.get('entries', []):
    lbl = e.get('label')
    if lbl in REWRITES:
        new_dst = REWRITES[lbl]
        orig_tags = get_tags(e.get('dst', ''))
        new_tags = get_tags(new_dst)
        if orig_tags != new_tags:
            print(f"TAG MISMATCH in HA_Conv_KO::{lbl}!")
            print(f"  Old: {orig_tags}")
            print(f"  New: {new_tags}")
        else:
            e['dst'] = new_dst
            succ += 1

with open(fp, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=2)

print(f"HA_Conv_KO: {succ}/{len(REWRITES)} entries updated successfully!")
