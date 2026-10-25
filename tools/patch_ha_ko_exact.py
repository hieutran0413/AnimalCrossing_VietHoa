import json
import re

TAG_REGEX = re.compile(r'\{TAG:[0-9a-fA-F]+\}')
def get_tags(text):
    return TAG_REGEX.findall(text)

fp = '/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/translated/TalkNNpc_USen/B2_Ha/Conv/HA_Conv_KO.msbt.json'
with open(fp, 'r', encoding='utf-8') as f:
    d = json.load(f)

for e in d.get('entries', []):
    lbl = e.get('label')
    dst = e.get('dst', '')
    orig_tags = get_tags(dst)
    new_dst = dst
    
    if lbl == '007':
        new_dst = '{TAG:0e0028002700040000cd0000}Này, từ từ đã bác, {TAG:0e006e001f00020001cd}. {TAG:0e000a0002000000}Bác đâu muốn làm mình gắng sức quá mức đâu, {TAG:0e006e0005000000}. {TAG:0e0028000c00040003cd0000}{TAG:0e0028000100040003cd0000}{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Để cháu bảo này, {TAG:0e006e0000000000}{TAG:0e000a0002000000}để cháu lên một giáo án tập luyện riêng cho bác nhé. {TAG:0e000a00000002002800}{TAG:0e0028000700040000cd0000}Cháu sẽ giúp bác lấy lại phong độ đỉnh cao thời xưa!'
    elif lbl == '008':
        new_dst = '{TAG:0e0028000900040000cd0000}Vinh quang THỜI XƯA á?! {TAG:0e000a0002000000}{TAG:0e000a0009000000}{TAG:0e000a0002000000}Bác việc gì phải... {TAG:0e006e0000000000}{TAG:0e000a00000002002800}Bác đây đang ở thời kỳ đỉnh cao ngay giây phút này đây này {TAG:0e0028001000040000cd0000}—ÁI DÀ!\nÔi! Ôi! Ôi! {TAG:0e000a0002000000}{TAG:0e0028003b00040002cd0000}{TAG:0e0028003b00040001cd0000}{TAG:0e00000004000000}{TAG:0e0028000b00040002cd0000}{TAG:0e0028000e00040000cd0000}{TAG:0e000a00000002002800}Khỉ thật, {TAG:0e000a0002000000}cái khớp gối dở chứng lại đau nhói lên rồi {TAG:0e006e0000000000}{TAG:0e0028000100040000cd0000}{TAG:0e0028000100040002cd0000}'
    elif lbl == '009':
        new_dst = 'B-bác có sao không đấy?! {TAG:0e00000004000000}{TAG:0e0028000800040003cd0000}{TAG:0e0028002900040000cd0000}Được rồi bác ơi, {TAG:0e006e0005000000}, {TAG:0e000a0002000000}việc đầu tiên cần làm bây giờ là để cháu lấy cho bác một miếng gạc lạnh và một ly protein lắc. {TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Sau đó, {TAG:0e000a0002000000}cháu sẽ giúp bác xoa bóp cái khớp gối nhé. {TAG:0e000a00000002002800}{TAG:0e0028000700040000cd0000}Cháu sẽ chăm sóc cho bác mau bình phục, {TAG:0e000a0002000000}bác sẽ thấy ngay thôi! {TAG:0e0028001200040003cd0000}{TAG:0e0028000100040003cd0000}'
    elif lbl == '101':
        new_dst = '{TAG:0e0028000200040000cd0000}Bác {TAG:0e006e001f00020001cd} ơi, {TAG:0e006e0000000000}{TAG:0e000a0002000000}cháu vừa nghĩ ra một câu nói cực kỳ triết lý luôn này! {TAG:0e000a00000002002800}{TAG:0e0028002600040000cd0000}Bác có muốn nghe thử không? {TAG:0e0028000100040000cd0000}'
    elif lbl == '102':
        new_dst = '{TAG:0e0028002000040000cd0000}Ồ, bất ngờ chưa kìa! {TAG:0e000a00000002002800}{TAG:0e0028000d00040000cd0000}Được rồi nhóc {TAG:0e006e0005000000}, {TAG:0e006e0000000000}{TAG:0e000a0002000000}nói thử xem câu triết lý cao siêu đó là gì nào? {TAG:0e006e0000000000}'
    elif lbl == '103':
        new_dst = '{TAG:0e0028002500040000cd0000}Bác biết đấy, {TAG:0e000a0002000000}không gian vũ trụ thật rộng lớn khôn cùng. {TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Vậy nên cháu nghĩ, {TAG:0e000a0002000000}có thể ở một hành tinh xa xôi nào đó... {TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}cũng có một người giống hệt cháu {TAG:0e000a0001000000}{TAG:0e000a00000002001e00}đang hít đất miệt mài! {TAG:0e0028000400040000cd0000}{TAG:0e0028000100040003cd0000}'
    elif lbl == '104':
        new_dst = '{TAG:0e0028003800040000cd0000}Bác cứ tưởng cháu định nói gì... {TAG:0e006e0000000000}{TAG:0e000a0001000000}{TAG:0e0028001a00040003cd0000}{TAG:0e0028000100040003cd0000}{TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}Thế hóa ra nhóc {TAG:0e000a0001000000}coi việc có thêm một đứa nghiện gym {TAG:0e000a0001000000}{TAG:0e000a00000002001e00}là điều kỳ diệu của vũ trụ đấy hả? {TAG:0e0028002700040000cd0000}{TAG:0e0028000100040000cd0000}{TAG:0e0028000100040003cd0000}'
    elif lbl == '105':
        new_dst = '{TAG:0e0028000900040000cd0000}Chính xác ạ! {TAG:0e000a0002000000}{TAG:0e0028003800040002cd0000}Biết đâu ở vũ trụ song song đó, {TAG:0e000a0002000000}{TAG:0e0028000e00040000cd0000}phiên bản người ngoài hành tinh của cháu {TAG:0e006e0006000000}{TAG:0e006e0000000000}{TAG:0e0028000100040002cd0000}{TAG:0e0028000100040003cd0000}{TAG:0e00000004000000}{TAG:0e0028001e00040000cd0000}còn hít đất khỏe hơn cháu bây giờ thì sao! {TAG:0e000a0002000000}Cháu với cậu ấy sẽ cùng nhau luyện tập! {TAG:0e000a0002000000}Bác có muốn tham gia đội không? {TAG:0e000a0002000000}{TAG:0e0028003300040000cd0000}Bọn cháu sẽ lập thành {TAG:0e000a0002000000}đội siêu thể thao đỉnh cao {TAG:0e000a0001000000}luôn đấy bác ơi! {TAG:0e0028001b00040002cd0000}{TAG:0e0028000100040002cd0000}{TAG:0e0028000100040003cd0000}'
    elif lbl == '106':
        new_dst = '{TAG:0e0028002900040000cd0000}Nhóc à, {TAG:0e000a0002000000}thay vì tơ tưởng đến vũ trụ xa xôi, {TAG:0e000a00000002002800}{TAG:0e0028002700040000cd0000}sao nhóc không tập trung vào việc hít đất ở đây cho xong hiệp đi? {TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Chứ đứng đấy mà mơ mộng hão huyền {TAG:0e000a0002000000}thì cơ bắp nó có tự to lên đâu, {TAG:0e000a0002000000}nhóc hiểu chưa? {TAG:0e000a0002000000}{TAG:0e000a0002000000}Khà khà khà! {TAG:0e006e0000000000}{TAG:0e000a0002000000}'
    elif lbl == '107':
        new_dst = '{TAG:0e0028002500040000cd0000}Bác nói cũng phải! {TAG:0e000a00000002002800}{TAG:0e0028003500040000cd0000}Phải luyện tập chăm chỉ hơn nữa để không thua kém người ngoài hành tinh mới được, {TAG:0e006e0005000000}!'
    elif lbl == '108':
        new_dst = '{TAG:0e0028000b00040000cd0000}Cái thằng nhóc này... {TAG:0e006e0000000000}{TAG:0e006e0000000000}thôi thì {TAG:0e000a0002000000}miễn là nhóc thấy vui {TAG:0e006e0000000000}{TAG:0e000a0002000000}với mấy bài tập đó là được rồi, {TAG:0e006e0006000000}. {TAG:0e000a0002000000}{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Cứ giữ vững ngọn lửa nhiệt huyết ấy nhé, {TAG:0e000a00000002002800}{TAG:0e0028002900040000cd0000}bác già rồi {TAG:0e000a0001000000}nhìn cũng thấy mừng lây! {TAG:0e0028001b00040002cd0000}'
    elif lbl == '109':
        new_dst = 'Dù bác có tin hay không, {TAG:0e000a00000002002800}{TAG:0e0028000700040000cd0000}cháu tin chắc người ngoài hành tinh cũng thích tập môn {TAG:0e0087000600020000cd} như cháu thôi!'
    elif lbl == '110':
        new_dst = '{TAG:0e0028001c00040000cd0000}Hả! {TAG:0e000a0002000000}Không đời nào đâu nhóc ơi! Bác đây {TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000}còn từng tập luyện cật lực môn {TAG:0e0087000600020000cd} suốt bao nhiêu năm trời đây này! {TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Ồ, {TAG:0e000a0002000000}chưa kể còn có môn {TAG:0e0087000600020001cd} {TAG:0e000a0002000000}và {TAG:0e0087000600020002cd} {TAG:0e006e0000000000}{TAG:0e000a0002000000}rồi cả môn {TAG:0e0087000600020003cd} nữa chứ. {TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Nhưng bác chưa từng thấy sinh vật ngoài hành tinh nào tập gym cả! {TAG:0e000a00000002003c00}{TAG:0e0028001b00040000cd0000}{TAG:0e000a0002000000}Này, {TAG:0e000a0002000000}nhóc có muốn nghe lời khuyên của người già không?'
    elif lbl == '111':
        new_dst = '{TAG:0e0028001c00040000cd0000}CÁI GÌ CƠ? {TAG:0e000a00000002002800}KHÔNG ĐỜI NÀO! {TAG:0e000a0002000000}{TAG:0e000a0009000000}{TAG:0e0028002700040000cd0000}Bác già rồi, sức lực {TAG:0e000a0001000000}VÀ {TAG:0e000a0001000000}mật độ xương đâu còn đủ để quậy như nhóc nữa! {TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}Này nhóc, {TAG:0e000a0002000000}nhóc có phiền nếu bác cho nhóc một lời khuyên chân thành không, {TAG:0e006e0005000000}? {TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Chậm lại một chút và suy nghĩ thấu đáo đi. {TAG:0e000a0002000000}Rèn luyện cái đầu cho sáng dạ song song với việc rèn luyện cơ bắp ấy!'
    elif lbl == '112':
        new_dst = '{TAG:0e0028001e00040000cd0000}{TAG:0e000a0002000000}ÚI CHÀ! {TAG:0e000a0002000000}Cháu chưa bao giờ nghĩ tới điều đó! {TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Cháu có thể trở thành vận động viên môn {TAG:0e0087000600020000cd} đầu tiên vừa có cơ bắp khủng vừa có trí tuệ siêu phàm, {TAG:0e006e0005000000}! {TAG:0e000a0002000000}Ý tưởng đó đỉnh thật sự bác ơi!'
    elif lbl == '201':
        new_dst = '{TAG:0e0028002500040000cd0000}Ôi, bác {TAG:0e006e001f00020001cd} nhìn khỏe khoắn quá! {TAG:0e000a0002000000}Bác có cơ bắp săn chắc tuyệt vời ghê. {TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Bí quyết tập luyện của bác là gì thế ạ? {TAG:0e000a00000002002800}Có phải bác cứ hò hét đập tạ ầm ầm {TAG:0e0028000a00040000cd0000}{TAG:0e000a0002000000}"{TAG:0e006e0005000000}, {TAG:0e000a0002000000}{TAG:0e006e0005000000}, {TAG:0e000a0002000000}{TAG:0e006e0005000000}" suốt không ạ?! {TAG:0e0028000000040000cd0000}'

    if new_dst != dst:
        mod_tags = get_tags(new_dst)
        if orig_tags != mod_tags:
            print(f"Tag mismatch in {lbl}: orig={len(orig_tags)} vs new={len(mod_tags)}")
            print(f"  Orig: {orig_tags}")
            print(f"  New:  {mod_tags}")
        else:
            e['dst'] = new_dst
            print(f"Patched {lbl} perfectly!")

with open(fp, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
print("Saved patched HA_Conv_KO!")
