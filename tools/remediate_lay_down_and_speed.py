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
    # K.K. Slider lay down frosty tune
    ("TalkSNpc_USen/tkk/SP_tkk.msbt.json", "023",
     "tại sao tôi không nằm xuống một cái gì đó có thật sao\nlạnh giá đối với cậu?",
     "để tôi gảy tặng cậu một bản nhạc cực ngầu nhé?"),

    # K.K. Slider pickin' up what you're layin' down
    ("TalkSNpc_USen/tkk/SP_tkk_Spot_WherearenGarden.msbt.json", "028",
     "tôi đang tìm hiểu xem cậu là gì\nnằm xuống.",
     "tôi bắt đúng tần số của cậu rồi đấy."),

    # Lazy villager Halloween beats
    ("TalkNNpc_USen/B1_Bo/GEvent/BO_GEvent_Halloween.msbt.json", "103",
     "Chúng tớ hãy nằm xuống một số nhịp điệu ma quái!",
     "Tụi mình cùng thả vài con beat ma quái nào!"),

    # Cranky villager laying down roads
    ("TalkNNpc_USen/B3_Ko/Free/KO_FreeB_ItemP.msbt.json", "009",
     "Có phải bác vừa thấy cháu nằm xuống không\nnhững con đường mới để tăng tốc độ phát triển?",
     "Có phải bác vừa thấy cháu đang lát thêm mấy con đường mới để đẩy nhanh tiến độ phát triển không?"),

    # Tom Nook speed / ceremony
    ("TalkSNpc_USen/rco/SP_rco_08_Ceremony.msbt.json", "113",
     "sẽ là một buổi lễ khác\ntăng tốc độ của cậu ngay bây giờ, hm?",
     "một buổi lễ khác sẽ hợp ý quý khách hơn lúc này sao, hm?"),
    ("TalkSNpc_USen/rco/SP_rco_08_Ceremony.msbt.json", "114",
     "sẽ là một buổi lễ khác\ntăng tốc độ của cậu ngay bây giờ, hm?",
     "một buổi lễ khác sẽ hợp ý quý khách hơn lúc này sao, hm?"),

    # Isabelle up to speed & bet bottom Bell
    ("TalkSNpc_USen/Event/SP_Ceremony.msbt.json", "232",
     "Tôi còn con đường phải đi cho đến khi hoàn toàn đứng vững\nđể tăng tốc, nhưng {TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Bạn có thể cá với Bell phía dưới của bạn rằng tôi sẽ giúp đỡ\nbằng mọi cách tôi có thể!",
     "mình vẫn còn nhiều điều cần học hỏi để bắt kịp công việc, nhưng {TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}mọi người cứ yên tâm tuyệt đối là mình sẽ dốc hết sức hỗ trợ\nbất cứ khi nào có thể nhé!"),

    # Isabelle keeps me up to speed
    ("TalkSNpc_USen/ForCafe/Amiibo/SP_CafeAmiibo_szo.msbt.json", "101_02",
     "cô ấy luôn giúp tôi tăng tốc\nnơi này",
     "cô ấy luôn cập nhật tin tức về nơi này cho tôi"),

    # Sisterly bump temp & first name basis
    ("TalkNNpc_USen/G4_An/Free/AN_FreeD_RumorP_Favorite.msbt.json", "104_05",
     "nên chị va vào nhiệt độ để tăng tốc mọi thứ. {TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Dù sao thì chị cũng gọi tên họ thôi với những người ở sở cứu hỏa trở về nhà.",
     "nên chị vặn nhiệt độ cao vút lên cho nhanh chín. {TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Thành ra ở quê cũ, chị nhẵn mặt với mấy chú lính cứu hỏa luôn ấy chứ."),

    # Wisp makes sense & up to speed
    ("TalkSNpc_USen/gst/SP_gst.msbt.json", "004",
     "À, điều đó có ý nghĩa. {TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000}Chắc là tớ dậy rồi\nđể tăng tốc ngay bây giờ.",
     "À, thảo nào. {TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000}Thế thì tớ hiểu rõ tình hình rồi."),
]

success = 0
failed = 0
for filepath, label, old_text, new_text in FIXES:
    if safe_replace(filepath, label, old_text, new_text):
        success += 1
    else:
        failed += 1

print(f"\nRemediation completed: {success} succeeded, {failed} failed.")
