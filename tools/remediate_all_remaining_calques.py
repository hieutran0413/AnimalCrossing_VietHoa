import json
import glob
import re
import os

fixes = {
    'TalkNNpc_USen/B2_Ha/OneRoom/HA_Spot_WherearenGarden.msbt.json': [
        ('112_02', [
            (r'thực sự đang làm việc\s*ra ngoài\.', 'thực sự tập luyện rất chăm chỉ.')
        ])
    ],
    'TalkSNpc_USen/rei/SP_rei.msbt.json': [
        ('070', [
            (r'Tôi sẽ đi trước\s*và nhận lại món đó giúp bạn\.', 'Tôi sẽ thu lại món đó giúp bạn nhé.')
        ])
    ],
    'TalkSNpc_USen/hgh/SP_hgh_Spot_WherearenGarden.msbt.json': [
        ('102_01', [
            (r'Tôi sẽ đi trước\s*và nói CÓ!', 'Bác xin nhiệt liệt đồng ý hai tay hai chân luôn!')
        ])
    ],
    'TalkNNpc_USen/G4_An/Quest/AN_Quest_Delivery_Give.msbt.json': [
        ('313', [
            (r'Có điều gì đó đang hét lên', 'Món đồ này vừa nhìn là chị nghĩ ngay đến'),
            (r'với chị,\s*(\{TAG:[^}]+\})nên chị đi\s*trước và ra lệnh cho nó\.', r'luôn, \1nên chị liền đặt mua về tặng nhóc.')
        ])
    ],
    'TalkNNpc_USen/G4_An/Spot/AN_Spot_Cafe_Amiibo.msbt.json': [
        ('001_03', [
            (r'Chị đi trước\s*và bắt đầu mà không có cậu\.', 'Chị tự động nhâm nhi trước khi nhóc tới luôn rồi.')
        ])
    ],
    'TalkNNpc_USen/G1_Fu/Approach/FU_ApproachH_FortuneItem.msbt.json': [
        ('003_03', [
            (r'mình đã đi trước và đón cậu rồi', 'mình đã tiện tay mua tặng cậu món'),
            (r'mình đã mua nó cho bạn\.', 'mình đã mua nó tặng cậu rồi.')
        ])
    ],
    'TalkNNpc_USen/B4_Zk/OneRoom/ZK_FacilityEvent_Hospital.msbt.json': [
        ('049_04', [
            (r'Tôi đã đi trước và\s*bỏ khăn giấy mũi', 'Tôi đã tiện tay bỏ sẵn ít khăn giấy lau mũi')
        ]),
        ('053_01', [
            (r'Tôi đã đi trước và\s*bỏ khăn giấy mũi', 'Tôi đã tiện tay bỏ sẵn ít khăn giấy lau mũi')
        ])
    ],
    'TalkNNpc_USen/G3_Ot/Conv/OT_Conv_ZK.msbt.json': [
        ('112', [
            (r'Tôi KHÔNG phát ra âm thanh như vậy', 'Tôi KHÔNG CÓ cái giọng như thế đâu nhé')
        ])
    ],
    'TalkNNpc_USen/B2_Ha/Quest/HA_Quest_CatchFishInsect_Begin.msbt.json': [
        ('023', [
            (r'Ve sầu chắc hẳn phải rất tuyệt vời\s*cơ bụng để sản xuất\s*một âm thanh như thế!',
             r'Ve sầu chắc hẳn phải có cơ bụng khỏe cỡ nào mới phát ra được thứ âm thanh vang rền như thế!')
        ])
    ],
    'TalkSNpc_USen/boa/SP_boa_Spot_WherearenGarden.msbt.json': [
        ('119_02', [
            (r'Việc chăm sóc sân vườn gần như là\s*nhiều niềm vui như chăm sóc Turnip\.', 'Chăm sóc sân vườn cũng mang lại nhiều niềm vui chẳng kém gì chăm sóc củ cải đâu cháu.'),
            (r'trái tim và tâm hồn của bạn để chăm sóc\s*của họ\.', 'hết tâm huyết vào để chăm chút cho chúng.')
        ])
    ],
    'TalkSNpc_USen/ForCafe/Normal_Sitting/SP_CafeSitting_skk.msbt.json': [
        ('011_02', [
            (r'rời xa sự chăm sóc của tôi,', 'rời khỏi tiệm của tôi,')
        ]),
        ('021_01', [
            (r'rời xa sự chăm sóc của tôi,', 'rời khỏi tiệm của tôi,')
        ])
    ],
    'TalkNNpc_USen/G4_An/Free/AN_FreeC_FurnitureP_Genre.msbt.json': [
        ('036', [
            (r'chăm sóc\s*của', 'chăm sóc')
        ])
    ],
    'TalkNNpc_USen/B4_Zk/OneRoom/ZK_FacilityEvent_School.msbt.json': [
        ('107_03', [
            (r'chăm sóc\s*của', 'chăm sóc')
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

print(f"Applied exact targeted fixes to {modified} entries.")
