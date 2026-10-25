#!/usr/bin/env python3
import json
import re
import os

TAG_REGEX = re.compile(r'\{TAG:[0-9a-fA-F]+\}')

def get_tags(text):
    return TAG_REGEX.findall(text)

def safe_replace(filepath, label, old_sub, new_sub):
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
            if old_sub not in orig:
                print(f"Target substring not found in {filepath}::{label}")
                print(f"  Target: {old_sub}")
                print(f"  Actual: {orig}")
                return False
                
            orig_tags = get_tags(orig)
            modified = orig.replace(old_sub, new_sub)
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

# List of precise targeted remediations for Phase 1
FIXES = [
    # Fair enough
    ("TalkNNpc_USen/G1_Fu/Quest/FU_Quest_VisitN_Trade.msbt.json", "014",
     "Đủ công bằng.", "Cũng phải thôi."),
    ("TalkNNpc_USen/G1_Fu/Quest/FU_Quest_VisitN_Home.msbt.json", "204",
     "Đủ công bằng.", "Cũng phải thôi."),
    ("TalkNNpc_USen/G1_Fu/Spot/FU_Spot_Camp_Invite.msbt.json", "312",
     "Đủ công bằng.", "Cũng phải thôi."),
    ("TalkNNpc_USen/B4_Zk/Spot/ZK_Spot_Camp_Invite.msbt.json", "312",
     "Đủ công bằng.", "Nghe có lý đấy."),

    # Heads up
    ("TalkNNpc_USen/G1_Fu/OneRoom/FU_FacilityEvent_Hospital.msbt.json", "052_03",
     "Bọc\nngẩng đầu lên sau nhé", "Nhớ quấn băng quanh đầu sau nhé"),
    ("TalkNNpc_USen/G3_Ot/Conv/OT_Conv_AN.msbt.json", "016",
     "cho tôi một cái đầu lên", "báo trước cho tôi một tiếng"),
    ("TalkNNpc_USen/G3_Ot/Quest/OT_Quest_LostProperty_Begin.msbt.json", "015",
     "cho tôi một cái đầu lên", "báo trước cho tôi một tiếng"),
    ("TalkNNpc_USen/B3_Ko/Approach/KO_ApproachA_Emoticons.msbt.json", "Nodding",
     "ngẩng đầu lên", "gật đầu"),
    ("TalkNNpc_USen/B3_Ko/Conv/KO_Conv_BO.msbt.json", "001",
     "đầu lên", "báo trước"),

    # Have a blast
    ("TalkSNpc_USen/szo/SP_szo_Spot_WherearenGarden.msbt.json", "119_01",
     "có một vụ nổ", "chơi vui hết mình nhé"),
    ("TalkNNpc_USen/G4_An/GEvent/AN_GEvent_Carnival.msbt.json", "016",
     "có một vụ nổ", "quẩy hết nấc"),
    ("TalkNNpc_USen/G4_An/OneRoom/AN_Spot_WherearenGarden.msbt.json", "114",
     "có một vụ nổ", "chơi vui hết sảy"),
    ("TalkNNpc_USen/B2_Ha/HotelGuest/HA_HotelGuest.msbt.json", "3202_01",
     "có một vụ nổ", "quẩy hết mình"),
    ("TalkNNpc_USen/G2_Ge/Greet/GE_Greet_Field1.msbt.json", "003",
     "có một vụ nổ", "quẩy bung nóc"),
    ("TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_Carnival.msbt.json", "011",
     "có một vụ nổ", "quẩy bung nóc"),
    ("System_USen/OneRoom/OneRoom_ThemeTweet.msbt.json", "0540",
     "có một vụ nổ", "chơi vui hết nấc"),

    # Ring in the new year (Countdown)
    ("TalkSNpc_USen/PublicAnnouncement/SP_PublicAnnouncement_01_Sza.msbt.json", "007_01",
     "rung chuông chào năm mới với mọi người trên hòn đảo này!",
     "cùng mọi người trên đảo hân hoan đón chào năm mới!"),
    ("TalkSNpc_USen/PublicAnnouncement/SP_PublicAnnouncement_01_Sza.msbt.json", "008_12_01",
     "rung chuông chào đón năm mới!",
     "đón chào năm mới nhé!"),
    ("TalkSNpc_USen/PublicAnnouncement/SP_PublicAnnouncement_01_Sza.msbt.json", "008_12_02",
     "rung chuông chào đón năm mới!",
     "đón chào năm mới nhé!"),
    ("TalkSNpc_USen/PublicAnnouncement/SP_PublicAnnouncement_EventStart.msbt.json", "CountdownStart",
     "với chúng tôi cùng rung chuông chào đón năm mới!",
     "cùng chúng tôi đếm ngược đón chào năm mới nào!"),
    ("TalkSNpc_USen/sza/GEvent/SP_sza_GEvent_Countdown.msbt.json", "004",
     "rung chuông chào đón năm mới!",
     "hân hoan đón chào năm mới!"),
    ("TalkSNpc_USen/sza/GEvent/SP_sza_GEvent_Countdown.msbt.json", "038",
     "sẵn sàng rung chuông chào năm mới",
     "sẵn sàng đón chào năm mới"),
    ("TalkNNpc_USen/G4_An/GEvent/AN_GEvent_Countdown.msbt.json", "038",
     "sẵn sàng rung chuông chào năm mới",
     "sẵn sàng đón chào năm mới"),
    ("TalkNNpc_USen/G1_Fu/GEvent/FU_GEvent_Countdown.msbt.json", "008",
     "sẵn sàng rung chuông chào năm mới",
     "sẵn sàng đón chào năm mới"),
    ("TalkNNpc_USen/G3_Ot/Free/OT_FreeE_Event.msbt.json", "020",
     "rung chuông chào một năm mới!",
     "hân hoan đón chào năm mới!"),
    ("TalkNNpc_USen/G3_Ot/GEvent/OT_GEvent_Countdown.msbt.json", "027",
     "rung chuông chào năm mới,",
     "hân hoan đón chào năm mới,"),
    ("TalkNNpc_USen/G3_Ot/GEvent/OT_GEvent_Countdown.msbt.json", "055",
     "Bạn có định rung chuông vào năm mới không đây hả cậu yêu?",
     "Cưng có định đón năm mới ở đây không, cưng ơi?"),
    ("TalkNNpc_USen/B2_Ha/GEvent/HA_GEvent_Countdown.msbt.json", "039",
     "Rung chuông năm mới xa nhà hoàn toàn cảm thấy đó là cách tốt nhất để đi.",
     "Đón năm mới tại nhà đúng là cảm giác tuyệt nhất trần đời."),
    ("TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_Countdown.msbt.json", "021",
     "Rung chuông năm mới thật phong cách tớ RẤT phấn khích,",
     "Đón năm mới thật phong cách làm tớ hào hứng kinh khủng,"),
    ("TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_Countdown.msbt.json", "038",
     "rung chuông mới\nnăm trong hòa bình và yên tĩnh trong nhà!",
     "đón năm mới thật yên bình, thư thả trong nhà!"),
    ("System_USen/NookMilage/NookMilage_List.msbt.json", "011_0",
     "Người rung chuông", "Đại Gia Chịu Chi"),

    # You bet
    ("TalkSNpc_USen/ForCafe/Amiibo/SP_CafeAmiibo_ott.msbt.json", "002_01",
     "Bạn cá đấy!", "Chắc chắn rồi!"),
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeB_Seasons.msbt.json", "104_03",
     "Cậu cá đấy!", "Chuẩn không cần chỉnh luôn!"),
    ("TalkNNpc_USen/B3_Ko/Free/KO_FreeA_AlwaysB.msbt.json", "028",
     "cháu cá là bác\nsẽ cố gắng leo lên nó.", "chắc chắn bác sẽ leo lên bằng được."),

    # You rock
    ("TalkNNpc_USen/G4_An/Free/AN_FreeA_ClothesP.msbt.json", "253",
     "Cậu đá!", "Cậu đỉnh thật đấy!"),
    ("TalkNNpc_USen/G4_An/Free/AN_FreeC_FurnitureP_Genre.msbt.json", "999_03",
     "cậu đá,", "cậu đỉnh thật đấy,"),
    ("TalkNNpc_USen/G4_An/GEvent/AN_GEvent_Carnival.msbt.json", "030",
     "cậu đá,", "cậu đỉnh lắm,"),
    ("TalkNNpc_USen/G4_An/GEvent/AN_GEvent_BirthdayN_H.msbt.json", "022",
     "cậu đá!", "cậu cừ lắm!"),
    ("TalkNNpc_USen/G2_Ge/Free/GE_FreeA_ClothesP.msbt.json", "310",
     "cậu đá,", "cậu đỉnh thật đấy,"),

    # Blown away
    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeA_AlwaysA.msbt.json", "014",
     "bị thổi bay", "choáng ngợp"),
    ("TalkNNpc_USen/G3_Ot/Free/OT_FreeC_FurnitureP_Same.msbt.json", "002",
     "bị thổi bay", "quá đỗi kinh ngạc"),

    # Jelly / bomb / adventure
    ("TalkNNpc_USen/G2_Ge/Free/GE_FreeA_ClothesP.msbt.json", "210",
     "Cậu cá là khi cậu mặc quần áo, {TAG:0e000a0001000000}cậu\ngiống như, {TAG:0e000a0001000000}{TAG:0e0028003300040000cd0000}\"Tớ RẤT sẽ làm\n {TAG:0e006e000a000000} ghen tị!\"\n {TAG:0e0028003a00040000cd0000}Ồ, nó thành công rồi, {TAG:0e006e0006000000}. {TAG:0e000a00000002002800}{TAG:0e0028000f00040000cd0000}Tớ đây\nCÁCH thạch! {TAG:0e00000004000000}{TAG:0e0028002200040000cd0000}Có vẻ như vẻ ngoài của cậu đã vượt quá giới hạn rồi\nmột cuộc phiêu lưu hoành tráng nào đó {TAG:0e006e0000000000}{TAG:0e000a00000002002800}{TAG:0e0028000e00040000cd0000}và tớ muốn\ntrở thành ngôi sao của cuộc phiêu lưu đó!",
     "Tớ cá là lúc diện bộ này, {TAG:0e000a0001000000}cậu\nđã tự nhủ, {TAG:0e000a0001000000}{TAG:0e0028003300040000cd0000}\"Mình PHẢI làm cho\n{TAG:0e006e000a000000} ghen tị mới được!\"\n{TAG:0e0028003a00040000cd0000}Chà, kế hoạch thành công mỹ mãn rồi đấy, {TAG:0e006e0006000000}. {TAG:0e000a00000002002800}{TAG:0e0028000f00040000cd0000}Tớ đang\nghen tị phát hờn lên được đây! {TAG:0e00000004000000}{TAG:0e0028002200040000cd0000}Trông cậu cứ như vừa bước ra từ\nmột chuyến phiêu lưu kỳ vĩ vậy {TAG:0e006e0000000000}{TAG:0e000a00000002002800}{TAG:0e0028000e00040000cd0000}và tớ cũng muốn\ntrở thành ngôi sao của chuyến phiêu lưu đó!"),
    ("TalkNNpc_USen/G2_Ge/Spot/GE_Spot_Camp.msbt.json", "101_03",
     "Nơi này là quả bom! {TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Tớ thật là thạch của mọi người sống ở đây toàn thời gian!",
     "Nơi này đỉnh của chóp luôn! {TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Tớ ghen tị phát hờn với những ai được sống ở đây suốt ngày luôn á!"),

    # Moving right now
    ("TalkNNpc_USen/G2_Ge/Spot/GE_Spot_Camp_Amiibo.msbt.json", "001_01",
     "Tớ đang di chuyển sang phải bây giờ nên không chat được",
     "Tớ đang bận dọn nhà lúc này nên chưa buôn chuyện được"),

    # Save yourselves
    ("TalkNNpc_USen/G4_An/React/AN_React_Run.msbt.json", "006",
     "Lưu cuộc sống của bạn!", "Mau chạy thoát thân đi!"),

    # Your loss
    ("TalkSNpc_USen/ott/SP_ott_Spot_WherearenGarden.msbt.json", "017_06",
     "Sự thua cuộc của bạn.", "Thế thì thiệt cho bạn rồi."),

    # Pascal apple of eye
    ("TalkSNpc_USen/seo/SP_seo_word.msbt.json", "040",
     "{TAG:0e000000030002000100} Một số người là quả táo của bạn mắt. {TAG:0e000a0001000000}Người khác chỉ là miếng bánh trong lòng bạn mặt. {TAG:0e000a0002000000}\u200b\u200bTáo, maaan. Hãy gắn bó với họ. {TAG:0e00000003000200ffff}",
     "{TAG:0e000000030002000100}Có người là bảo bối quý giá trong mắt chú mày. {TAG:0e000a0001000000}Có kẻ lại chỉ như cái bánh ụp thẳng vào mặt chú mày. {TAG:0e000a0002000000}Táo ấy mà, anh em ơi. Hãy trân trọng người quý như quả táo nhé. {TAG:0e00000003000200ffff}"),

    # Tortimer em -> ông
    ("TalkSNpc_USen/ttl/SP_ttl_Spot_WherearenGarden.msbt.json", "005",
     "Em sẽ chỉ ở đây", "Lão sẽ chỉ ở đây"),
    ("TalkSNpc_USen/ttl/SP_ttl_02_Commune.msbt.json", "103",
     "em ghé qua bất cứ khi nào cháu thích, nảy mầm!",
     "cháu cứ ghé qua bất cứ khi nào thích nhé, nhóc con!"),

    # Snowman hard time
    ("TalkObj_USen/OBJ_Snowman.msbt.json", "089",
     "Cơ thể nhỏ bé này đã phải trải qua một thời gian khó khăn đỡ cái đầu to của tôi. Trên Ngoài ra, tôi rất thông minh.",
     "Cái thân hình bé tí xíu này đỡ cái đầu to đùng kể cũng chật vật thật đấy. Nhưng bù lại thì ta thông minh tuyệt đỉnh."),

    # Check out ra ngoài
    ("TalkNNpc_USen/G4_An/Free/AN_FreeA_First01.msbt.json", "013",
     "Đi kiểm tra đi\nra ngoài, {TAG:0e006e0005000000}!",
     "Mau ra ngắm nghía thử xem sao, {TAG:0e006e0005000000}!"),
    ("TalkNNpc_USen/G4_An/Free/AN_FreeA_First02.msbt.json", "013",
     "Đi kiểm tra đi\nra ngoài, {TAG:0e006e0005000000}!",
     "Mau ra ngắm nghía thử xem sao, {TAG:0e006e0005000000}!"),

    # Do you walk in rain -> G4_An
    ("TalkNNpc_USen/G4_An/Greet/AN_Greet_Rain2.msbt.json", "004",
     "Làm\ncậu đi dưới mưa nhiều không?",
     "Cậu hay đi dạo dưới mưa thế à?"),

    # In no time
    ("TalkNNpc_USen/B1_Bo/GEvent/BO_GEvent_ChristmasEve.msbt.json", "113",
     "trong không có thời gian! {TAG:0e000a0001000000}Thật tuyệt vời!",
     "chỉ trong nháy mắt! {TAG:0e000a0001000000}Tuyệt cú mèo luôn!"),

    # Your call
    ("TalkSNpc_USen/mol/SP_mol_FieldTidying.msbt.json", "107",
     "Cuộc gọi của bạn, ông chủ!",
     "Nghe lệnh sếp đấy, sếp ơi!"),
    ("TalkNNpc_USen/B2_Ha/Approach/HA_ApproachE_WelcomeMigrants.msbt.json", "006_02",
     "của cậu, vậy cuộc gọi của cậu.",
     "của cậu, vậy tùy cậu quyết định đấy."),
    ("TalkNNpc_USen/B2_Ha/Approach/HA_ApproachE_WelcomeMigrants.msbt.json", "014",
     "của cậu, vậy cuộc gọi của cậu.",
     "của cậu, vậy tùy cậu quyết định đấy."),
]

success = 0
failed = 0
for filepath, label, old_sub, new_sub in FIXES:
    if safe_replace(filepath, label, old_sub, new_sub):
        success += 1
    else:
        failed += 1

print(f"\nPhase 1 completed: {success} succeeded, {failed} failed.")
