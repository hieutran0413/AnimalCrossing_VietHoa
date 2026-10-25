import json
import os
import re

tag_regex = re.compile(r'\{TAG:[0-9a-fA-F]+\}')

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

ha_fixes = {
    ("TalkNNpc_USen/B2_Ha/GEvent/HA_GEvent_ChristmasEve.msbt.json", "054_02"):
        "{TAG:0e0028002400040000cd0000}Chào nhé, Chúc mừng Ngày Lễ Đồ Chơi!{TAG:0e000a00000002002800} {TAG:0e0028000b00040000cd0000}Ủa{TAG:0e006e0000000000}quà này là sao\nvậy bồ tèo?{TAG:0e000a0004000000} {TAG:0e0028001b00040000cd0000}{TAG:0e000a0002000000}Ồ!{TAG:0e000a0001000000} Cậu đang đi giao quà thay cho\nông già Noel đấy hả?{TAG:0e000a0001000000} Quá đỉnh luôn!{TAG:0e000a0001000000} Cảm ơn cậu nhé!",

    ("TalkNNpc_USen/B2_Ha/GEvent/HA_GEvent_BirthdayP.msbt.json", "003"):
        "{TAG:0e0028000200040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0003000000}!{TAG:0e000a0002000000} Hôm nay là ngày\nđặc biệt của cậu đấy!{TAG:0e000a00000002002800} {TAG:0e0028001600040000cd0000}Chúc mừng sinh nhật nhé!",

    ("TalkNNpc_USen/B2_Ha/GEvent/HA_GEvent_BirthdayP.msbt.json", "026"):
        "{TAG:0e0028002000040000cd0000}À đúng rồi!{TAG:0e000a0002000000} Hôm qua là sinh nhật\ncủa cậu phải không?{TAG:0e00000004000000}{TAG:0e0028003700040000cd0000}Hê hê,{TAG:0e000a0002000000} tuy trễ một ngày nhưng mà, ừm{TAG:0e006e0000000000}{TAG:0e000a0002000000}\nChúc mừng sinh nhật nhé!",

    ("TalkNNpc_USen/B2_Ha/Quest/HA_Quest_VisitN_Home.msbt.json", "105"):
        "{TAG:0e0028002500040000cd0000}Đúng như tôi hay nói đấy,{TAG:0e000a00000002002800} {TAG:0e0028000700040000cd0000}\"Chiến hữu chí cốt\nlà không bao giờ lỡ hẹn.\"{TAG:0e000a0004000000}{TAG:0e0028001a00040000cd0000}Ồ, và\ncả câu \"{TAG:0e006e0005000000},\" nữa chứ, dĩ nhiên rồi.",

    ("TalkNNpc_USen/B2_Ha/Quest/HA_Quest_VisitN_Home.msbt.json", "202"):
        "{TAG:0e0028000700040000cd0000}Này!{TAG:0e000a0002000000} {TAG:0e0028000000040000cd0000}Muốn so tài một trận ra trò không?{TAG:0e000a0002000000}\n{TAG:0e0028000500040000cd0000}Tôi đấu với cậu?",

    ("TalkNNpc_USen/B2_Ha/Quest/HA_Quest_VisitN_Home.msbt.json", "204"):
        "{TAG:0e0028001200040000cd0000}Ôi, tiếc ghê.{TAG:0e000a0002000000} Lẽ ra phải vui lắm đấy.{TAG:0e000a00000002003200}\n{TAG:0e0028002500040000cd0000}Nhưng tôi không muốn ép cậu đâu, tụi mình cứ thư giãn thôi nhé, {TAG:0e006e0005000000}.",

    ("TalkNNpc_USen/B2_Ha/Quest/HA_Quest_VisitN_Trade.msbt.json", "009"):
        "Ồ?{TAG:0e000a0002000000} Món nào lọt vào mắt xanh của cậu thế?{TAG:0e000a0002000000} {TAG:0e0028003900040000cd0000}Thoải mái đi, không\ncần phải ngại ngùng đâu!",

    ("TalkNNpc_USen/B2_Ha/Quest/HA_Quest_VisitN_Trade.msbt.json", "015"):
        "{TAG:0e0028001f00040000cd0000}Lỗi tại tôi!{TAG:0e000a00000002002800} {TAG:0e0028000700040000cd0000}Cứ thong thả ngắm nghía nhé, và nói cho tôi biết nếu thấy món nào cậu thật sự ưng ý, được chứ?",

    ("TalkNNpc_USen/B2_Ha/Quest/HA_Quest_VisitN_Trade.msbt.json", "108"):
        "{TAG:0e0028001400040000cd0000}Được rồi, được rồi!{TAG:0e000a0001000000} Tôi hiểu mà.{TAG:0e000a0003000000} {TAG:0e0028003700040000cd0000}Món quà này từng khiến tôi rất vui{TAG:0e006e0000000000}nên {TAG:0e0028000200040000cd0000}tôi cũng hy vọng cậu sẽ thấy vui khi nhận lại nó, {TAG:0e006e0005000000}!",

    ("TalkNNpc_USen/B2_Ha/Quest/HA_Quest_VisitN_Trade.msbt.json", "001"):
        "{TAG:0e0028002500040000cd0000}Tôi đang định bán bớt vài món đồ đây, nếu\ncậu có hứng thú.{TAG:0e000a00000002002800}{TAG:0e0028001200040000cd0000} Dĩ nhiên là không phải tất cả đâu nhé.{TAG:0e000a0002000000} Tôi còn phải giữ đồ để nâng tạ chứ!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Cứ nói cho tôi biết nếu có món nào cậu muốn mua nhé, được chứ?",

    ("TalkNNpc_USen/B2_Ha/Quest/HA_Quest_VisitN_Trade.msbt.json", "013"):
        "{TAG:0e0028002000040000cd0000}Hửm?{TAG:0e000a00000002002800} {TAG:0e0028002600040000cd0000}Không thấy món nào làm cậu thực sự thấy hưng phấn à?",

    ("TalkNNpc_USen/B2_Ha/Quest/HA_Quest_VisitN_Trade.msbt.json", "109"):
        "{TAG:0e0028000c00040000cd0000}Phù!{TAG:0e000a0003000000} Tôi cũng sẵn sàng trả lại món quà thôi,\nnhưng {TAG:0e0028002700040000cd0000}phải đấu tranh tư tưởng dữ lắm đấy.{TAG:0e000a0002000000} Đồ của cậu\nlúc nào cũng xịn quá mà, {TAG:0e006e0005000000}.",

    ("TalkNNpc_USen/B2_Ha/Quest/HA_Quest_VisitN_Trade.msbt.json", "302"):
        "{TAG:0e0028001a00040000cd0000}Món {TAG:0e007d00000002000000} của tôi hả?{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Trông đỉnh lắm đúng không?{TAG:0e000a00000002002800} {TAG:0e0028002700040000cd0000}Nhưng mà món này\nkhông bán đâu nhé.{TAG:0e000a0002000000} Thông cảm nhé, {TAG:0e006e0005000000}.",

    ("TalkNNpc_USen/B2_Ha/Quest/HA_Quest_VisitN_Trade.msbt.json", "303"):
        "{TAG:0e0028002900040000cd0000}Tôi không dám nhận món đồ này đại diện cho con người tôi\nlà {TAG:0e00320002000000}{TAG:0e006e000f00020000cd}, nhưng mà{TAG:0e006e0000000000}{TAG:0e000a0002000000} {TAG:0e0028001e00040000cd0000}thật ra thì\nđúng là thế thật.{TAG:0e00000004000000}{TAG:0e0028002300040000cd0000}Xin lỗi nhé.{TAG:0e000a0002000000} Kèo này không được rồi, {TAG:0e006e0005000000}.",

    ("TalkNNpc_USen/B2_Ha/Quest/HA_Quest_VisitN_Trade.msbt.json", "305"):
        "{TAG:0e0028001400040000cd0000}Ha!{TAG:0e000a0002000000} Cậu cũng là tay cuồng cơ bắp săn lùng chính, ừm{TAG:0e006e0000000000}{TAG:0e000a0001000000}cơ bắp của tôi sao.{TAG:0e000a0002000000} {TAG:0e0028000200040000cd0000}Tụi mình giống nhau quá rồi!{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Tiếc là không được đâu.{TAG:0e000a0002000000} Chúng ta đã cùng nhau\nđốt biết bao nhiêu là calo rồi cơ mà, {TAG:0e006e0005000000}!",

    ("TalkNNpc_USen/B2_Ha/Quest/HA_Quest_VisitP_Begin.msbt.json", "006"):
        "{TAG:0e0028000c00040000cd0000}Aaaaa, được thôi.{TAG:0e000a00000002003200}{TAG:0e0028000000040000cd0000} Để hôm nào rảnh tôi lại rủ cậu tiếp nhé.",

    ("TalkNNpc_USen/B2_Ha/HotelGuest/HA_HotelGuest.msbt.json", "571_01"):
        "{TAG:0e0028000700040000cd0000}Chúc mừng Ngày Lễ Đồ Chơi nhé!{TAG:0e000a0002000000} Thật thú vị khi được xem\ncách cư dân {TAG:0e006e0008000000} ăn mừng lễ hội{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Không biết cây thông ở đây có vạm vỡ cơ bắp\nnhư cây thông ở quê nhà tụi mình không nhỉ{TAG:0e006e0000000000}"
}

