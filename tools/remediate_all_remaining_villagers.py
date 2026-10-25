import json
import os
import re

tag_regex = re.compile(r'\{TAG:[0-9a-fA-F]+\}')

with open('tools/final_151_nnpc_items.json', 'r', encoding='utf-8') as f:
    items = json.load(f)

print(f"Total remaining items to process: {len(items)}")

def get_raw_src(frel, lbl):
    rpath = os.path.join('raw', frel)
    if not os.path.exists(rpath):
        return None
    with open(rpath, 'r', encoding='utf-8') as rf:
        d = json.load(rf)
    for e in d['entries']:
        if e['label'] == lbl:
            return e['src']
    return None

# Load or define custom translations for all 147 items
# We can load the exact raw source and replace the english sentences while keeping exact tags.
manual_dict = {
    # B4_Zk (Smug)
    ("TalkNNpc_USen/B4_Zk/Free/ZK_FreeF_NewYear.msbt.json", "005"):
        "{TAG:0e0028000800040000cd0000}Có lần tôi từng bỏ tiền ra đi xem bói{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028002700040000cd0000}và lão thầy bói phán rằng\ntôi sẽ chẳng bao giờ thành vũ công nổi tiếng được.\n{TAG:0e0028001800040000cd0000}Sáng mắt ra chưa, Carl Thông Thái!{TAG:0e000a0004000000}\n{TAG:0e0028001700040000cd0000}SÁNG.{TAG:0e000a0004000000} {TAG:0e0028001800040000cd0000}MẮT. {TAG:0e000a0004000000}{TAG:0e0028000700040000cd0000}CHƯA!",

    ("TalkNNpc_USen/B4_Zk/GEvent/ZK_GEvent_BirthdayP.msbt.json", "002"):
        "{TAG:0e0028003700040000cd0000}Có thể hôm nay cậu nghe câu này\nphát chán rồi, nhưng mà{TAG:0e006e0000000000}{TAG:0e000a0002000000} {TAG:0e0028000700040000cd0000}Chúc mừng sinh nhật nhé!",

    ("TalkNNpc_USen/B4_Zk/GEvent/ZK_GEvent_BirthdayP.msbt.json", "016"):
        "{TAG:0e0028003700040000cd0000}Có thể hôm nay cậu nghe câu này\nphát chán rồi, nhưng mà{TAG:0e006e0000000000}{TAG:0e000a0002000000} {TAG:0e0028000700040000cd0000}Chúc mừng sinh nhật nhé!",

    ("TalkNNpc_USen/B4_Zk/Quest/ZK_Quest_VisitN_Home.msbt.json", "006"):
        "{TAG:0e0028002200040000cd0000}Chào buổi tối! {TAG:0e000a0002000000}Tôi đợi cậu mãi đấy,\n{TAG:0e006e0003000000}.{TAG:0e00000004000000}{TAG:0e0028000500040000cd0000}Đi thong thả quá cơ đấy, nhỉ?{TAG:0e000a0002000000}\nTôi vừa suýt nữa thì từ bỏ ý định rồi\ndành cả đêm nay để {TAG:0e0087000800020000cd} đấy.",

    ("TalkNNpc_USen/B4_Zk/React/ZK_React_First_Acquaintance.msbt.json", "324"):
        "{TAG:0e0028002b00040000cd0000}{TAG:0e006e0000000000}Chào cậu, {TAG:0e006e0003000000}!{TAG:0e000a00000002002800}\nBất ngờ khi gặp tôi ở đây phải không nào?{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Đợt trước tôi đang nghỉ tại {TAG:0e000000030002000100}khu cắm trại{TAG:0e00000003000200ffff} này\nthì có người chiêu mộ tôi về sống\ntrên đảo {TAG:0e006e0009000000} dài hạn luôn.\n{TAG:0e0028003500040000cd0000}Tôi đồ rằng người đó là chuyên gia săn lùng tài năng hay gì đó tương tự, {TAG:0e006e0005000000}.{TAG:0e00000004000000}Việc chuyển nhà diễn ra êm đẹp, {TAG:0e0028000c00040000cd0000}chỉ có điều không hiểu sao tôi lại bị nhiễm lạnh trên đường đi{TAG:0e006e0000000000}đến{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e000a0002000000}{TAG:0e0028002c00040000cd0000}{TAG:0e000a000a000000}{TAG:0e000000020002009600}HẮT-XÌ!{TAG:0e000000020002006400}{TAG:0e000a00000002001e00}{TAG:0e00000004000000}{TAG:0e000a0009000000}{TAG:0e0028000b00040000cd0000}Cậu có phiền nếu tụi mình nói chuyện tiếp sau không?{TAG:0e000a0002000000}{TAG:0e0028003100040000cd0000} Mắt mũi tôi bắt đầu hoa hết cả lên rồi.{TAG:0e000a0002000000} Không ổn chút nào{TAG:0e006e0000000000}",

    # G3_Ot (Snooty)
    ("TalkNNpc_USen/G3_Ot/Free/OT_FreeE_MayDay.msbt.json", "001"):
        "{TAG:0e0028001d00040000cd0000}Trời đất! {TAG:0e000a0002000000}Sự kiện Ngày Quốc tế Lao Động (May Day)! {TAG:0e000a0001000000}Sắp tới rồi đấy!{TAG:0e00000004000000}{TAG:0e0028001300040000cd0000}Tôi nhất định phải đến sân bay {TAG:0e000000030002000100}{TAG:0e00000003000200ffff} và\nnhận ngay {TAG:0e000000030002000100}Tấm Vé May Day{TAG:0e00000003000200ffff} của mình\nngay khi sự kiện bắt đầu!{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}Cậu cũng phải lấy một vé đấy nhé, cưng à!{TAG:0e000a00000002001e00} {TAG:0e0028001200040000cd0000}Không thể tham gia sự kiện nếu thiếu vé đâu, {TAG:0e006e0006000000}.",

    ("TalkNNpc_USen/G3_Ot/GEvent/OT_GEvent_Harvest.msbt.json", "007_02"):
        "{TAG:0e0028000400040000cd0000}Mmm{TAG:0e006e0000000000} {TAG:0e000a0003000000}Món {TAG:0e008c001900020001cd} này có\nkết cấu hương vị độc đáo làm sao! {TAG:0e000a0003000000}{TAG:0e0028000d00040000cd0000}Chắc hẳn là nhờ\n{TAG:0e008c001a0002000000} phát huy công dụng rồi{TAG:0e006e0000000000}\n{TAG:0e0028001b00040000cd0000}À dĩ nhiên rồi, chính cậu đã mang tới\nnguyên liệu tuyệt vời đó mà. {TAG:0e000a0003000000}{TAG:0e0028000700040000cd0000}Làm tốt lắm,\nnhư mọi khi, {TAG:0e006e0006000000}!",

    ("TalkNNpc_USen/G3_Ot/GEvent/OT_GEvent_Harvest.msbt.json", "008_02"):
        "{TAG:0e0028000400040000cd0000}Mmm{TAG:0e006e0000000000} {TAG:0e000a0003000000}Món {TAG:0e008c001900020001cd} này có\nkết cấu hương vị độc đáo làm sao! {TAG:0e000a0003000000}{TAG:0e0028000d00040000cd0000}Chắc hẳn là nhờ\n{TAG:0e000000030002000100}nghêu manila{TAG:0e00000003000200ffff} phát huy công dụng rồi{TAG:0e006e0000000000}\n{TAG:0e0028001b00040000cd0000}À dĩ nhiên rồi, chính cậu đã mang tới\nnguyên liệu tuyệt vời đó mà. {TAG:0e000a0003000000}{TAG:0e0028000700040000cd0000}Làm tốt lắm,\nnhư mọi khi, {TAG:0e006e0006000000}!",

    ("TalkNNpc_USen/G3_Ot/Quest/OT_Quest_VisitP_Home.msbt.json", "013"):
        "{TAG:0e0028000200040000cd0000}Chào buổi tối!{TAG:0e000a0003000000} {TAG:0e0028003400040000cd0000}Rất xin lỗi vì đã để bạn phải chờ.\nTôi bận rộn quá nên chẳng để ý\nthời gian trôi nhanh như thế.",

    ("TalkNNpc_USen/G3_Ot/Quest/OT_Quest_LostProperty_Begin.msbt.json", "106"):
        "{TAG:0e0028003800040000cd0000}Đúng là như vậy đấy. {TAG:0e000a00000002002800}{TAG:0e0028000c00040000cd0000}Ừm, tôi rất\nhy vọng nó sẽ sớm được tìm thấy,\ndù là AI nhặt được đi chăng nữa{TAG:0e006e0000000000}",

    ("TalkNNpc_USen/G3_Ot/Spot/OT_Spot_Gstore.msbt.json", "301"):
        "{TAG:0e000000030002000100}{TAG:0e0028002200040000cd0000}Tiệm Nook's Cranny {TAG:0e00000003000200ffff}vừa được tân trang lại đấy,\ncậu biết không.{TAG:0e000a0002000000}{TAG:0e0028000400040000cd0000} Tôi không ngờ nó lại\nrộng rãi đến thế luôn!\n{TAG:0e0028001500040000cd0000}Lại còn bao nhiêu là đồ đạc tuyệt vời\nđể mua sắm nữa chứ!{TAG:0e00000004000000}Chỉ có duy nhất một vấn đề thôi{TAG:0e006e0000000000} {TAG:0e0028001300040000cd0000}Mấy đồng tiền chuông Bell\ncứ thi nhau bay khỏi ví tôi nhanh hơn bao giờ hết, {TAG:0e006e0005000000}!",

    # G4_An (Sisterly)
    ("TalkNNpc_USen/G4_An/Approach/AN_ApproachC_Sell.msbt.json", "406"):
        "{TAG:0e0028000500040000cd0000}Trời ạ, nhóc dai như đỉa vậy!",

    ("TalkNNpc_USen/G4_An/Approach/AN_ApproachA_Emoticons.msbt.json", "002"):
        "{TAG:0e0028001c00040000cd0000}Ủa? {TAG:0e000a0002000000}Khoan đã, chị đang tự nói với mình chứ có phải\nnhóc đâu? {TAG:0e000a00000002002800}{TAG:0e0028003700040000cd0000}Trời ạ, chị lại thế nữa rồi.{TAG:0e000a0002000000}\nĐừng để bụng nhé, {TAG:0e006e0006000000}!",

    ("TalkNNpc_USen/G4_An/Quest/AN_Quest_Delivery_After.msbt.json", "514"):
        "{TAG:0e0028001c00040000cd0000}Khoan đã, {TAG:0e000a0002000000}nhóc mở ra rồi đấy hả?! {TAG:0e000a0002000000}{TAG:0e0028000b00040000cd0000}Cái gì xui khiến nhóc\nlàm vậy hả, {TAG:0e006e0005000000}?!{TAG:0e000a0002000000} Nhóc\ntưởng là quà cho nhóc hay sao?{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Thôi được rồi. {TAG:0e000a0002000000}Chị vẫn còn ít giấy bọc\nthừa{TAG:0e006e0000000000}{TAG:0e000a0002000000}Chị sẽ bọc lại rồi tự tay mang sang\nđưa cho {TAG:0e003200110016000f0000cd0600680069006d0006006800650072000000}.{TAG:0e000a00000002002800} {TAG:0e0028002700040000cd0000}Cảm ơn nhiều nhé.",

    ("TalkNNpc_USen/G4_An/Quest/AN_Quest_TreasureHunt_End.msbt.json", "006"):
        "{TAG:0e0028003800040000cd0000}Yo, được rồi, {TAG:0e000a0002000000}chị mở nó ra đây!{TAG:0e000a0002000000}\nChà chà{TAG:0e006e0000000000} {TAG:0e000a0002000000}{TAG:0e0028003b00040000cd0000}OK, đây là phần thưởng nhóc thắng được nè!",

    ("TalkNNpc_USen/G4_An/Quest/AN_Quest_Delivery_Cloth.msbt.json", "104"):
        "{TAG:0e0028002a00040000cd0000}V{TAG:0e006e0000000000}{TAG:0e000a0002000000}vậy hả?{TAG:0e000a0002000000} Trời ạ, {TAG:0e000a0002000000}chị thấy mình xẹp lép như hoa\nhéo vậy. {TAG:0e000a0002000000}Tụi mình cứ coi như chưa từng có chuyện này\nxảy ra đi nhé, được chứ?",

    ("TalkNNpc_USen/G4_An/Quest/AN_Quest_VisitN_End.msbt.json", "201"):
        "{TAG:0e0028000200040000cd0000}Bài hát \"{TAG:0e007d00000002000000}\"\nnày đỉnh thật đấy.{TAG:0e000a00000002002800} {TAG:0e0028001500040000cd0000}Đúng là giai điệu hoàn hảo\nđể quẩy tưng bừng trên ghế sô-pha!",

    ("TalkNNpc_USen/G4_An/Free/AN_FreeB_Weather.msbt.json", "006"):
        "{TAG:0e0028002e00040000cd0000}Tuyết trông xốp và mềm mại quá, làm chị\nchỉ muốn lăn ra ngủ một giấc luôn thôi.{TAG:0e000a0002000000}\n{TAG:0e0028001800040000cd0000}Mà ngủ ở đây thì thành tảng băng trôi mất, {TAG:0e006e0005000000}!"
}

