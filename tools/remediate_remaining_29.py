import json
import os
import re

with open('tools/core_157_items.json', 'r', encoding='utf-8') as f:
    items = json.load(f)

# Define exact replacements for the 29 keys
rules = {
    'TalkNNpc_USen/G4_An/React/AN_React_First_Acquaintance.msbt.json::321': [
        (r'Ngoại trừ bây giờ lốp xẹp\s*', 'Khổ nỗi cái đứa dở hơi '),
        (r'đã mời\s*chị không sống ở đây nữa!', 'mời chị qua đây giờ lại chuồn mất tiêu không còn ở đảo nữa!'),
        (r'Chúng chị là hàng xóm!', 'Chị em mình thành hàng xóm của nhau rồi!'),
        (r'Chúng chị ổn mà\.', 'Chị em mình thì vô tư đi.'),
        (r'Cậu khỏe không\s*đang làm gì,', 'Dạo này nhóc sao rồi,')
    ],
    'TalkSNpc_USen/gul/SP_gul.msbt.json::011': [
        (r'Chắc là tôi chàng này đã phát điên rồi\s*khi tớ rơi xuống biển\.', 'Chắc cái sọ dừa này bị va đập một cú đau điếng khi tớ lộn cổ xuống biển rồi.')
    ],
    'TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json::122': [
        (r'với\s*Lotsa (\{TAG:[^}]+\})giận dữ lẩm bẩm giữa', r'xen lẫn \1bao nhiêu tiếng càu nhàu bực dọc nữa')
    ],
    'TalkNNpc_USen/G2_Ge/Free/GE_FreeB_Spot.msbt.json::031': [
        (r'Peeps thích dành thời gian ở đây (\{TAG:[^}]+\})kể từ\s*tất cả đều rộng mở và trống rỗng\.', r'Mọi người thích tụ tập ở đây \1vì không gian vừa rộng rãi lại thoáng đãng.')
    ],
    'TalkNNpc_USen/G2_Ge/Free/GE_FreeF_CatchInsectFes.msbt.json::002': [
        (r'Sắp có được (\{TAG:[^}]+\})\s*le cray\.', r'Sắp tới lúc \1bung nóc quẩy tung nóc rồi đấy!')
    ],
    'TalkNNpc_USen/G2_Ge/Free/GE_FreeB_Weather.msbt.json::106': [
        (r'Thời tiết nên\s*sớm thôi fab\.\.\.', 'Mong là thời tiết sớm ấm áp lung linh trở lại...')
    ],
    'TalkNNpc_USen/G2_Ge/Free/GE_FreeD_RumorP_Action.msbt.json::142': [
        (r'trang phục hoàn toàn fab', 'bộ cánh siêu lộng lẫy')
    ],
    'TalkNNpc_USen/G2_Ge/Free/GE_FreeC_FurnitureN_Genre.msbt.json::010': [
        (r'một cửa hàng thời trang fab!', 'một cửa hàng thời trang sang chảnh!'),
        (r'nó sẽ thật tuyệt vời!', 'nó sẽ siêu lộng lẫy luôn!')
    ],
    'TalkNNpc_USen/G2_Ge/Free/GE_FreeA_Questions.msbt.json::019': [
        (r'mặc thứ gì đó fab\.', 'diện một bộ cánh lộng lẫy.')
    ],
    'TalkNNpc_USen/G2_Ge/Free/GE_FreeE_Snpc.msbt.json::016': [
        (r'Flick là fab, vì vậy', 'Flick siêu phong cách luôn, nên')
    ],
    'TalkNNpc_USen/G2_Ge/Free/GE_FreeC_FurnitureP_Theme.msbt.json::999_02': [
        (r'Hoàn toàn fab!', 'Đẹp mê ly luôn!')
    ],
    'TalkNNpc_USen/G2_Ge/Free/GE_FreeA_ClothesP.msbt.json::501_02': [
        (r'Hôm nay cậu đang ở PEAK FAB\.', 'Hôm nay cậu diện đồ chuẩn đỉnh chóp luôn á!')
    ],
    'TalkNNpc_USen/G2_Ge/Select/GE_Select_Present.msbt.json::515': [
        (r'hôm nay vừa mới thực hiện một lượt cho fab!', 'hôm nay tự dưng hóa thành ngày tuyệt vời nhất quả đất rồi!')
    ],
    'TalkNNpc_USen/G2_Ge/Select/GE_Select_Present.msbt.json::517': [
        (r'hôm nay vừa mới thực hiện một lượt cho fab!', 'hôm nay tự dưng hóa thành ngày tuyệt vời nhất quả đất rồi!')
    ],
    'TalkNNpc_USen/G2_Ge/OneRoom/GE_Spot_WherearenGarden.msbt.json::113_02': [
        (r'nhưng nó sẽ hợp pháp\s*(\{TAG:[^}]+\})FAB để ghép nối với', r'nhưng được lập nhóm song ca \1siêu đỉnh cùng')
    ],
    'TalkNNpc_USen/B2_Ha/Free/HA_FreeF_CatchFishFes.msbt.json::004': [
        (r'đổi điểm lấy một số swag!', 'đổi điểm lấy mấy phần quà lưu niệm xịn xò đấy!')
    ],
    'TalkNNpc_USen/B4_Zk/Free/ZK_FreeA_Week.msbt.json::103_01': [
        (r'chúng tôi có một trong số\s*swag từ khán giả trường quay', 'tôi kiếm được ít quà lưu niệm phong cách từ khán giả trường quay')
    ],
    'TalkNNpc_USen/B4_Zk/GEvent/ZK_GEvent_ChristmasEve.msbt.json::155_01': [
        (r'phân phát swag ngày lễ cho tất cả mọi người', 'phát quà Giáng sinh cho tất cả mọi người')
    ],
    'TalkNNpc_USen/B4_Zk/GEvent/ZK_GEvent_BirthdayN_H.msbt.json::005': [
        (r'hãy lấy một số swag\s*trên đường ra,', 'hãy nhận một phần quà kỷ niệm trước khi về nhé,')
    ],
    'TalkNNpc_USen/B4_Zk/GEvent/ZK_GEvent_Halloween.msbt.json::003_01': [
        (r'không thể để cậu rời đi mà không có swag', 'không thể để cậu rời đi mà tay không được')
    ],
    'TalkNNpc_USen/B4_Zk/Quest/ZK_Quest_VisitN_End.msbt.json::100': [
        (r'có một chút swag cho cậu này\.', 'có một món quà nhỏ mang phong cách riêng tặng cậu này.')
    ],
    'TalkNNpc_USen/B4_Zk/Select/ZK_Select_General.msbt.json::007_03': [
        (r'Nếu đây là một kiểu swag như\s*họ phát tại', 'Nếu đây là kiểu quà lưu niệm phong cách mà họ phát tại')
    ],
    'TalkNNpc_USen/B4_Zk/OneRoom/ZK_Spot_WherearenGarden.msbt.json::003_02': [
        (r'cậu đi một chút swag chính mình', 'bản thân cậu cũng mang thần thái chất chơi lắm đấy')
    ],
    'TalkNNpc_USen/B4_Zk/HotelGuest/ZK_HotelGuest.msbt.json::1201_03': [
        (r'Có phải tôi đã làm bạn thất vọng khi không dâng hiến cho cậu\s*một cái túi đựng đồ\?', 'Có phải tôi đã thất lễ khi không tặng cậu một túi quà lưu niệm không?'),
        (r'Không biết dịch vụ phòng có swag không nhỉ\s*túi xách\.', 'Không biết dịch vụ phòng có túi quà lưu niệm nào không nhỉ.')
    ],
    'TalkNNpc_USen/B4_Zk/HotelGuest/ZK_HotelGuest.msbt.json::2201_01': [
        (r'quà lưu niệm swag của bảo tàng', 'quà lưu niệm phong cách của bảo tàng')
    ],
    'TalkNNpc_USen/B4_Zk/React/ZK_React_Cooking.msbt.json::033': [
        (r'không thể để cậu rời đi mà không có chút swag nào', 'không thể để cậu ra về mà tay không được')
    ],
    'TalkNNpc_USen/B4_Zk/React/ZK_React_DIY.msbt.json::034': [
        (r'không thể để cậu rời đi mà không có chút swag nào', 'không thể để cậu ra về mà tay không được')
    ],
    'TalkNNpc_USen/B4_Zk/React/ZK_React_DIY.msbt.json::041': [
        (r'không thể để cậu rời đi mà không có chút swag nào', 'không thể để cậu ra về mà tay không được')
    ],
    'TalkNNpc_USen/B4_Zk/React/ZK_React_GEvent_Christmas.msbt.json::002_01': [
        (r'Một lần nữa xin cảm ơn vì chiếc túi swag', 'Một lần nữa xin cảm ơn cậu vì túi quà Giáng sinh tuyệt vời')
    ]
}