ko_fixes = {
    ("TalkNNpc_USen/B3_Ko/GEvent/KO_GEvent_BirthdayP_G.msbt.json", "006"):
        "{TAG:0e0028000700040000cd0000}Chúc mừng sinh nhật nhé!{TAG:0e000a00000002001e00} {TAG:0e0028000600040000cd0000}Bữa tiệc của cháu ở đây nhộn nhịp ra trò đấy!",

    ("TalkNNpc_USen/B3_Ko/GEvent/KO_GEvent_Easter.msbt.json", "106"):
        "{TAG:0e0028003900040000cd0000}Cháu có muốn nghe chuyện lạ đời này không?{TAG:0e000a0002000000} Nãy bác ra bờ biển buông cần câu.{TAG:0e000a0002000000} Quăng dây ra,{TAG:0e000a0002000000} đợi một chốc,{TAG:0e000a0002000000}{TAG:0e0028002000040000cd0000} rồi thấy cắn câu!{TAG:0e0028000100040000cd0000}{TAG:0e006e0000000000}\nChắc phải vật lộn với nó cả tiếng đồng hồ!{TAG:0e000a0002000000}\nCuối cùng bác kéo mạnh lên, đinh ninh là vớ được Cá Khổng Lồ rồi, ai dè{TAG:0e006e0000000000}{TAG:0e0028000800040000cd0000}lại là một quả trứng!{TAG:0e00000004000000}{TAG:0e0028000900040000cd0000}Cái quái gì thế này?!{TAG:0e000a0002000000} Thứ nhất, bác muốn câu cá chứ đâu cần trứng!{TAG:0e000a0002000000} Và thứ hai là{TAG:0e006e0000000000}{TAG:0e000a0002000000}\n{TAG:0e0028001300040000cd0000}làm sao một QUẢ TRỨNG{TAG:0e000a0002000000} lại giãy giụa khỏe thế được hả?{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Thật không thể hiểu nổi.",

    ("TalkNNpc_USen/B3_Ko/Approach/KO_ApproachC_Sell.msbt.json", "301"):
        "{TAG:0e0028000700040000cd0000}Ồ chuẩn rồi!{TAG:0e000a0002000000} Cảm ơn cháu đã ủng hộ bác nhé, nhóc con!",

    ("TalkNNpc_USen/B3_Ko/Approach/KO_ApproachC_Sell.msbt.json", "405"):
        "{TAG:0e0028000f00040000cd0000}Chà chà!{TAG:0e000a0001000000} Tay quản lý của bác chắc chẳng thích điều này đâu, nhưng mà{TAG:0e006e0000000000}{TAG:0e000a0004000000} {TAG:0e0028001b00040000cd0000}Ồ, quên mất.{TAG:0e000a0001000000} Bác làm quái gì có người quản lý!\n{TAG:0e0028003500040000cd0000}Bác để lại cho cháu món này với giá {TAG:0e005a00150002000000}.\nKhông hơn, không kém một xu. Chốt kèo chứ?",

    ("TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorOP_Favorite.msbt.json", "001_102"):
        "{TAG:0e0028002200040000cd0000}Chắc cháu chẳng biết điều này{TAG:0e000a0002000000} về\n{TAG:0e0073000000020000cd} đâu nhỉ,{TAG:0e000a0002000000} {TAG:0e006e0005000000}{TAG:0e000a0001000000}{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Trong tất cả {TAG:0e008c000b00020000cd},{TAG:0e000a0002000000} họ mê nhất là món {TAG:0e008c000d00020000cd} đấy.",

    ("TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorOP_Favorite.msbt.json", "001_05"):
        "{TAG:0e0028003900040000cd0000}Cá là cháu không biết điều này{TAG:0e000a0002000000}\nvề {TAG:0e0073000000020000cd} đâu nhỉ{TAG:0e000a0001000000}{TAG:0e006e0000000000}{TAG:0e00000004000000}Hóa ra {TAG:0e0028003b00040000cd0000}họ là một chuyên gia thực thụ{TAG:0e000a0002000000}\ntrong môn {TAG:0e008c000c00020000cd} đấy,{TAG:0e000a0002000000} {TAG:0e006e0005000000}!",

    ("TalkNNpc_USen/B3_Ko/React/KO_React_First_Acquaintance.msbt.json", "321"):
        "{TAG:0e0028001b00040000cd0000}Chào cháu, {TAG:0e006e0003000000}!{TAG:0e000a00000002002800} {TAG:0e0028000600040000cd0000}Cháu có biết\nbác chuyển tới định cư ở đây rồi không?{TAG:0e00000004000000}{TAG:0e0028003800040000cd0000}Mấy đứa cư dân ở đây cứ nài nỉ mãi{TAG:0e000a0002000000}\nbảo bác phải chuyển vào ở khi thấy bác{TAG:0e000a0002000000}\n{TAG:0e0028002500040000cd0000}nghỉ chân tại {TAG:0e000000030002000100}khu cắm trại{TAG:0e00000003000200ffff} của đảo.{TAG:0e000a0002000000}\n{TAG:0e0028003900040000cd0000}Bác nghe bùi tai nên làm thật,{TAG:0e000a0002000000} ai ngờ vừa tới nơi{TAG:0e000a0002000000} {TAG:0e0028000800040000cd0000}thì cái đứa rủ rê lại dọn đi mất tăm.{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Nhưng đứa chịu thiệt là nó thôi,{TAG:0e000a0002000000} vì hóa ra bác lại rất ưng hòn đảo này.{TAG:0e000a00000002001e00} {TAG:0e0028002500040000cd0000}Có cháu sống ở đây là một điểm cộng lớn đấy,{TAG:0e000a0002000000} {TAG:0e006e0005000000}{TAG:0e000a0001000000}{TAG:0e006e0000000000}\n{TAG:0e0028000600040000cd0000}Hy vọng tụi mình sẽ còn gặp nhau dài dài{TAG:0e000a0002000000} quanh hòn đảo này nhé!",

    ("TalkNNpc_USen/B3_Ko/Spot/KO_Spot_Gstore.msbt.json", "303"):
        "Cháu có nghe {TAG:0e0028002600040000cd0000}chuyện {TAG:0e000000030002000100}Tiệm Nook's Cranny\n{TAG:0e00000003000200ffff}được tân trang lại chưa,{TAG:0e000a0002000000} {TAG:0e006e0005000000}?{TAG:0e00000004000000}Bác {TAG:0e0028002700040000cd0000}chẳng phải loại người thích hào hứng đi mua sắm,{TAG:0e000a0002000000} dẫu rằng {TAG:0e0028000d00040000cd0000}bác khoái săn hàng giảm giá với gom phiếu khuyến mãi lắm{TAG:0e000a0001000000}{TAG:0e006e0000000000}"
}

