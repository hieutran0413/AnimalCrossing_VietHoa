import os, json, re

TAG_REGEX = re.compile(r'\{TAG:[0-9a-fA-F]+\}')
def get_tags(text):
    return TAG_REGEX.findall(text)

TARGETS = [
    "TalkNNpc_USen/G4_An/GEvent/AN_GEvent_BirthdayN_H.msbt.json",
    "TalkNNpc_USen/G4_An/OneRoom/AN_FacilityEvent_School.msbt.json",
    "TalkNNpc_USen/G4_An/OneRoom/AN_Spot_WherearenMainField.msbt.json",
    "TalkNNpc_USen/G4_An/OneRoom/AN_Spot_WherearenAmiibo.msbt.json",
    "TalkNNpc_USen/G1_Fu/OneRoom/FU_FacilityEvent_Hospital.msbt.json",
    "TalkNNpc_USen/G3_Ot/OneRoom/OT_FacilityEvent_Restaurant.msbt.json",
    "TalkNNpc_USen/G3_Ot/OneRoom/OT_FacilityEvent_Hospital.msbt.json",
    "TalkNNpc_USen/B4_Zk/Spot/ZK_Spot_Camp_Quest.msbt.json",
    "TalkNNpc_USen/B2_Ha/OneRoom/HA_FacilityEvent_School.msbt.json",
    "TalkNNpc_USen/B2_Ha/Spot/HA_Spot_Camp_Invite.msbt.json",
    "TalkNNpc_USen/B3_Ko/Spot/KO_Spot_Camp_Quest.msbt.json",
    "TalkNNpc_USen/G4_An/Spot/AN_Spot_Camp_Quest.msbt.json",
]

base_dir = '/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/translated'
for rel in TARGETS:
    fp = os.path.join(base_dir, rel)
    with open(fp, 'r', encoding='utf-8') as f:
        d = json.load(f)
    changed = False
    for e in d.get('entries', []):
        dst = e.get('dst', '')
        orig_tags = get_tags(dst)
        
        # 1. thay doi tam tri
        new_dst = re.sub(r'thay\s+đổi\s+tâm\s+trí\s+của\s+(bạn|cậu|cháu)', r'đổi ý', dst, flags=re.I)
        new_dst = re.sub(r'thay\s+đổi\s+tâm\s+trí\b', r'đổi ý', new_dst, flags=re.I)
        
        # 2. AN_Spot_Camp_Quest
        if 'cậu là tất cả' in new_dst:
            new_dst = new_dst.replace('cậu là tất cả, {TAG:0e000a0002000000}"Chị sẽ biến điều đó thành hiện thực."', 'nhóc đã xung phong ngay: {TAG:0e000a0002000000}"Cứ để đó em làm cho!"')
        if 'Vậy rad, trong\nthực tế là,' in new_dst:
            new_dst = new_dst.replace('Vậy rad, trong\nthực tế là,', 'Nhiệt tình đến mức thực ra chị thấy ngại ghê,')
        if 'Vậy rad, trong thực tế là,' in new_dst:
            new_dst = new_dst.replace('Vậy rad, trong thực tế là,', 'Nhiệt tình đến mức thực ra chị thấy ngại ghê,')
        if 'Nếu làm được thì tuyệt vời' in new_dst:
            new_dst = new_dst.replace('Nếu làm được thì tuyệt vời', 'Nếu nhóc làm được thì quá tuyệt')
            
        if new_dst != dst:
            mod_tags = get_tags(new_dst)
            if orig_tags != mod_tags:
                print(f"TAG MISMATCH in {rel}::{e.get('label')}!")
            else:
                e['dst'] = new_dst
                changed = True
                print(f"Fixed {rel}::{e.get('label')}")
                
    if changed:
        with open(fp, 'w', encoding='utf-8') as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
