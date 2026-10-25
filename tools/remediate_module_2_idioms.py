#!/usr/bin/env python3
import json
import re
import os

TAG_REGEX = re.compile(r'\{TAG:[0-9a-fA-F]+\}')

def get_tags(text):
    return TAG_REGEX.findall(text)

def safe_update_entry(filepath, label, new_dst):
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
            orig_tags = get_tags(orig)
            new_tags = get_tags(new_dst)
            
            if orig_tags != new_tags:
                print(f"TAG MISMATCH in {filepath}::{label}!")
                print(f"  Old tags ({len(orig_tags)}): {orig_tags}")
                print(f"  New tags ({len(new_tags)}): {new_tags}")
                return False
                
            entry['dst'] = new_dst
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

UPDATES = [
    # 1. thay_doi_tam_tri
    ("TalkSNpc_USen/rei/SP_rei_Spot_WherearenGarden.msbt.json", "107",
     '{TAG:0e0028002000040000cd0000}Ồ hô hô? {TAG:0e000a0002000000}Tôi hiểu rồi {TAG:0e006e0000000000}{TAG:0e0028000000040000cd0000}Chà, nếu cậu có đổi ý—lần nữa—thì {TAG:0e0028002500040000cd0000}tôi luôn sẵn sàng phục vụ!'),

    ("TalkSNpc_USen/bey/SP_bey_event.msbt.json", "018",
     '{TAG:0e0028003700040000cd0000}Mọi chuyện đều ổn cả. {TAG:0e000a0002000000}Để tôi báo trước, tôi sẽ nhổ neo ra khơi tầm khoảng {TAG:0e000000030002000100}{TAG:0e005a002500020002cd} {TAG:0e006e001500020002cd}{TAG:0e00000003000200ffff} nếu bạn có đổi ý nhé. {TAG:0e000a0001000000}Nyuk!'),

    ("TalkSNpc_USen/rco/SP_rco_08_Ceremony.msbt.json", "203_01",
     '{TAG:0e0028000200040000cd0000}Dĩ nhiên rồi, dĩ nhiên rồi! {TAG:0e000a0003000000}{TAG:0e0028002900040000cd0000}Các buổi lễ khánh thành\ncông trình rất đặc biệt. Thời hạn tổ chức\nchỉ kéo dài trong vòng một tuần thôi nhé. {TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Hãy cho tôi biết nếu cậu đổi ý\ntrước khi hết thời hạn\năn mừng nhé!'),

    ("TalkSNpc_USen/chy/SP_chy_daily.msbt.json", "109",
     '{TAG:0e0028001a00040000cd0000}{TAG:0e000000020002009600}CÁI GÌ CƠ?! {TAG:0e000a0002000000}{TAG:0e000000020002006400}{TAG:0e0028001000040000cd0000}N-nhưng mà {TAG:0e006e0000000000}{TAG:0e000a00000002002800}nguồn cảm hứng sáng tạo của tôi vừa mới bùng cháy rực rỡ trong tâm trí tôi mà! {TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Thôi không sao. {TAG:0e000a0002000000}{TAG:0e0028000600040000cd0000}Tôi sẽ ở đây nếu bạn có đổi ý nhé.'),

    ("TalkNNpc_USen/B1_Bo/Spot/BO_Spot_Camp_Quest.msbt.json", "009",
     '{TAG:0e0028000b00040000cd0000}Uầy, {TAG:0e000a0002000000}được thôi {TAG:0e006e0000000000}{TAG:0e000a00000002002800}{TAG:0e0028000000040000cd0000}Cứ ới tớ một tiếng nếu cậu đổi ý nhé. Tớ ở đây cả ngày mà. {TAG:0e0028000600040000cd0000}'),

    ("TalkNNpc_USen/G4_An/GEvent/AN_GEvent_BirthdayN_H.msbt.json", "007",
     '{TAG:0e0028000c00040000cd0000}Thế hả? {TAG:0e000a0002000000}Được rồi. {TAG:0e000a00000002002800}{TAG:0e0028000000040000cd0000}Cứ ới chị một tiếng nếu nhóc đổi ý muốn ăn bánh kem nhé.'),

    ("TalkNNpc_USen/G4_An/OneRoom/AN_FacilityEvent_School.msbt.json", "108_03",
     '{TAG:0e0028002500040000cd0000}Nếu nhóc không muốn một bông hoa làm bạn học thì tùy nhóc thôi. {TAG:0e000a00000002002800}{TAG:0e0028000600040000cd0000}Nếu nhóc đổi ý thì tìm chị vào hôm khác nhé.'),

    ("TalkNNpc_USen/G4_An/OneRoom/AN_Spot_WherearenMainField.msbt.json", "312_01",
     '{TAG:0e0028000b00040000cd0000}Gì cơ? {TAG:0e000a0002000000}Chắc không đó? {TAG:0e000a00000002002800}{TAG:0e0028000600040000cd0000}Được thôi. {TAG:0e000a0002000000}Nếu nhóc đổi ý muốn học thì cứ quay lại bảo chị một tiếng nhé!'),

    ("TalkNNpc_USen/G4_An/OneRoom/AN_Spot_WherearenAmiibo.msbt.json", "101_01",
     '{TAG:0e0028002500040000cd0000}Hiểu rồi! {TAG:0e000a0002000000}Cứ ới chị một tiếng nếu nhóc đổi ý nhé, {TAG:0e006e0006000000}.'),

    ("TalkNNpc_USen/G1_Fu/OneRoom/FU_FacilityEvent_Hospital.msbt.json", "019",
     '{TAG:0e0028002400040000cd0000}Được rồi, mình hiểu rồi! {TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000}Nếu cậu có đổi ý thì cứ cho mình biết nhé.'),

    ("TalkNNpc_USen/G3_Ot/OneRoom/OT_FacilityEvent_Restaurant.msbt.json", "109",
     '{TAG:0e0028002500040000cd0000}Tôi hiểu rồi. {TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000}Nếu cưng có đổi ý thì cứ quay lại bất cứ lúc nào nhé.'),

    ("TalkNNpc_USen/G3_Ot/OneRoom/OT_FacilityEvent_Hospital.msbt.json", "019",
     '{TAG:0e0028002500040000cd0000}Tôi hiểu rồi. {TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000}Nếu cưng có đổi ý thì cứ quay lại tìm tôi nhé.'),

    ("TalkNNpc_USen/B4_Zk/Spot/ZK_Spot_Camp_Quest.msbt.json", "009",
     '{TAG:0e0028001800040000cd0000}Ôi chà, không sao cả! {TAG:0e000a00000002002800}{TAG:0e0028000200040000cd0000}Nếu cậu có đổi ý thì cứ cho tôi biết nhé. Cậu biết tìm tôi ở đâu rồi đấy!'),

    ("TalkNNpc_USen/B2_Ha/OneRoom/HA_FacilityEvent_School.msbt.json", "108_02",
     '{TAG:0e0028002500040000cd0000}Nếu cậu không muốn chọn một bông hoa làm bạn học thì tùy cậu thôi. {TAG:0e000a00000002002800}{TAG:0e0028000600040000cd0000}Nếu cậu đổi ý thì cứ tìm tớ vào hôm khác nhé.'),

    ("TalkNNpc_USen/B2_Ha/Spot/HA_Spot_Camp_Invite.msbt.json", "207_01",
     '{TAG:0e0028002500040000cd0000}Được thôi! {TAG:0e000a0002000000}Nếu cậu đổi ý thì cứ tìm tớ trước khi tớ dọn đồ đi nhé, {TAG:0e006e0005000000}.'),

    ("TalkNNpc_USen/B3_Ko/Quest/KO_Quest_VisitN_Trade.msbt.json", "103",
     '{TAG:0e0028002000040000cd0000}Không chịu đổi à? {TAG:0e000a0001000000}Chà, nếu cháu có đổi ý thì món đồ này vẫn nằm đây chờ cháu nhé, {TAG:0e006e0005000000}. {TAG:0e000a0002000000}{TAG:0e0028001400040000cd0000}Khà khà khà!'),

    ("TalkNNpc_USen/B3_Ko/OneRoom/KO_FacilityEvent_School.msbt.json", "108_02",
     '{TAG:0e0028002500040000cd0000}Nếu cháu không muốn một bông hoa làm bạn cùng học thì tùy cháu thôi. {TAG:0e000a00000002002800}{TAG:0e0028000600040000cd0000}Nếu cháu đổi ý thì cứ tìm bác vào hôm khác nhé.'),

    ("TalkNNpc_USen/B3_Ko/Spot/KO_Spot_Camp_Quest.msbt.json", "009",
     '{TAG:0e0028002700040000cd0000}Ồ. Không sao cả. {TAG:0e000a00000002002800}{TAG:0e0028000200040000cd0000}Nếu cháu đổi ý thì cứ bảo bác nhé. Bác sẽ ở đây cả ngày mà, {TAG:0e000a0001000000}{TAG:0e006e0000000000}{TAG:0e006e0005000000}.'),

    ("TalkNNpc_USen/G2_Ge/Free/GE_FreeD_RumorP_Favorite.msbt.json", "101_09",
     '{TAG:0e0028000600040000cd0000}Đừng lo lắng! {TAG:0e000a0003000000}Nhiều người thay đổi ước mơ theo thời gian mà. Vậy {TAG:0e0028002600040000cd0000}giờ cậu muốn trở thành ai nào, {TAG:0e006e0006000000}?'),

    ("TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_Harvest.msbt.json", "1005",
     '{TAG:0e0028000600040000cd0000}Uầy, không sao đâu! {TAG:0e000a00000002002800}{TAG:0e0028001f00040000cd0000}Lời đề nghị vừa rồi hơi bất ngờ một chút. {TAG:0e000a0002000000}Nhưng đó chẳng phải là trở ngại gì với tớ cả {TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028003500040000cd0000}Tớ là bậc thầy biến tấu nguyên liệu mà! {TAG:0e00000004000000}{TAG:0e0028003400040000cd0000}Nhưng cậu biết đấy, nếu cậu ĐỔI Ý muốn chia sẻ chút {TAG:0e008c001a0002000000} quý giá của cậu {TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028001800040000cd0000}thì tớ luôn sẵn sàng chào đón nhé!'),

    ("TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_Harvest.msbt.json", "1012_01",
     '{TAG:0e0028001200040000cd0000}Sao {TAG:0e006e0000000000}{TAG:0e000a0002000000}cũng được. {TAG:0e000a00000002002800}{TAG:0e0028003400040000cd0000}Nhân tiện thì tớ không hề có ý mỉa mai đâu nhé. {TAG:0e000a0002000000}Nhưng tớ hay nghe người ta bảo thế lắm. {TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Dù sao đi nữa, nếu cậu có đổi ý thì cứ cho tớ biết nhé. {TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000}Tớ sẽ đổi cho cậu một nguyên liệu đặc biệt đấy, cậu biết mà!'),

    ("TalkNNpc_USen/G2_Ge/GEvent/GE_GEvent_Easter.msbt.json", "114",
     'Thật á?! {TAG:0e000a0001000000}{TAG:0e0028001500040000cd0000}Tuyệt cú mèo! {TAG:0e000a0001000000}Triển ngay và luôn thôi trước khi cậu đổi ý nào!'),

    # 2. kick_back
    ("TalkNNpc_USen/G4_An/Free/AN_FreeC_FurnitureP_Genre.msbt.json", "999_03",
     '{TAG:0e0028000400040000cd0000}Chị MÊ không gian phòng này quá chừng. {TAG:0e000a0002000000}Chị hoàn toàn có thể hình dung ra cảnh nhóc nằm dài thư giãn ở đây, {TAG:0e006e0005000000}. {TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Thành thật mà nói, chính CHỊ cũng muốn ngả lưng xả hơi ở đây luôn ấy chứ. {TAG:0e000a0002000000}Căn phòng đúng chuẩn điểm nghỉ ngơi lý tưởng, nhóc thấy không?'),

    ("TalkNNpc_USen/G4_An/OneRoom/AN_Spot_WherearenGarden.msbt.json", "020",
     '{TAG:0e0028002500040000cd0000}Hiểu rồi. {TAG:0e000a0002000000}Cứ thoải mái ngả lưng xả hơi thư giãn đi nhé, {TAG:0e0028000600040000cd0000}{TAG:0e000a0001000000}{TAG:0e006e0005000000}.'),

    ("TalkNNpc_USen/B4_Zk/Free/ZK_FreeA_Week.msbt.json", "105_02",
     '{TAG:0e0028003100040000cd0000}Đúng vậy, chẳng có gì sánh bằng việc ngả lưng thảnh thơi và thưởng thức một ly {TAG:0e0087000100020000cd} mát lạnh vào dịp cuối tuần {TAG:0e006e0000000000}'),

    ("TalkNNpc_USen/B3_Ko/Quest/KO_Quest_VisitP_Home.msbt.json", "003",
     '{TAG:0e0028000500040000cd0000}Được rồi, chỗ nào có thể ngả lưng xả hơi gác chân lên được đây hả nhóc, {TAG:0e006e0005000000}?'),

    ("TalkNNpc_USen/G2_Ge/Free/GE_FreeC_FurnitureP_Genre.msbt.json", "026",
     '{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028002500040000cd0000}Món {TAG:0e007d00000002000000} này xinh quá! {TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}Tớ nói thật lòng đấy! {TAG:0e000a0001000000}{TAG:0e0028000600040000cd0000}Được ngả lưng thư giãn trong một căn phòng mát mẻ vào ngày nóng nực chính là chìa khóa để tận hưởng cuộc sống. {TAG:0e00000004000000}Dù tớ là một diva ngôi sao tương lai, {TAG:0e000a0001000000}{TAG:0e0028003600040000cd0000}nhưng tớ cũng đánh giá cao những món đồ thực tế lắm nhé, {TAG:0e006e0006000000}.'),

    ("TalkNNpc_USen/G2_Ge/Spot/GE_Spot_Camp.msbt.json", "101_01",
     '{TAG:0e0028002200040000cd0000}{TAG:0e000a0002000000}Chào cậu! Rất vui được gặp cậu!\n {TAG:0e000a0002000000}Tớ là {TAG:0e006e000a000000}! {TAG:0e0028000600040000cd0000}Cậu sống trên hòn đảo này phải không? {TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Tớ đang đi cắm trại ở đây! Đang tính ngả lưng thư giãn ở đảo {TAG:0e006e0008000000} một chút. {TAG:0e000a0002000000}Đi chơi với tớ khi tớ còn ở đây nhé!'),

    # 3. kiem_tra_ra_check_out
    ("TalkNNpc_USen/G4_An/Free/AN_FreeA_ClothesN.msbt.json", "102_02",
     '{TAG:0e0028003900040000cd0000}Nhóc có muốn biết thế nào là ngầu không? {TAG:0e000a0002000000}{TAG:0e0028001800040000cd0000}Ngắm nghía thử chiếc {TAG:0e007d000500020000cd} của chị đi này. {TAG:0e00000004000000}{TAG:0e0028003500040000cd0000}Ý chị là, làm sao mà không cảm thấy mình là một {TAG:0e006e000f00020000cd} cực ngầu mỗi khi diện chiếc {TAG:0e007d000500020000cd} này chứ?'),

    ("TalkNNpc_USen/G4_An/Free/AN_FreeD_RumorP_Favorite.msbt.json", "105_10",
     '{TAG:0e0028002500040000cd0000}Ừ, đi du lịch đỉnh thật sự luôn. {TAG:0e000a0002000000}Khám phá vùng đất mới, thưởng thức đủ món ăn hoang dã lạ miệng {TAG:0e006e0000000000}{TAG:0e0028003600040000cd0000}Vui dã man. {TAG:0e0028000100040000cd0000}{TAG:0e00000004000000}Nhưng phần chị thích nhất hả? {TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000}Chính là đắm mình vào nhịp sống địa phương, {TAG:0e000a0001000000}và quan sát xem người dân sinh hoạt thường ngày ra sao. {TAG:0e00000004000000}{TAG:0e0028003700040000cd0000}Đó là cách mở mang tầm mắt tuyệt vời nhất. {TAG:0e000a0002000000}Chị thấy rõ ràng chuyến đi giúp chị nhận ra tất cả chúng ta đều có bao nét tương đồng.'),

    ("TalkNNpc_USen/G4_An/Quest/AN_Quest_VisitP_Layout.msbt.json", "001",
     '{TAG:0e0028002900040000cd0000}Này, nhóc có phiền không nếu chị em mình dạo quanh một chút, {TAG:0e006e0005000000}? {TAG:0e000a00000002002800}{TAG:0e0028000200040000cd0000}Chị muốn lượn qua xem thử mấy phòng khác thế nào!'),

    ("TalkNNpc_USen/G4_An/Quest/AN_Quest_VisitN_Begin.msbt.json", "208",
     '{TAG:0e0028003600040000cd0000}Chị rất mong được dẫn nhóc ghé thăm nhà chị đấy, {TAG:0e006e0005000000}.'),

    # 4. hit_the_road
    ("TalkNNpc_USen/B3_Ko/Quest/KO_Quest_VisitP_End.msbt.json", "200_01",
     '{TAG:0e0028002500040000cd0000}Chà, nhà cháu đẹp thật đấy, nhưng bác nghĩ có lẽ bác phải xin phép lên đường về thôi, {TAG:0e006e0006000000}.'),

    ("TalkNNpc_USen/B3_Ko/Spot/KO_Spot_VisitP.msbt.json", "500_01",
     '{TAG:0e0028002500040000cd0000}Chà, nhà cháu đẹp thật đấy, nhưng bác nghĩ có lẽ bác phải xin phép lên đường về thôi, {TAG:0e006e0006000000}.'),

    # 5. take_your_time
    ("TalkNNpc_USen/G1_Fu/HotelGuest/FU_HotelGuest_NoRoom.msbt.json", "042",
     '{TAG:0e0028000600040000cd0000}Có vẻ như bạn đang bận với ai đó lúc này, {TAG:0e000a0002000000}và mình thấy thật áy náy nếu làm phiền thời gian của bạn. {TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Nếu lát nữa rảnh rỗi một mình, bạn cứ bảo mình nhé, {TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000}mình sẽ rất vui lòng nhận lời mời của bạn đấy, {TAG:0e006e0006000000}.'),

    ("TalkNNpc_USen/G1_Fu/Dream/FU_Dream_Field.msbt.json", "004_01",
     '{TAG:0e0028002400040000cd0000}Bạn đã có dịp đi thăm thú hết phần còn lại của hòn đảo chưa, {TAG:0e006e0005000000}? {TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Có đủ mọi ngóc ngách thú vị để khám phá đấy, nên bạn cứ thong thả dạo chơi nhé.'),

    ("TalkNNpc_USen/B3_Ko/Free/KO_FreeA_First01.msbt.json", "040",
     'Dù mưa hay nắng, {TAG:0e000a0002000000}cứ {TAG:0e0028002500040000cd0000}thong thả tản bộ mới là thú vui nhất đời đấy nhóc!'),

    ("TalkNNpc_USen/B3_Ko/Free/KO_FreeA_First02.msbt.json", "040",
     'Dù mưa hay nắng, {TAG:0e000a0002000000}cứ {TAG:0e0028002500040000cd0000}thong thả tản bộ mới là thú vui nhất đời đấy nhóc!'),

    # 6. on_the_fence
    ("TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json", "140",
     "{TAG:0e0028000600040000cd0000}Bác nghe nói hôm qua cháu lượn qua mua sắm ở {TAG:0e000000030002000100}Tiệm Nook's Cranny{TAG:0e00000003000200ffff} nhiều lắm nhé. {TAG:0e0028002600040000cd0000}Đang nhắm món nào đặc biệt hả? {TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Bác hiểu cảm giác {TAG:0e000a0002000000}đắn đo phân vân {TAG:0e000a0002000000}xem có nên {TAG:0e0028002500040000cd0000}chi chuông cho món đồ nào đó không mà, {TAG:0e000a0002000000}{TAG:0e006e0005000000}."),

    # 7. no_sweat & related
    ("TalkNNpc_USen/G3_Ot/Conv/OT_Conv_AN.msbt.json", "206",
     '{TAG:0e0028003700040000cd0000}Cưng nghĩ vậy sao? {TAG:0e000a0002000000}Ờ {TAG:0e0014000200020004cd}{TAG:0e006e0000000000}{TAG:0e000a0002000000}được thôi! {TAG:0e0028000000040002cd0000}{TAG:0e000a0002000000}Tôi có thể gọi "{TAG:0e006e0005000000}" bao nhiêu lần cũng được. {TAG:0e000a0002000000}Chuyện nhỏ như con thỏ ấy mà. {TAG:0e000a0002000000}{TAG:0e00320003000000}{TAG:0e006e0005000000}! {TAG:0e000a0002000000}Đọc trơn tru thuận miệng hết sức! {TAG:0e00000004000000}{TAG:0e0028003300040000cd0000}Thôi nào, {TAG:0e000a0002000000}tôi sẽ đi phối một bộ cánh {TAG:0e006e001f00020000cd} thật lộng lẫy đây. {TAG:0e0028001c00040002cd0000}{TAG:0e000a00000002005000}{TAG:0e0028001400040000cd0000}Hẹn gặp lại cưng ở bữa tiệc nhé, {TAG:0e006e0005000000}! {TAG:0e0028000100040002cd0000}{TAG:0e0028000100040003cd0000}'),

    ("TalkNNpc_USen/B4_Zk/OneRoom/ZK_Facility_Tailor.msbt.json", "001_02",
     '{TAG:0e0028002600040000cd0000}Cậu đang phân vân nên chọn món nào ư? {TAG:0e000a0003000000}{TAG:0e0028002700040000cd0000}Đừng bận tâm quá làm chi. {TAG:0e000a0002000000}Bộ cánh nào khoác lên người cậu trông cũng đẹp rạng ngời cả thôi. {TAG:0e00000004000000}Vậy nên {TAG:0e006e0000000000}sao không rinh hết cả về luôn đi nhỉ? {TAG:0e000a0002000000}{TAG:0e0028000700040000cd0000}Ha HA!'),

    ("TalkNNpc_USen/B4_Zk/OneRoom/ZK_Spot_WherearenMainField.msbt.json", "103_02",
     '{TAG:0e0028002400040000cd0000}Chuyện nhỏ thôi mà. {TAG:0e000a00000002002800}{TAG:0e0028002000040000cd0000}Để dịp khác nhé?'),

    ("TalkNNpc_USen/B2_Ha/Free/HA_FreeA_ClothesP.msbt.json", "017_03",
     '{TAG:0e0028000500040000cd0000}Cậu đang theo đuổi phong cách thể hình {TAG:0e000a0001000000}cực ngầu, lịch lãm và cơ bắp cuồn cuộn với bộ {TAG:0e007d000500020000cd} đấy à? {TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Hợp dáng cậu lắm luôn! {TAG:0e000a0002000000}Tớ cá là cậu có thể mặc bộ này hít đất liền {TAG:0e005a00030002000001} cái mà chẳng tốn lấy một giọt mồ hôi!'),

    ("TalkNNpc_USen/B2_Ha/GEvent/HA_GEvent_Carnival.msbt.json", "001",
     '{TAG:0e0028002400040000cd0000}Này cậu! {TAG:0e000a0002000000}Mọi người hôm nay ai nấy đều hừng hực khí thế thật tuyệt vời đúng không? {TAG:0e000a0002000000}Ai mà chẳng mê Lễ hội Carnival chứ! {TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Năng lượng chạy bộ buổi sáng thường ngày hôm nay không ăn thua đâu. {TAG:0e000a0002000000}Nếu cậu chưa đổ mồ hôi thì coi như chưa quẩy đúng điệu đâu đấy!'),

    ("TalkNNpc_USen/B2_Ha/Quest/HA_Quest_VisitN_Trade.msbt.json", "206",
     '{TAG:0e0028002000040000cd0000}Ồ, nhưng túi đồ của cậu đầy ắp mất rồi. {TAG:0e000a0002000000}{TAG:0e0028003600040000cd0000}Chuẩn luôn—vác túi đồ nặng đi loanh quanh coi như tập cơ chân mỗi ngày! {TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Chuyện nhỏ thôi. {TAG:0e000a0002000000}Ít nhất thì cậu khỏi lo tốn giọt mồ hôi nào cho món này. {TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000}Tớ sẽ gửi qua đường bưu điện cho cậu, rồi đi tập gym đổ mồ hôi tiếp đây!'),

    ("TalkNNpc_USen/B2_Ha/HotelGuest/HA_HotelGuest.msbt.json", "1101_02",
     '{TAG:0e0028002000040000cd0000}Này! {TAG:0e000a0002000000}Cậu tới đây để tham gia buổi tập cấp tốc này đấy hả, {TAG:0e006e0006000000}? {TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Nhớ uống đủ nước và ráng đừng để mồ hôi rơi vãi khắp nơi nhé. {TAG:0e000a00000002002800}Buổi tập này sẽ cực kỳ gắt gao đấy, và bọn tớ đâu muốn khách sạn bị rỉ sét đâu nào.'),

    ("TalkNNpc_USen/B3_Ko/Spot/KO_Spot_VisitP.msbt.json", "216",
     '{TAG:0e0028002000040000cd0000}Cháu không hứng thú với món này à? {TAG:0e000a0001000000}Chà, chẳng sao cả. {TAG:0e000a0001000000}Vậy để bác tiếp tục đi săm soi mấy món đồ khác của cháu nhé. {TAG:0e000a0002000000}{TAG:0e0028001400040000cd0000}Khà khà khà!'),

    ("TalkNNpc_USen/B2_Ha/OneRoom/HA_Facility_Cafe.msbt.json", "024_01",
     '{TAG:0e0028002500040000cd0000}Chuyện nhỏ thôi mà. {TAG:0e000a0002000000}Để lần sau nhé?'),

    # 8. pop_up
    ("TalkNNpc_USen/G2_Ge/Free/GE_FreeE_Snpc.msbt.json", "020",
     'Nếu cậu là người đam mê làm vườn, {TAG:0e000a0002000000}{TAG:0e0028000700040000cd0000}cậu NHẤT ĐỊNH phải ghé qua quầy hàng lưu động của {TAG:0e000000030002000300}Leif{TAG:0e00000003000200ffff} ở quảng trường đấy.\n {TAG:0e0028002000040000cd0000}Chỉ cần nhớ chừa thật nhiều thời gian trò chuyện với cậu ấy nhé. {TAG:0e000a0002000000}{TAG:0e0028000600040000cd0000}Cậu ấy chẳng bao giờ biết vội là gì đâu.\n {TAG:0e0028003200040000cd0000}Dù tớ đã giục cậu ấy, kiểu như, {TAG:0e000a0002000000}cả tỉ lần rồi ấy.'),

    ("String_USen/STR_WherearenFacilityAccessory.msbt.json", "00005",
     '{TAG:0e00320000000400000103cd}tủ kính trưng bày POP'),

    # 9. eyeballs
    ("TalkNNpc_USen/B1_Bo/HotelGuest/BO_HotelGuest_NoRoom.msbt.json", "051_02",
     '{TAG:0e0028001300040000cd0000}Mắt tớ nhìn nhiều sắp mỏi nhừ ra rồi, {TAG:0e000a0001000000}thế mà vẫn còn bao nhiêu cảnh đẹp muốn ngắm trước khi phải về! {TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Lần tới, {TAG:0e000a0001000000}nhất định tớ phải đặt phòng mới được. {TAG:0e000a0002000000}{TAG:0e0028003500040000cd0000}Như thế tớ mới có đủ thời gian cho mắt nghỉ ngơi chứ, {TAG:0e006e0006000000}.'),

    ("TalkNNpc_USen/B1_Bo/HotelGuest/BO_HotelGuest_NoRoom.msbt.json", "1051_02",
     '{TAG:0e0028001300040000cd0000}Mắt tớ nhìn nhiều sắp mỏi nhừ ra rồi, {TAG:0e000a0001000000}thế mà vẫn còn bao nhiêu cảnh đẹp muốn ngắm trước khi phải về! {TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Lần tới, {TAG:0e000a0001000000}nhất định tớ phải đặt phòng mới được. {TAG:0e000a0002000000}{TAG:0e0028003500040000cd0000}Như thế tớ mới có đủ thời gian cho mắt nghỉ ngơi chứ, {TAG:0e006e0006000000}.'),

    ("TalkNNpc_USen/B3_Ko/Quest/KO_Quest_LostProperty_Begin.msbt.json", "204",
     '{TAG:0e0028001200040000cd0000}Bác hiểu rồi. {TAG:0e000a0002000000}Mắt cháu dạo này đang bận để tâm vào việc khác rồi chứ gì. {TAG:0e000a0002000000}{TAG:0e0028000600040000cd0000}Dù sao cũng cảm ơn nhóc nhé.'),

    # 10. AN_Spot_Camp_Quest 002 & 003
    ("TalkNNpc_USen/G4_An/Spot/AN_Spot_Camp_Quest.msbt.json", "002",
     '{TAG:0e0028002000040000cd0000}Đợi đã, cái gì cơ? {TAG:0e000a0002000000}Thật á? {TAG:0e000a00000002002800}\u200b\u200b{TAG:0e0028000200040000cd0000}Đỉnh chóp luôn! {TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Chị chỉ vừa lẩm bẩm buột miệng thôi, {TAG:0e000a0002000000}thế mà nhóc đã xung phong ngay: "Cứ để đó em làm cho!" {TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Nhóc nhiệt tình quá trời quá đất luôn ấy! {TAG:0e000a00000002002800}{TAG:0e0028003400040000cd0000}Nhiệt tình đến mức thực ra chị thấy ngại ghê {TAG:0e000a0002000000}vì lỡ bảo là cần ngay hôm nay {TAG:0e006e0000000000}{TAG:0e0028000100040000cd0000}{TAG:0e00000004000000}Nhóc biết đấy, {TAG:0e000a0002000000}ngày mai chị phải đi rồi, nên là... {TAG:0e006e0000000000}{TAG:0e000a00000002002800}{TAG:0e0028003700040000cd0000}Nếu làm được thì quá tuyệt. {TAG:0e000a0002000000}Nếu không kịp thì chị hoàn toàn hiểu mà, {TAG:0e006e0005000000}.'),

    ("TalkNNpc_USen/G4_An/Spot/AN_Spot_Camp_Quest.msbt.json", "003",
     '{TAG:0e0028002000040000cd0000}Đợi đã, cái gì cơ? {TAG:0e000a0002000000}Thật á? {TAG:0e000a00000002002800}\u200b\u200b{TAG:0e0028000200040000cd0000}Đỉnh chóp luôn! {TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Chị chỉ vừa lẩm bẩm buột miệng thôi, {TAG:0e000a0002000000}thế mà nhóc đã xung phong ngay: "Cứ để đó em làm cho!" {TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Nhóc nhiệt tình quá trời quá đất luôn ấy! {TAG:0e000a00000002002800}{TAG:0e0028003400040000cd0000}Nhiệt tình đến mức thực ra chị thấy ngại ghê {TAG:0e000a0002000000}vì lỡ bảo là cần ngay hôm nay {TAG:0e006e0000000000}{TAG:0e0028000100040000cd0000}{TAG:0e00000004000000}Nhóc biết đấy, {TAG:0e000a0002000000}ngày mai chị phải đi rồi, nên là... {TAG:0e006e0000000000}{TAG:0e000a00000002002800}{TAG:0e0028003700040000cd0000}Nếu nhóc làm được thì quá tuyệt. {TAG:0e000a0002000000}Nếu không kịp thì chị hoàn toàn hiểu mà. {TAG:0e00000004000000}{TAG:0e0028002000040000cd0000}Ồ, nhưng có công thức thì chắc nhóc chế tạo dễ hơn nhiều nhỉ? {TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000}Đây nè nhóc! {TAG:0e000a0002000000}Cầm lấy đi, {TAG:0e006e0005000000}!'),

    # 11. B3_Ko/Quest/KO_Quest_LostProperty_Begin::004
    ("TalkNNpc_USen/B3_Ko/Quest/KO_Quest_LostProperty_Begin.msbt.json", "004",
     '{TAG:0e0028000b00040000cd0000}Bác đang kẹt cứng rồi đây nhóc à {TAG:0e006e0000000000}{TAG:0e000a0004000000}{TAG:0e0028000900040000cd0000}Ý cháu là sao, làm gì có thành ngữ nào như thế á?! {TAG:0e0028001200040000cd0000}Thôi kệ đi, miễn là hợp cảnh, vì cái bác đang tìm đúng là chiếc túi quý giá của bác mà! {TAG:0e000a0002000000}{TAG:0e0028002600040000cd0000}Cháu giúp bác một tay tìm nó được không?'),

    # 12. AN_FacilityEvent_Hospital::049_03
    ("TalkNNpc_USen/G4_An/OneRoom/AN_FacilityEvent_Hospital.msbt.json", "049_03",
     'Chị không nghĩ có vấn đề chấn thương nào mà một miếng {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}băng bó {TAG:0e00000003000200ffff}không giải quyết được đâu. {TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000}Miếng băng bó trong túi đồ của nhóc chắc sẽ giúp được đấy.'),

    # 13. GE_ApproachA_Emoticons::Outraged
    ("TalkNNpc_USen/G2_Ge/Approach/GE_ApproachA_Emoticons.msbt.json", "Outraged",
     '{TAG:0e0028000900040000cd0000}GRRR! Bộ cánh yêu thích nhất của tớ vừa bị dính vết bẩn rồi! {TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0003000000}, cậu sẽ làm gì khi mọi chuyện rơi vào tình cảnh TỆ HẠI NHẤT? {TAG:0e000a0002000000}Chà {TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000900040000cd0000}ĐÂY là cách tớ làm! {TAG:0e00000004000000}Người ta có thể gọi đó là hờn dỗi, nhưng tớ bảo đó là cách tớ tuyên bố với cả thế giới: {TAG:0e0028000900040000cd0000}BỚT XẤU TÍNH LẠI ĐI! {TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Dù sao thì, dùng biểu cảm {TAG:0e000000030002000100}Bực Bội{TAG:0e00000003000200ffff} chắc chắn có thể giúp cậu giải tỏa tâm trạng tốt hơn đấy. {TAG:0e000a0004000000}{TAG:0e0028001500040000cd0000}Thấy chưa? {TAG:0e000a0002000000}Giờ tớ thấy nhẹ nhõm hẳn rồi nè, {TAG:0e006e0006000000}!'),

    # 14. ZK_Spot_Gstore::101
    ("TalkNNpc_USen/B4_Zk/Spot/ZK_Spot_Gstore.msbt.json", "101",
     '{TAG:0e0028002400040000cd0000}Có khi nào cậu tình cờ ghé vào một cửa hàng rồi bất chợt lỡ phải lòng món đồ nào đó chưa?\n {TAG:0e0028001200040000cd0000}Và rồi cậu không thể cưỡng lại được mà phải mua ngay. {TAG:0e000a0004000000}{TAG:0e0028001800040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0005000000}, đó mới là phong cách mua sắm đích thực chứ!'),

    # 15. HA_FreeB_Seasons::005
    ("TalkNNpc_USen/B2_Ha/Free/HA_FreeB_Seasons.msbt.json", "005",
     '{TAG:0e0028002500040000cd0000}Cậu phải cẩn thận kẻo bị cảm lạnh khi chuyển mùa đấy nhé. {TAG:0e00000004000000}{TAG:0e0028003500040000cd0000}Tớ sẽ thử gồng cơ bắp cuồn cuộn lên để dọa cho lũ vi trùng sợ chạy mất dép luôn, {TAG:0e006e0005000000}.'),

    # 16. KO_React_Sad::105
    ("TalkNNpc_USen/B3_Ko/React/KO_React_Sad.msbt.json", "105",
     '{TAG:0e00640001000000}{TAG:0e0028000600040000cd0000}Này, những lời của cháu quý giá với bác lắm đấy. {TAG:0e000a0001000000}Bác chỉ thấy thật nhẹ nhõm vì đã trút được hết gánh nặng trong lòng ra. {TAG:0e000a0002000000}{TAG:0e0028000c00040000cd0000}Phù... {TAG:0e006e0000000000}{TAG:0e0028000100040000cd0000}{TAG:0f0064000100}'),

    # 17. KO_Facility_Hospital::401_04
    ("TalkNNpc_USen/B3_Ko/OneRoom/KO_Facility_Hospital.msbt.json", "401_04",
     '{TAG:0e0014000200020006cd}{TAG:0e0028000c00040000cd0000}Bác thực sự chỉ muốn chuồn khỏi đây ngay thôi {TAG:0e006e0000000000}{TAG:0e000a0002000000}nằm ở đây buồn chán đến phát ốm, chẳng kém gì căn bệnh khiến bác phải vào đây nằm cả!'),

    # 18. KO_Spot_WherearenGarden::003_05
    ("TalkNNpc_USen/B3_Ko/OneRoom/KO_Spot_WherearenGarden.msbt.json", "003_05",
     '{TAG:0e0028000b00040000cd0000}Bác dám chắc là vẫn còn thứ gì đó nằm trong mấy cái thùng kia. {TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Đừng hòng qua mặt được bác. {TAG:0e000a0002000000}Bác muốn mang tất cả ra ngoài này bày biện cơ mà, {TAG:0e006e0006000000}!'),

    # 19. KO_Conv_ZK::011
    ("TalkNNpc_USen/B3_Ko/Conv/KO_Conv_ZK.msbt.json", "011",
     '{TAG:0e0014000300020005cd}{TAG:0e0028000800040000cd0000}Mấy trò hề ngớ ngẩn đó {TAG:0e0014000200020007cd}rốt cuộc là có ý nghĩa gì cơ chứ, {TAG:0e000a0002000000}hả?'),

    # 20. GE_Spot_Museum_Art::001_03
    ("TalkNNpc_USen/G2_Ge/Spot/GE_Spot_Museum_Art.msbt.json", "001_03",
     '{TAG:0e0028003700040000cd0000}Tớ mê ngắm các tác phẩm nghệ thuật lắm, cậu biết không? {TAG:0e000a00000002002800}{TAG:0e0028000300040000cd0000}Đó thực sự là một trong những sở thích lớn nhất đời tớ đấy.\n {TAG:0e0028003900040000cd0000}Nhưng cậu có biết tớ ghét nhất điều gì không? {TAG:0e000a00000002002800}{TAG:0e0028000800040000cd0000}Tớ cực ghét khi có ai đó cứ cố giảng giải cho tớ nghe xem tác phẩm đó có ý nghĩa chính xác là gì.\n {TAG:0e0028001200040000cd0000}Điều thực sự quan trọng là nó gợi lên cảm xúc gì cho TỚ, đúng không nào? {TAG:0e00000004000000}Mà cảm xúc của tớ {TAG:0e000a0001000000}{TAG:0e0028003500040000cd0000}lúc nào cũng ngầu hơn cái gọi là ý nghĩa "thực sự" ấy nhiều, {TAG:0e006e0006000000}.'),

    # 21. SP_ott_Spot_WherearenGarden::017_06
    ("TalkSNpc_USen/ott/SP_ott_Spot_WherearenGarden.msbt.json", "017_06",
     '{TAG:0e0028002000040000cd0000}Không ư? {TAG:0e000a0002000000}Thế thì thiệt cho cậu rồi. {TAG:0e000a00000002002800}\u200b\u200b{TAG:0e0028000000040000cd0000}Nhưng thể nào cậu cũng sẽ quay lại thôi. {TAG:0e000a0002000000}Tôi rành mấy chuyện này quá mà. {TAG:0e000a0002000000}Lên đường mau nào! {TAG:0e000a0001000000}Đi thôi! {TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000}Và nhớ bảo trọng nhé!'),

    # 22. DIALOG_Msg::2450 (make a different selection)
    ("Dialog_USen/DIALOG_Msg.msbt.json", "2450",
     'Không tìm thấy thiết kế nào liên quan đến\nID người sáng tạo {TAG:0e000000030002000100}{TAG:0e008c001100020000cd}{TAG:0e00000003000200ffff}.\nBạn có muốn thực hiện\nlựa chọn khác không?'),
]

succ = 0
for fp, lbl, text in UPDATES:
    if safe_update_entry(fp, lbl, text):
        succ += 1

print(f"\nModule 2 Idioms Remediation: {succ}/{len(UPDATES)} succeeded.")
