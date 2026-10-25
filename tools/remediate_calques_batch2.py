#!/usr/bin/env python3
import json
import re
import os

TAG_REGEX = re.compile(r'\{TAG:[0-9a-fA-F]+\}')

def get_tags(text):
    return TAG_REGEX.findall(text)

def safe_replace(filepath, label, old_text, new_text):
    full_path = os.path.join('/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/translated', filepath)
    if not os.path.exists(full_path):
        print(f"File not found: {full_path}")
        return False
        
    with open(full_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    found = False
    for entry in data.get('entries', []):
        if entry.get('label') == label:
            orig = entry.get('dst', '')
            if old_text not in orig:
                print(f"Target text not found in {filepath}::{label}")
                print(f"  Target: {repr(old_text)}")
                print(f"  Actual: {repr(orig)}")
                return False
                
            orig_tags = get_tags(orig)
            modified = orig.replace(old_text, new_text)
            mod_tags = get_tags(modified)
            
            if orig_tags != mod_tags:
                print(f"TAG MISMATCH in {filepath}::{label}!")
                print(f"  Old tags: {orig_tags}")
                print(f"  New tags: {mod_tags}")
                return False
                
            entry['dst'] = modified
            found = True
            break
            
    if found:
        with open(full_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"Successfully updated {filepath}::{label}")
        return True
    else:
        print(f"Label not found: {label} in {filepath}")
        return False

FIXES = [
    ("TalkNNpc_USen/G3_Ot/Quest/OT_Quest_LostProperty_Begin.msbt.json", "015",
     "Vâng, tôi cho là tôi nên ngẩng đầu lên. {TAG:0e000a0002000000}Những thứ này có cách xoay chuyển\ncuối cùng cũng lên",
     "Ừm, tôi nghĩ mình nên để mắt tìm kiếm. {TAG:0e000a0002000000}Rồi đồ thất lạc cũng sẽ sớm xuất hiện thôi"),

    ("TalkSNpc_USen/PublicAnnouncement/SP_PublicAnnouncement_01_Sza.msbt.json", "007_01",
     "rung chuông chào năm mới\nvới mọi người trên hòn đảo này!",
     "cùng mọi người trên đảo hân hoan đón chào năm mới!"),

    ("TalkSNpc_USen/sza/GEvent/SP_sza_GEvent_Countdown.msbt.json", "004",
     "được rung chuông\ntrong năm mới cùng nhau!",
     "cùng nhau hân hoan đón chào năm mới!"),

    ("TalkSNpc_USen/sza/GEvent/SP_sza_GEvent_Countdown.msbt.json", "038",
     "Tôi mong chờ được rung chuông trong cuộc sống mới\nnăm trên {TAG:0e006e0008000000} cùng bạn!",
     "Tôi rất mong chờ được cùng bạn đón chào năm mới trên {TAG:0e006e0008000000}!"),

    ("TalkNNpc_USen/G4_An/GEvent/AN_GEvent_Countdown.msbt.json", "038",
     "nên chị sẽ rung chuông\ntrong năm mới ở nhà.",
     "nên chị sẽ đón năm mới ở nhà luôn cho khỏe."),

    ("TalkNNpc_USen/G1_Fu/GEvent/FU_GEvent_Countdown.msbt.json", "008",
     "sẵn sàng\nrung chuông chào năm mới",
     "sẵn sàng\nđón chào năm mới"),

    ("TalkNNpc_USen/G3_Ot/Free/OT_FreeE_Event.msbt.json", "020",
     "rung chuông chào một năm mới!",
     "hân hoan đón chào năm mới!"),

    ("TalkNNpc_USen/G3_Ot/GEvent/OT_GEvent_Countdown.msbt.json", "027",
     "rung chuông chào năm mới,",
     "hân hoan đón chào năm mới,"),

    ("TalkNNpc_USen/G3_Ot/GEvent/OT_GEvent_Countdown.msbt.json", "055",
     "Bạn có định rung chuông vào năm mới không\nđây hả cậu yêu?",
     "Cưng có định đón năm mới ở đây không hả cưng ơi?"),

    ("TalkNNpc_USen/B2_Ha/GEvent/HA_GEvent_Countdown.msbt.json", "039",
     "Rung chuông năm mới xa nhà\nhoàn toàn cảm thấy đó là cách tốt nhất để đi.",
     "Đón năm mới tại nhà đúng là cảm giác tuyệt nhất trần đời."),

    ("TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_Countdown.msbt.json", "021",
     "Rung chuông năm mới thật phong cách\ntớ RẤT phấn khích,",
     "Đón năm mới thật phong cách làm tớ hào hứng kinh khủng,"),

    # whale on that thing
    ("TalkNNpc_USen/G4_An/GEvent/AN_GEvent_BirthdayP_G.msbt.json", "021",
     "Chị rất nóng lòng được nhìn thấy cậu cá voi trên đó!",
     "Chị rất nóng lòng được thấy nhóc vung gậy đập vỡ cái hình nộm đó đấy!"),

    # little fishy friend
    ("TalkNNpc_USen/G4_An/React/AN_React_Watching_Fish.msbt.json", "011",
     "nhóc cậu cá?",
     "bạn cá nhỏ ơi?"),

    # I bet they'd love it
    ("TalkNNpc_USen/G1_Fu/GEvent/FU_GEvent_BirthdayN_G.msbt.json", "015",
     "Cậu cá {TAG:0e00320007001600080068006500270064000a0073006800650027006400}tình yêu cậu ở lại và\nhãy cùng ăn mừng với tụi mình nhé,",
     "Mình cá là {TAG:0e00320007001600080068006500270064000a0073006800650027006400}sẽ rất thích nếu cậu ở lại ăn mừng cùng tụi mình đấy,"),

    # charming personality
    ("TalkNNpc_USen/G3_Ot/Free/OT_FreeD_RumorOP_Favorite.msbt.json", "150",
     "với sự quyến rũ của bạn\ncá tính, tôi chắc chắn bạn sẽ như vậy\nBạn thân ngay lập tức,",
     "với tính cách đầy lôi cuốn của cưng, tôi tin hai người sẽ thành bạn thân ngay lập tức,"),
]

success = 0
failed = 0
for filepath, label, old_text, new_text in FIXES:
    if safe_replace(filepath, label, old_text, new_text):
        success += 1
    else:
        failed += 1

print(f"\nBatch 2 completed: {success} succeeded, {failed} failed.")
