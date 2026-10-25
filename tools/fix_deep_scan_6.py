import json
import os
import re

fixes = {
    'TalkNNpc_USen/B4_Zk/GEvent/ZK_GEvent_BirthdayP.msbt.json': [
        ('023', [
            (r'Am I too late to wish you a happy\s*birthday\?', 'Tôi có đến muộn quá để chúc mừng sinh nhật cậu không nhỉ?'),
            (r'Don\'t care—', 'Mặc kệ đi—'),
            (r'doing it\s*anyway\.', 'đằng nào tôi cũng phải chúc một câu.')
        ]),
        ('027', [
            (r'Am I too late to wish you a happy\s*birthday\?', 'Tôi có đến muộn quá để chúc mừng sinh nhật cậu không nhỉ?'),
            (r'Don\'t care—', 'Mặc kệ đi—'),
            (r'doing it\s*anyway\.', 'đằng nào tôi cũng phải chúc một câu.')
        ])
    ],
    'TalkNNpc_USen/G2_Ge/React/GE_React_First_Acquaintance.msbt.json': [
        ('322', [
            (r'Island Rando', 'mấy người lạ hoắc trên đảo')
        ])
    ],
    'TalkNNpc_USen/B3_Ko/Force/KO_Force_Flea.msbt.json': [
        ('001', [
            (r'Thế thì cháu muốn đánh bao nhiêu cũng được\.', 'Cứ tự nhiên thoải mái trải nghiệm đi cháu.')
        ])
    ],
    'TalkNNpc_USen/B1_Bo/Free/BO_FreeB_Weather.msbt.json': [
        ('005', [
            (r'Không phải vậy\s*dù tớ có bị đánh bao nhiêu lần đi chăng nữa\s*khuôn mặt,\s*(\{TAG:[^}]+\})Tớ không bao giờ ngã!', r'Dù có bị bóng đập trúng mặt bao nhiêu lần đi chăng nữa, \1tớ cũng chẳng bao giờ chịu ngã!')
        ])
    ],
    'TalkNNpc_USen/G4_An/Free/AN_FreeA_First01.msbt.json': [
        ('013', [
            (r'quả anh đào\s*hoa đang rơi\.', 'hoa anh đào đang bay rợp trời.')
        ])
    ],
    'TalkNNpc_USen/G4_An/Free/AN_FreeA_First02.msbt.json': [
        ('013', [
            (r'quả anh đào\s*hoa đang rơi\.', 'hoa anh đào đang bay rợp trời.')
        ])
    ],
    'TalkNNpc_USen/G3_Ot/Free/OT_FreeD_RumorOP_Action.msbt.json': [
        ('136', [
            (r'chi một lượng không nhỏ\s*thời gian làm việc trên hàng rào của hòn đảo\.', 'dành kha khá thời gian dựng hàng rào quanh hòn đảo.')
        ])
    ],
    'TalkNNpc_USen/G3_Ot/Free/OT_FreeC_FurnitureN_Genre.msbt.json': [
        ('033', [
            (r'gần như vậy\s*như tôi đã từng đến cắm trại\s*nữa,', 'chừng đó là quá đủ trải nghiệm cắm trại đối với tôi rồi,')
        ])
    ]
}

modified = 0
for rel, entries in fixes.items():
    fp = os.path.join('translated', rel)
    with open(fp, 'r', encoding='utf-8') as f:
        d = json.load(f)
    for lbl, rules in entries:
        for e in d.get('entries', []):
            if e.get('label') == lbl:
                cur_dst = e['dst']
                new_dst = cur_dst
                for pat, repl in rules:
                    new_dst = re.sub(pat, repl, new_dst)
                old_tags = re.findall(r'\{TAG:[^}]+\}', cur_dst)
                new_tags = re.findall(r'\{TAG:[^}]+\}', new_dst)
                assert old_tags == new_tags, f"Tag mismatch in {rel}::{lbl}"
                if new_dst != cur_dst:
                    e['dst'] = new_dst
                    modified += 1
                break
    with open(fp, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=2)

print(f"Fixed {modified} targeted entries.")