with open('tools/pending_nnpc.json', 'r', encoding='utf-8') as f:
    all_pending = json.load(f)

# Combine HA and KO items
target_items = [it for it in all_pending if it['file'].startswith(('TalkNNpc_USen/B2_Ha', 'TalkNNpc_USen/B3_Ko'))]
print(f"Total HA and KO items: {len(target_items)}")

applied = 0
for it in target_items:
    frel = it['file']
    lbl = it['label']
    raw_src = get_raw_src(frel, lbl)
    key = (frel, lbl)
    
    if key in ha_fixes:
        new_text = ha_fixes[key]
    elif key in ko_fixes:
        new_text = ko_fixes[key]
    else:
        # Fallback regex remediation
        curr_dst = it['dst']
        new_text = curr_dst
        if 'B2_Ha' in frel:
            new_text = re.sub(r'\bDidja\s+biết\b', 'Cậu có biết', new_text, flags=re.I)
            new_text = re.sub(r'\bDidja\s+có\s+biết\b', 'Cậu có biết', new_text, flags=re.I)
            new_text = re.sub(r'\bDidja\s+nghe\b', 'Cậu có nghe', new_text, flags=re.I)
            new_text = re.sub(r'\bDidja\s+thấy\b', 'Cậu có thấy', new_text, flags=re.I)
            new_text = re.sub(r'\bDidja\b', 'Cậu', new_text, flags=re.I)
            new_text = re.sub(r'\bTôi\s+đấu\s+với\s+cậu\b', 'Tôi đấu với cậu', new_text, flags=re.I)
        else: # B3_Ko
            new_text = re.sub(r'\bDidja\s+biết\b', 'Cháu có biết', new_text, flags=re.I)
            new_text = re.sub(r'\bDidja\s+có\s+biết\b', 'Cháu có biết', new_text, flags=re.I)
            new_text = re.sub(r'\bDidja\s+đã\s+nghe\b', 'Cháu đã nghe', new_text, flags=re.I)
            new_text = re.sub(r'\bDidja\s+nghe\b', 'Cháu có nghe', new_text, flags=re.I)
            new_text = re.sub(r'\bDidja\s+quên\b', 'Cháu quên', new_text, flags=re.I)
            new_text = re.sub(r'\bDidja\b', 'Cháu', new_text, flags=re.I)
            new_text = re.sub(r'\bBetcha\s+không\s+biết\b', 'Cá là cháu chẳng biết', new_text, flags=re.I)

    if raw_src:
        raw_tags = tag_regex.findall(raw_src)
        new_tags = tag_regex.findall(new_text)
        if raw_tags != new_tags:
            print(f"TAG MISMATCH in {frel}:{lbl}!")
            print("  RAW:", raw_tags)
            print("  NEW:", new_tags)
            continue

    fpath = os.path.join('translated', frel)
    with open(fpath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    for e in data['entries']:
        if e['label'] == lbl:
            e['dst'] = new_text
            applied += 1
            break
    with open(fpath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Successfully applied {applied} / {len(target_items)} B2_Ha and B3_Ko remediations!")
