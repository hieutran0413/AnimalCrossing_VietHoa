import json
import os
import re

rules = {
    'TalkNNpc_USen/G2_Ge/Free/GE_FreeB_Weather.msbt.json::106': [
        (r'Đêm của tớ\s*đi bộ sẽ là FAB!', 'Chuyến dạo bộ đêm của tớ sẽ đỉnh chóp lắm luôn!')
    ],
    'TalkNNpc_USen/G2_Ge/Free/GE_FreeD_RumorP_Action.msbt.json::142': [
        (r'vì "fab" chưa đủ tuyệt vời\.', 'vì từ "đỉnh chóp" vẫn chưa đủ độ chất.')
    ],
    'TalkNNpc_USen/G2_Ge/Free/GE_FreeC_FurnitureN_Genre.msbt.json::010': [
        (r'nên hãy tưởng tượng FAB thế nào\s*sẽ có lúc tớ học chơi thứ này\.', 'nên hãy tưởng tượng tớ sẽ ngầu và tỏa sáng thế nào khi tớ chơi thạo món này đi.')
    ],
    'TalkNNpc_USen/G2_Ge/Free/GE_FreeA_Questions.msbt.json::019': [
        (r'très fab hay le drab,', 'siêu thời thượng hay là quê mùa,')
    ],
    'TalkNNpc_USen/G2_Ge/Free/GE_FreeE_Snpc.msbt.json::016': [
        (r'Kiểu như, cậu ấy ĐƯỢC CẤP PHÉP để fab!', 'Ý tớ là, cậu ấy sinh ra là để tỏa sáng rồi!')
    ],
    'TalkNNpc_USen/G2_Ge/Free/GE_FreeC_FurnitureP_Theme.msbt.json::999_02': [
        (r'sự bí ẩn của phong cách fab!', 'bí quyết tạo nên phong cách đỉnh chóp này!')
    ],
    'TalkNNpc_USen/B2_Ha/Free/HA_FreeF_CatchFishFes.msbt.json::004': [
        (r'nhận được một số\s*swag!', 'rinh về một đống quà xịn!')
    ],
    'TalkNNpc_USen/B4_Zk/Free/ZK_FreeA_Week.msbt.json::103_01': [
        (r'nhưng swag\s*là bắt buộc!', 'nhưng phong cách chất lừ\nlà bắt buộc!')
    ],
    'TalkNNpc_USen/B4_Zk/GEvent/ZK_GEvent_ChristmasEve.msbt.json::155_01': [
        (r'Cậu là SWAG\s*LEGEND vì đã cho tôi thứ gì đó', 'Cậu đúng là HUYỀN THOẠI ĐẲNG CẤP vì đã tặng tôi món quà')
    ],
    'TalkNNpc_USen/B4_Zk/GEvent/ZK_GEvent_BirthdayN_H.msbt.json::005': [
        (r'không\s*có bất kỳ swag cho cậu\.', 'không\ncó quà lưu niệm nào cho cậu đâu.'),
        (r'Nhưng cậu hy vọng tin tốt là cậu\s*có cho tôi một ít không\?', 'Nhưng tôi hy vọng tin tốt là cậu có quà sinh nhật cho tôi chứ?')
    ],
    'TalkNNpc_USen/B4_Zk/GEvent/ZK_GEvent_Halloween.msbt.json::003_01': [
        (r'Bây giờ, cậu không thể để cậu rời đi mà không có\s*bất kỳ swag nào\.', 'Tôi không thể để cậu ra về mà tay không được.')
    ],
    'TalkNNpc_USen/B4_Zk/Quest/ZK_Quest_VisitN_End.msbt.json::100': [
        (r'Cậu mang cho cậu một chút nhé\s*swag\.', 'tôi có chút quà lưu niệm tặng cậu này.')
    ],
    'TalkNNpc_USen/B4_Zk/OneRoom/ZK_Spot_WherearenGarden.msbt.json::003_02': [
        (r'cậu đi một chút nhé\s*quá nhiệt tình với swag, đừng\s*cậu nghĩ sao\?', 'có vẻ cậu hơi nhiệt tình quá mức với số quà lưu niệm này rồi, cậu thấy sao?')
    ],
    'TalkNNpc_USen/B4_Zk/HotelGuest/ZK_HotelGuest.msbt.json::2201_01': [
        (r'Đó là sự kết hợp hoàn hảo giữa\s*swag và khoa học, (\{TAG:[^}]+\})hoặc swagence\.', r'Đó là sự kết hợp hoàn hảo giữa phong cách và khoa học, \1hay còn gọi là "khoa học phong cách".')
    ],
    'TalkNNpc_USen/B4_Zk/React/ZK_React_Cooking.msbt.json::033': [
        (r'Chà, cậu không thể để cậu rời đi mà không có\s*MỘT SỐ loại swag\.', 'Chà, tôi không thể để cậu ra về mà tay không được, phải có CHÚT quà mang về chứ.')
    ],
    'TalkNNpc_USen/B4_Zk/React/ZK_React_DIY.msbt.json::034': [
        (r'Chà, cậu không thể để cậu rời đi mà không có\s*MỘT SỐ loại swag\.', 'Chà, tôi không thể để cậu ra về mà tay không được, phải có CHÚT quà mang về chứ.')
    ],
    'TalkNNpc_USen/B4_Zk/React/ZK_React_DIY.msbt.json::041': [
        (r'Chà, cậu không thể để cậu rời đi mà không có\s*MỘT SỐ loại swag\.', 'Chà, tôi không thể để cậu ra về mà tay không được, phải có CHÚT quà mang về chứ.')
    ]
}

grouped = {}
for k in rules:
    rel, lbl = k.split('::')
    grouped.setdefault(rel, []).append((lbl, k))

applied = 0
for rel, entries_to_fix in grouped.items():
    fp = os.path.join('/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/translated', rel)
    with open(fp, 'r', encoding='utf-8') as f:
        d = json.load(f)
    changed = False
    for lbl, k in entries_to_fix:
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
                    applied += 1
                else:
                    print(f"FAILED: {k}")
                break
    if changed:
        with open(fp, 'w', encoding='utf-8') as f:
            json.dump(d, f, ensure_ascii=False, indent=2)

print(f"Applied fixes to {applied} / {len(rules)} items.")
