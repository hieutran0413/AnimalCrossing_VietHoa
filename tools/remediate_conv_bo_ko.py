#!/usr/bin/env python3
import json
import re
import os

TAG_REGEX = re.compile(r'\{TAG:[0-9a-fA-F]+\}')
def get_tags(text):
    return TAG_REGEX.findall(text)

fp = '/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/translated/TalkNNpc_USen/B1_Bo/Conv/BO_Conv_KO.msbt.json'
with open(fp, 'r', encoding='utf-8') as f:
    d = json.load(f)

REWRITES = {
    "001": '{TAG:0e0028002200040000cd0000}Này, {TAG:0e006e0004000000}?\nCậu có thấy bác {TAG:0e006e001f00020001cd}\n{TAG:0e0028003b00040000cd0000}trông thật ngầu và chững chạc không? {TAG:0e0028001a00040003cd0000}{TAG:0e0028000100040003cd0000}',
    "002": 'Tự dưng lại khen ngợi bác ngọt xớt thế hả nhóc {TAG:0e000a00000002002800}{TAG:0e0028000000040000cd0000}{TAG:0e006e001f00020000cd}? {TAG:0e0028003a00040000cd0000}Bác không có thức ăn nào cho cháu đâu đấy nhé. {TAG:0e0028000100040000cd0000}',
    "003": 'Cháu nói thật lòng mà! {TAG:0e0028002100040000cd0000}Bác vừa cứng cỏi lại vừa thông minh nữa! Bác là đỉnh nhất trần đời luôn! {TAG:0e0028000000040000cd0000}',
    "004": '{TAG:0e0028000700040000cd0000}Khà khà khà! {TAG:0e0028000600040000cd0000}Nghe có vẻ như cuối cùng lão già này\ncũng nhận được sự nể trọng ở đây rồi đấy! {TAG:0e00000004000000}{TAG:0e0014000200020006cd}{TAG:0e0014000300020008cd}{TAG:0e0028003900040000cd0000}Này! {TAG:0e00320003000000}{TAG:0e006e0003000000}! {TAG:0e000a00000002002800}{TAG:0e0028000000040000cd0000}Cháu không có lời nào {TAG:0e0028003b00040000cd0000}khen ngợi\nbác nữa sao?',
    "004_a": 'Bác trông bảnh lắm ạ!',
    "004_b": 'Bác cứng đầu quá chừng!',
    "004_c": 'Bác trông đáng sợ quá ạ!',
    "005": '{TAG:0e0028001b00040000cd0000}{TAG:0e0028000200040002cd0000}Ch—cháu nghĩ vậy thật sao? Khen ngợi dồn dập thế này\nlàm cùi chỏ lão già này ngứa ngáy hết cả lên rồi! {TAG:0e00000004000000}{TAG:0e0014000200020007cd}{TAG:0e0028000000040000cd0000}Chuyện quái gì tiếp theo đây, heo biết bay chắc?!\n {TAG:0e0028001400040000cd0000}Khà khà khà, {TAG:0e006e0006000000}! {TAG:0e000a00000002002800}{TAG:0e0028000200040000cd0000}',
    "006": '{TAG:0e0028001c00040000cd0000}Đ-được rồi... {TAG:0e006e0000000000}Cháu đang cố khen ngợi\nbác đấy hả? Cháu khen trật lất rồi\nnhóc ơi, {TAG:0e006e0005000000}{TAG:0e006e0000000000}',
    "007": '{TAG:0e0014000200020007cd}{TAG:0e0028000e00040000cd0000}Khỉ thật... {TAG:0e006e0000000000}{TAG:0e000a00000002002800}Chẳng lẽ mặt lão già này trông\nđáng sợ đến thế sao?',
    "101": 'Bác {TAG:0e006e001f00020001cd} ơi? Có thật là bác\nhát hay lắm không ạ? {TAG:0e000a0002000000}{TAG:0e0028003b00040000cd0000}Cháu muốn nghe bác hát quá!',
    "102": 'Bác chịu thôi nhóc à {TAG:0e006e0000000000}{TAG:0e000a00000002002800}Bác chỉ thuộc đúng một bài tủ\nvà bài đó rất đặc biệt với bác. {TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Bác đâu thể cứ tiện đâu là {TAG:0e0028002700040000cd0000}nghêu ngao hát đó được\n {TAG:0e000a0001000000}bất cứ lúc nào, cháu hiểu không?',
    "103": '{TAG:0e0028002900040000cd0000}Cậu có biết bài hát cao bồi ngày xưa đó không,\n"Bữa Tiệc Cao Bồi" ấy? {TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Tớ nghe đồn bác {TAG:0e006e001f00020001cd} hát bài đó cừ\ndã man luôn. {TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0028003900040000cd0000}Cậu giúp tớ thuyết phục bác ấy hát\nngay bây giờ đi, {TAG:0e0028002300040000cd0000}{TAG:0e006e0004000000}?',
    "104": '{TAG:0e0028003200040000cd0000}Ôi dào, không cần phải tâng bốc phết bơ lên bánh của lão già này đâu,\nnhóc. Bác cũng chẳng muốn khoe khoang đâu, nhưng mà\nđúng là bác hát bài đó cừ thật.',
    "105": '{TAG:0e0028001300040000cd0000}Bơ á? {TAG:0e000a0004000000}Bánh nướng á? {TAG:0e000a0004000000}Cháu đâu biết là bác có bánh nướng đâu. {TAG:0e00000004000000}{TAG:0e0028003b00040000cd0000}Cháu muốn ăn bánh nướng cơ.\nBác cho cháu một cái bánh nướng đi! {TAG:0e0028001a00040003cd0000}{TAG:0e0028000100040003cd0000}{TAG:0e0028000100040002cd0000}',
    "106": '{TAG:0e0028001300040000cd0000}Bánh nướng cái nỗi gì? Cháu đang lảm nhảm cái quái gì thế—\n {TAG:0e0014000200020008cd}Bác cháu mình đang nói về BÀI HÁT cơ mà,\n {TAG:0e0014000200020007cd}sao tự dưng cháu lại quay sang đòi bánh nướng hả?! {TAG:0e0028000100040003cd0000}{TAG:0e0028000100040002cd0000}',
    "107": '{TAG:0e0028000b00040000cd0000}Bác không có bánh nướng thật ạ? {TAG:0e000a0004000000}{TAG:0e0028001000040000cd0000}{TAG:0e0028001f00040003cd0000}Cháu thấy bối rối quaaaá!',
    "201": '{TAG:0e0028003b00040000cd0000}Bác nghĩ món nào ngọt ngào hơn hả bác,\n {TAG:0e006e001f00020001cd}? {TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}{TAG:0e00320003000000}{TAG:0e0087000700020000cd} hay là {TAG:0e006e0000000000}ừm {TAG:0e006e0000000000}ờ {TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028001e00040000cd0000}{TAG:0e0087000700020001cd}, {TAG:0e006e0006000000}?',
    "202": '{TAG:0e0028000d00040000cd0000}Hừm... {TAG:0e006e0000000000}{TAG:0e000a00000002002800}{TAG:0e0028002700040000cd0000}Bác không hảo đồ ngọt. {TAG:0e000a0002000000}Ăn ngọt chỉ tổ hỏng răng thôi! {TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Nhưng cái câu "{TAG:0e006e0005000000}" cháu vừa\nbuột miệng nói ban nãy—{TAG:0e0028003600040000cd0000}nghe cũng hay phết đấy. {TAG:0e0028002000040002cd0000}{TAG:0e0028000100040002cd0000}',
    "203": 'Dạ? Ý bác là "{TAG:0e006e0005000000}" ạ? {TAG:0e000a00000002003c00}{TAG:0e0028001c00040000cd0000}Bác cũng có thứ mình thích cơ à?!',
    "204": '{TAG:0e0028002000040000cd0000}Dĩ nhiên là bác có thứ mình thích rồi! Ví dụ nhé: {TAG:0e0028000800040000cd0000}{TAG:0e000a0002000000}bác thích việc KHÔNG THÍCH bất cứ thứ gì! {TAG:0e000a0003000000}Bác cực kỳ thích thế đấy! {TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Cơ mà, bác mượn dùng ké câu khẩu hiệu đó của cháu thì chắc cháu không phiền chứ hả?',
    "205": '{TAG:0e0028000300040000cd0000}Chuẩn luôn ạ! Bác cứ tự nhiên dùng bao nhiêu tùy thích nhé!',
    "206": '{TAG:0e0028001b00040000cd0000}Cảm ơn nhóc con nhé! {TAG:0e000a00000002002800}{TAG:0e0028001400040000cd0000}Thỉnh thoảng cũng phải đổi gió một tí mới vui chứ, {TAG:0e006e0006000000}!',
}

succ = 0
for e in d.get('entries', []):
    lbl = e.get('label')
    if lbl in REWRITES:
        new_dst = REWRITES[lbl]
        orig_tags = get_tags(e.get('dst', ''))
        new_tags = get_tags(new_dst)
        if orig_tags != new_tags:
            print(f"TAG MISMATCH in BO_Conv_KO::{lbl}!")
            print(f"  Old: {orig_tags}")
            print(f"  New: {new_tags}")
        else:
            e['dst'] = new_dst
            succ += 1

with open(fp, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=2)

print(f"BO_Conv_KO: {succ}/{len(REWRITES)} entries updated successfully!")
