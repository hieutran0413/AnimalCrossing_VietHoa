import json
import glob
import re
import os

fixes = {
    'TalkNNpc_USen/G1_Fu/OneRoom/FU_Facility_School.msbt.json': [
        ('003_05', [
            (r'Mình phát ra âm thanh như thế nào,\s*(\{TAG:[^}]+\})\?', r'Cậu nghe giọng mình bây giờ thấy thế nào, \1?')
        ])
    ],
    'TalkNNpc_USen/G4_An/React/AN_React_Run.msbt.json': [
        ('004', [
            (r'BÂY GIỜ cậu muốn bắn\s*gió à\?', 'ĐẾN NƯỚC NÀY rồi mà nhóc còn đòi đứng tán gẫu nữa hả?'),
            (r'Cậu có một cái nhìn tức giận\s*(\{TAG:[^}]+\})Bọ cạp đuổi theo cậu!\s*(\{TAG:[^}]+\})Ra khỏi đây ngay!',
             r'Có một con \1bọ cạp trông đằng đằng sát khí đang đuổi sát nút sau lưng nhóc kìa! \2Mau chạy đi!')
        ])
    ],
    'TalkNNpc_USen/G1_Fu/Free/FU_FreeB_Weather.msbt.json': [
        ('101', [
            (r'muốn nhìn lên sự thật\.', 'muốn ngắm nhìn bầu trời sao thực sự.'),
            (r'tối nay chúng mình sẽ có một cái nhìn rõ ràng\.', 'tối nay trời sẽ quang đãng tuyệt đẹp lắm.')
        ])
    ],
    'TalkNNpc_USen/B3_Ko/Free/KO_FreeA_Questions.msbt.json': [
        ('014', [
            (r'Một số người có thể nghĩ cháu có\s*một cái nhìn thực sự mờ mịt về mọi thứ,\s*chọn lọc\s*rác rưởi\.\s*(\{TAG:[^}]+\})\s*Nhưng bác biết rõ hơn',
             r'Người khác có thể nghĩ cháu nhìn đời bằng con mắt quá bi quan khi chọn đống rác rưởi đó. \1Nhưng bác thì biết tỏng rồi')
        ])
    ],
    'TalkSNpc_USen/fox/SP_fox.msbt.json': [
        ('203', [
            (r'các anh em họ có một cái nhìn nữa chứ!', 'các người anh em khác ngắm nghía chiêm ngưỡng với chứ!')
        ])
    ],
    'TalkSNpc_USen/fox/SP_fox_02_Commune.msbt.json': [
        ('021', [
            (r'các anh em họ có một cái nhìn nữa chứ!', 'các người anh em khác ngắm nghía chiêm ngưỡng với chứ!')
        ])
    ],
    'TalkSNpc_USen/otg/SP_otg_HotelGuest.msbt.json': [
        ('102_01', [
            (r'Tiến lên nào\s*và có một cái nhìn gần gũi\.', 'Cứ tự nhiên lại gần ngắm nghía cho kỹ nhé.')
        ])
    ],
    'TalkSNpc_USen/ForCafe/Normal_Sitting/SP_CafeSitting_ows.msbt.json': [
        ('011_11', [
            (r'Chúng ta nên có một cái nhìn đáng yêu về các ngôi sao tối nay', 'Tối nay bầu trời quang đãng thế này chắc chắn sẽ ngắm sao tuyệt đẹp lắm')
        ])
    ],
    'TalkSNpc_USen/mol/SP_mol_Spot_WherearenGarden.msbt.json': [
        ('119_03', [
            (r'Tôi rất vui vì bạn ở đây để chăm sóc\s*của bãi cỏ cũ,\s*nhóc\.\s*(\{TAG:[^}]+\})\s*(\{TAG:[^}]+\})Thấy chưa, tôi giống "xé bãi cỏ của bạn hơn"\s*để xé nát" một anh chàng tốt bụng\.\s*(\{TAG:[^}]+\})\s*(\{TAG:[^}]+\})Phong cảnh\'\s*thực sự không phải là thỏa thuận của tôi\.',
             r'Bác rất mừng vì có nhóc ở đây chăm sóc bãi cỏ này. \1\2Thú thật với nhóc, bác thuộc tuýp "đào nát bét cả bãi cỏ lên" hơn là làm vườn. \3\4Mấy cái trò tỉa tót cây cỏ phong cảnh này chẳng phải sở trường của bác đâu.')
        ])
    ],
    'TalkSNpc_USen/plo/SP_plo_HotelGuest.msbt.json': [
        ('001_01', [
            (r'Đôi cánh của tôi là\s*trong sự chăm sóc của bạn\.', 'Nhờ cả vào bạn chăm sóc đấy nhé.')
        ])
    ],
    'TalkNNpc_USen/G3_Ot/Quest/OT_Quest_LostProperty_Begin.msbt.json': [
        ('024', [
            (r'lấy\s*một cái nhìn gần gũi hơn\.', 'ghé mắt xem cho kỹ hơn mới được.')
        ])
    ],
    'TalkNNpc_USen/B3_Ko/Free/KO_FreeE_Snpc.msbt.json': [
        ('020', [
            (r'lấy một cái\s*nhìn cho chính mình\.', 'tự mình ra ngó qua một chuyến xem sao.')
        ])
    ],
    'TalkFtr_USen/FTR_Chest.msbt.json': [
        ('001', [
            (r'lấy\s*một cái nhìn hé mở nho nhỏ', 'hé mắt nghía trộm một xíu')
        ])
    ],
    'TalkNNpc_USen/G3_Ot/GEvent/OT_GEvent_Countdown.msbt.json': [
        ('008', [
            (r'Một chút của cả hai,\s*Tôi hy vọng!', 'Hy vọng là có một chút của cả hai!')
        ])
    ],
    'TalkNNpc_USen/G3_Ot/GEvent/OT_GEvent_Harvest.msbt.json': [
        ('1011_02', [
            (r'Nếu bạn có một chút\s*của (\{TAG:[^}]+\}), tôi có thể có\s*nó\?', r'Nếu bạn có một ít \1, có thể chia sẻ cho tôi một chút được không?')
        ])
    ],
    'TalkNNpc_USen/B4_Zk/Free/ZK_FreeA_Week.msbt.json': [
        ('103_02', [
            (r'thêm một chút\s*của chữ ký đó (\{TAG:[^}]+\}) gia vị,', r'thêm một chút phong cách mang đậm thương hiệu của \1 này vào,')
        ])
    ],
    'TalkNNpc_USen/B2_Ha/OneRoom/HA_Facility_Restaurant.msbt.json': [
        ('401_04', [
            (r'Tớ sẽ nếm thử một chút\s*của món ăn này\.\s*(\{TAG:[^}]+\})Không ai phải tìm hiểu',
             r'Tớ sẽ nếm thử một miếng của món này xem sao. \1Sẽ chẳng ai biết đâu')
        ])
    ],
    'TalkNNpc_USen/B2_Ha/HotelGuest/HA_HotelGuest.msbt.json': [
        ('571_03', [
            (r'nhiều hơn một vài\s*của những cái đó nằm xung quanh', 'cả đống tất thể thao như thế vứt lăn lóc khắp nơi')
        ])
    ],
    'TalkNNpc_USen/G1_Fu/Conv/FU_Conv_HA.msbt.json': [
        ('014', [
            (r'Một miếng bánh là một chút của thức ăn', 'Miếng bánh là một phần thức ăn nhỏ')
        ])
    ],
    'TalkNNpc_USen/B1_Bo/Free/BO_FreeA_ClothesN.msbt.json': [
        ('011_01', [
            (r'một chút của nước sốt', 'chút nước sốt dính')
        ])
    ],
    'TalkNNpc_USen/G4_An/Free/AN_FreeD_RumorOP_Action.msbt.json': [
        ('115', [
            (r'đi chơi với đủ loại\s*của mọi người\.', 'giao lưu kết bạn với đủ mọi người trên đảo.')
        ])
    ],
    'TalkNNpc_USen/B3_Ko/React/KO_React_Quest_VisitN.msbt.json': [
        ('001', [
            (r'sắp xếp của thứ', 'kiểu chuyện như thế')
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

print(f"Applied wave 3 calque fixes to {modified} entries.")