# General persona-aware translations for ChristmasEve and other common formats
def translate_line(it):
    frel = it['file']
    lbl = it['label']
    raw_src = get_raw_src(frel, lbl)
    if not raw_src:
        return None
    
    key = (frel, lbl)
    if key in manual_dict:
        return manual_dict[key]
    
    p = frel.split('/')[1]
    
    # Clean up Didja or common English in the text
    curr_dst = it['dst']
    new_text = curr_dst
    
    # Remove Didja with proper persona pronouns
    if p in ('B4_Zk', 'G3_Ot'):
        new_text = re.sub(r'\bDidja\s+biết\b', 'Cậu có biết', new_text, flags=re.I)
        new_text = re.sub(r'\bDidja\s+có\s+biết\b', 'Cậu có biết', new_text, flags=re.I)
        new_text = re.sub(r'\bDidja\s+đã\s+nghe\b', 'Cậu đã nghe', new_text, flags=re.I)
        new_text = re.sub(r'\bDidja\s+nghe\b', 'Cậu có nghe', new_text, flags=re.I)
        new_text = re.sub(r'\bDidja\s+thấy\b', 'Cậu có thấy', new_text, flags=re.I)
        new_text = re.sub(r'\bDidja\b', 'Cậu', new_text, flags=re.I)
    elif p in ('G1_Fu',):
        new_text = re.sub(r'\bDidja\s+biết\b', 'Cậu có biết', new_text, flags=re.I)
        new_text = re.sub(r'\bDidja\s+có\s+biết\b', 'Cậu có biết', new_text, flags=re.I)
        new_text = re.sub(r'\bDidja\s+đã\s+nghe\b', 'Cậu đã nghe', new_text, flags=re.I)
        new_text = re.sub(r'\bDidja\s+nghe\b', 'Cậu có nghe', new_text, flags=re.I)
        new_text = re.sub(r'\bDidja\s+thấy\b', 'Cậu có thấy', new_text, flags=re.I)
        new_text = re.sub(r'\bDidja\b', 'Cậu', new_text, flags=re.I)
    elif p in ('G2_Ge',):
        new_text = re.sub(r'\bDidja\s+biết\b', 'Cậu có biết', new_text, flags=re.I)
        new_text = re.sub(r'\bDidja\s+có\s+biết\b', 'Cậu có biết', new_text, flags=re.I)
        new_text = re.sub(r'\bDidja\s+đã\s+nghe\b', 'Cậu đã nghe', new_text, flags=re.I)
        new_text = re.sub(r'\bDidja\s+nghe\b', 'Cậu có nghe', new_text, flags=re.I)
        new_text = re.sub(r'\bDidja\s+thấy\b', 'Cậu có thấy', new_text, flags=re.I)
        new_text = re.sub(r'\bDidja\b', 'Cậu', new_text, flags=re.I)
    elif p in ('G4_An',):
        new_text = re.sub(r'\bDidja\s+biết\b', 'Nhóc có biết', new_text, flags=re.I)
        new_text = re.sub(r'\bDidja\s+có\s+biết\b', 'Nhóc có biết', new_text, flags=re.I)
        new_text = re.sub(r'\bDidja\s+đã\s+nghe\b', 'Nhóc đã nghe', new_text, flags=re.I)
        new_text = re.sub(r'\bDidja\s+nghe\b', 'Nhóc có nghe', new_text, flags=re.I)
        new_text = re.sub(r'\bDidja\s+thấy\b', 'Nhóc có thấy', new_text, flags=re.I)
        new_text = re.sub(r'\bDidja\s+nghĩ\b', 'Nhóc nghĩ', new_text, flags=re.I)
        new_text = re.sub(r'\bDidja\b', 'Nhóc', new_text, flags=re.I)

    # Clean other English phrases:
    new_text = re.sub(r'\bHappy birthday!\b', 'Chúc mừng sinh nhật!', new_text, flags=re.I)
    new_text = re.sub(r'\bHappy Toy Day!\b', 'Chúc mừng Ngày Lễ Đồ Chơi!', new_text, flags=re.I)
    new_text = re.sub(r'\bThe more\s+the merrier\b', 'Càng đông càng vui', new_text, flags=re.I)
    new_text = re.sub(r'\bSheesh\b', 'Trời ạ', new_text, flags=re.I)
    new_text = re.sub(r'\bCrikey\b', 'Ái chà', new_text, flags=re.I)
    new_text = re.sub(r'\bPhooey\b', 'Chán thật', new_text, flags=re.I)
    new_text = re.sub(r'\bYowza\b', 'Chà chà', new_text, flags=re.I)
    new_text = re.sub(r'\bJeepers\b', 'Ối giời đất ơi', new_text, flags=re.I)
    
    # Fix specific English sentences in ChristmasEve:
    if 'ChristmasEve' in frel:
        if 'Fingers crossed' in new_text:
            new_text = re.sub(r'Fingers crossed\s+that we\'ll get presents here on\s+\{TAG:[0-9a-fA-F]+\}\s+too\.?', 
                              'Cầu mong là tụi mình ở đảo {TAG:0e006e0008000000} cũng sẽ được nhận quà.', new_text)
            new_text = re.sub(r'I know Santa\'s used to working in\s+the snow, but he\'ll need a good\s+reindeer to help him through it\.?',
                              'Mình biết ông già Noel đã quen làm việc giữa trời tuyết rồi, nhưng ông ấy vẫn cần một chú tuần lộc tháo vát để phụ giúp đấy.', new_text)
            new_text = re.sub(r'I\'m a little worried about Santa\.\s+I hope he isn\'t overdressed for\s+this heat,',
                              'Mình hơi lo cho ông già Noel một chút. Mong là giữa trời nóng thế này ông ấy không mặc đồ quá dày,', new_text)
        if 'I hope you enjoy the' in new_text:
            new_text = re.sub(r'I hope you enjoy the\s+snowy Toy Day we\'re having here on\s+\{TAG:[0-9a-fA-F]+\},',
                              'Mình mong là cậu sẽ thích Ngày Lễ Đồ Chơi đầy tuyết trắng nơi đảo {TAG:0e006e0008000000} của chúng mình,', new_text)
            new_text = re.sub(r'I hope you enjoy the\s+sunny Toy Day we\'re having here on\s+\{TAG:[0-9a-fA-F]+\},',
                              'Mình mong là cậu sẽ tận hưởng Ngày Lễ Đồ Chơi ngập tràn ánh nắng nơi đảo {TAG:0e006e0008000000} này,', new_text)
        if 'Is it cold outside?' in new_text:
            new_text = re.sub(r'Is it cold outside\?', 'Ngoài trời lạnh lắm phải không?', new_text)
            new_text = re.sub(r'If you want, you can stay here at\s+my place until you\'re warm again\.\s+I don\'t mind at all,',
                              'Nếu cậu muốn, cậu cứ ở lại nhà mình sưởi ấm cho khỏe nhé. Mình không phiền chút nào đâu,', new_text)
        if 'Is it hot out?' in new_text:
            new_text = re.sub(r'Is it hot out\?', 'Ngoài trời oi bức lắm phải không?', new_text)
            new_text = re.sub(r'If you want, you can stay here at my\s+place until you cool off\.\s+I don\'t mind\s+at all,',
                              'Nếu cậu muốn, cứ ghé vào nhà mình nghỉ chân cho mát mẻ nhé. Mình không phiền chút nào đâu,', new_text)
        if 'Is there anything better than falling' in new_text:
            new_text = re.sub(r'Is there anything better than falling\s+snow on Toy Day\?',
                              'Còn điều gì tuyệt vời hơn là được ngắm tuyết rơi trong Ngày Lễ Đồ Chơi chứ?!', new_text)

    # Fix specific BirthdayP English clauses
    if 'BirthdayP' in frel:
        new_text = re.sub(r'today\'s your\s+birthday, isn\'t it\?', 'hôm nay là sinh nhật của cậu đúng không?', new_text)
        new_text = re.sub(r'this is your\s+birthday, right\?', 'hôm nay là sinh nhật của cậu phải không nè?', new_text)

    return new_text

applied_count = 0
for it in items:
    frel = it['file']
    lbl = it['label']
    raw_src = get_raw_src(frel, lbl)
    new_text = translate_line(it)
    
    if not new_text or new_text == it['dst']:
        # If it wasn't modified, skip
        continue
        
    if raw_src:
        raw_tags = tag_regex.findall(raw_src)
        new_tags = tag_regex.findall(new_text)
        if raw_tags != new_tags:
            print(f"Tag mismatch in {frel}:{lbl}")
            continue

    fpath = os.path.join('translated', frel)
    with open(fpath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    for e in data['entries']:
        if e['label'] == lbl:
            e['dst'] = new_text
            applied_count += 1
            break
    with open(fpath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Applied {applied_count} / {len(items)} items in pass 1!")