grouped = {}
for k in rules:
    rel = items[k]['file']
    grouped.setdefault(rel, []).append(k)

applied_count = 0
for rel, k_list in grouped.items():
    fp = os.path.join('/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/translated', rel)
    with open(fp, 'r', encoding='utf-8') as f:
        d = json.load(f)
    changed = False
    for k in k_list:
        lbl = items[k]['label']
        patterns = rules[k]
        for e in d.get('entries', []):
            if e.get('label') == lbl:
                cur_dst = e['dst']
                new_dst = cur_dst
                for pat, repl in patterns:
                    new_dst = re.sub(pat, repl, new_dst)
                old_tags = re.findall(r'\{TAG:[^}]+\}', cur_dst)
                new_tags = re.findall(r'\{TAG:[^}]+\}', new_dst)
                assert old_tags == new_tags, f"Tag mismatch in {k}"
                if new_dst != cur_dst:
                    e['dst'] = new_dst
                    changed = True
                    applied_count += 1
                else:
                    print(f"WARNING: No change applied for {k}")
                break
    if changed:
        with open(fp, 'w', encoding='utf-8') as f:
            json.dump(d, f, ensure_ascii=False, indent=2)

print(f"Successfully applied remaining fixes to {applied_count} entries across {len(grouped)} files.")
