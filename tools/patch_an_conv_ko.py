import json
import re

TAG_REGEX = re.compile(r'\{TAG:[0-9a-fA-F]+\}')
def get_tags(text):
    return TAG_REGEX.findall(text)

fp = '/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/translated/TalkNNpc_USen/G4_An/Conv/AN_Conv_KO.msbt.json'
with open(fp, 'r', encoding='utf-8') as f:
    d = json.load(f)

# Lines spoken by KO in AN_Conv_KO: 002, 004, 006, 012, 014, 016, 022, 024, 026, 030, 032, 034, 035, 102, 104, 106, 108
REWRITES = {
    "006": '{TAG:0e0028001400040000cd0000}Khà khà khà! {TAG:0e000a0002000000}Thế mới thâm thúy chứ! {TAG:0e000a0002000000}Vả lại trò đó chẳng bao giờ hiệu quả đâu. {TAG:0e000a0002000000}Bác đây cùng lắm chỉ hơi rùng rợn tí thôi! {TAG:0e00000004000000}{TAG:0e0028000500040000cd0000}Mà nhóc xem ai đang nói kìa! {TAG:0e000a0002000000}Ánh mắt trợn trừng của nhóc có khi dọa cho cá hồi rụng sạch cả vảy ấy chứ. {TAG:0e000a00000002002800}{TAG:0e0028001400040000cd0000}Khà khà khà! {TAG:0e0028000100040000cd0000}',
    "016": '{TAG:0e0028001400040000cd0000}Ôi trời đất ơi, {TAG:0e000a0002000000}buồn cười chết đi được! {TAG:0e000a0002000000}Khà khà khà! {TAG:0e000a00000002002800}{TAG:0e0014000200020008cd}{TAG:0e0028000700040000cd0000}Cái tính khí đó, bác nói cho mà biết! {TAG:0e000a0002000000}Bây giờ hiếm có đứa nào giữ được khí chất ngút trời như nhóc lắm đấy. {TAG:0e0028000100040000cd0000}',
    "030": '{TAG:0e0028001400040000cd0000}KHÀ KHÀ KHÀ! {TAG:0e000a0002000000}Điên rồ thật đấy! {TAG:0e000a00000002002800}{TAG:0e0028002700040000cd0000}Chỉ nghe cái tiếng gào khóc gắt gỏng như mèo hen của nhóc thôi {TAG:0e000a0002000000}mà bác sắp gặp ác mộng giữa ban ngày rồi đây này! {TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Chà {TAG:0e006e0000000000}{TAG:0e000a0002000000}Cũng phải có bản lĩnh lắm mới dám đấu khẩu tay đôi với một lão già khó tính càu nhàu như bác đấy nhé. {TAG:0e000a0002000000}Vui ra phết! {TAG:0e000a00000002002800}{TAG:0e0028001400040000cd0000}Khà khà khà! {TAG:0e0028000100040000cd0000}',
    "035": '{TAG:0e0028001c00040000cd0000}Úi chà! {TAG:0e000a0002000000}Hôm nay bác chịu thua nhóc rồi! {TAG:0e000a0002000000}Nhóc thắng! {TAG:0e000a0002000000}{TAG:0e0028001400040000cd0000}BWA HA HA! {TAG:0e000a0002000000}Được một mẻ cười đau cả ruột! {TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Cơ mà {TAG:0e006e0000000000}{TAG:0e000a0002000000}rốt cuộc đứa nhóc đang khóc nhè kia đã nghe thấy điều gì mà lại phát hoảng lên như thế nhỉ... {TAG:0e006e0000000000}{TAG:0e0028000100040000cd0000}',
    "102": '{TAG:0e0028000900040000cd0000}Cái gì cơ? {TAG:0e000a0002000000}Bác hoàn toàn ổn! {TAG:0e000a0002000000}Sao lúc nào mọi người cũng nghĩ là bác không bắt kịp mấy món đồ công nghệ tân thời này thế hả? {TAG:0e000a0002000000}Hừm! {TAG:0e0028000100040000cd0000}',
    "108": '{TAG:0e0028001c00040000cd0000}{TAG:0e000a0002000000}Tin tức á?!{TAG:0e000a00000002002800} Lạy trời,{TAG:0e000a0002000000} việc quái gì bác phải tự làm khổ mình như thế?{TAG:0e00000004000000}{TAG:0e0028000800040000cd0000}Còn bạn bè á?{TAG:0e000a0002000000} Bác chẳng cần giao du với những kẻ mà bác không buồn nói chuyện nữa.{TAG:0e000a0002000000} Bác bỏ lại họ sau lưng là có lý do cả đấy!{TAG:0e0028000100040000cd0000}',
}

succ = 0
for e in d.get('entries', []):
    lbl = e.get('label')
    if lbl in REWRITES:
        orig = e.get('dst', '')
        new_dst = REWRITES[lbl]
        orig_tags = get_tags(orig)
        new_tags = get_tags(new_dst)
        if orig_tags != new_tags:
            print(f"Tag mismatch in {lbl}: {orig_tags} vs {new_tags}")
        else:
            e['dst'] = new_dst
            succ += 1

with open(fp, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=2)

print(f"AN_Conv_KO: {succ}/{len(REWRITES)} lines updated perfectly!")
