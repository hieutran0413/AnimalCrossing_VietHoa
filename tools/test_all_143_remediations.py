import json
import re

with open('/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/tools/core_157_items.json', 'r', encoding='utf-8') as f:
    items = json.load(f)

with open('/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/tools/core_keys_to_process.json', 'r', encoding='utf-8') as f:
    keys = json.load(f)

# Complete dictionary of replacements for all 143 items
# key: list of (old_phrase, new_phrase)
R = {}

# --- dig_cherry (23) + ham05 (1) ---
R['TalkSNpc_USen/tkk/SP_tkk.msbt.json::054'] = [('Anh đào.', 'Tôi hiểu mà.')]
R['TalkSNpc_USen/tkk/SP_tkk_Amiibo.msbt.json::302'] = [
    ('Này, anh đào,\nnhưng', 'Này, tôi hiểu thành ý của bạn chứ, nhưng'),
    ('Đừng đổ mồ hôi.', 'Đừng bận tâm nhé.'),
    ('Chúng tôi luôn có thể làm phiền\nmột ngày khác.', 'Chúng ta luôn có thể hòa nhạc vào một dịp khác mà.')
]
R['TalkSNpc_USen/tkk/SP_tkk_HotelGuest.msbt.json::001_01'] = [
    ('Tôi không cảm thấy gì\nnhãn, nhưng anh đào không gian.', 'Mấy cái danh xưng này không hợp với tôi lắm, nhưng không gian ở đây thì tôi kết rồi đấy.'),
    ('Những chuyện như thế này làm tôi bối rối.', 'Những nơi thế này khiến đuôi tôi muốn vẫy tít mù.')
]
R['TalkSNpc_USen/tkkB/SP_tkkB_Spot_WherearenGarden.msbt.json::001'] = [('Anh đào đào, cậu đào?', 'Chỗ này chất lừ luôn, bạn thấy sao?')]
R['TalkSNpc_USen/tkkB/SP_tkkB_Amiibo.msbt.json::101'] = [
    ('Ừ, anh đào\nđó.', 'Ừ, tôi ưng ý\nđấy.'),
    ('Anh làm hết việc cho em\ntrong khi tôi thư giãn? Groovy.', 'Cậu làm hết mọi việc cho tôi\ntrong khi tôi thư giãn? Quá đỉnh.'),
    ('Nghe có vẻ như chuyện đó đã không còn nữa.', 'Kèo này nghe thơm đấy.')
]
R['TalkNNpc_USen/B1_Bo/Free/BO_FreeD_RumorP_Favorite.msbt.json::106_06'] = [
    ('Anh đào {TAG:0e008c000d00020000cd}thế\nnhiều quá, tớ sẽ {TAG:0e0028002200040000cd0000}tra cứu', 'Tớ mê {TAG:0e008c000d00020000cd}nhiều\nquá trời luôn, tớ sẽ {TAG:0e0028002200040000cd0000}tìm hiểu thêm')
]
R['TalkNNpc_USen/B1_Bo/Free/BO_FreeA_ClothesP.msbt.json::101_05'] = [
    ('Anh đào mặc\nnhững thứ tương tự mọi lúc quá.', 'Tớ cũng khoái mặc\nhoài một kiểu đồ này lắm.')
]
R['TalkNNpc_USen/B1_Bo/Free/BO_FreeC_RoomG.msbt.json::001'] = [('Anh đào nhà tớ.', 'Tớ kết nhà cậu rồi đấy.')]
R['TalkNNpc_USen/B1_Bo/GEvent/BO_GEvent_Fireworks.msbt.json::005'] = [('Vì anh đào được nó rồi!"', 'Vì tớ khoái mê ly luôn rồi!"')]
R['TalkNNpc_USen/B1_Bo/Quest/BO_Quest_VisitN_Trade.msbt.json::005'] = [
    ('Nếu có thứ gì đó mà anh đào được,', 'Nếu có món nào mà cậu ưng ý,'),
    ('tớ có thể bán nó\ngửi cậu,', 'tớ có thể để lại nó\ncho cậu,')
]
R['TalkNNpc_USen/B1_Bo/Quest/BO_Quest_Delivery_Give.msbt.json::412'] = [
    ('biết {TAG:0e000a0002000000}gì\nthứ anh đào được!', 'biết {TAG:0e000a0002000000}tớ\nkhoái món gì ghê!')
]
R['TalkNNpc_USen/B1_Bo/Select/BO_Select_Present.msbt.json::512'] = [
    ('Chúng anh đào\ncùng một âm nhạc!', 'Tụi mình chung gu\nâm nhạc ghê!'),
    ('Các cậu âm nhạc ơi!', 'Đôi bạn cùng gu là đây chứ đâu!')
]
R['TalkNNpc_USen/G4_An/Free/AN_FreeD_RumorP_Action.msbt.json::159'] = [
    ('Anh đào được cả đống rồi\ncủa họ', 'Hôm qua nhóc đào được cả đống Gyroid luôn')
]
R['TalkNNpc_USen/G4_An/Free/AN_FreeC_FurnitureP_Theme.msbt.json::999_02'] = [
    ('anh đào được!', 'chị lại siêu khoái gu này đấy nhé!'),
    ('vì chúng chị là cậu.', 'vì chị em mình thân nhau đấy.')
]
R['TalkNNpc_USen/G4_An/React/AN_React_Missing30.msbt.json::003_01'] = [('Anh đào được rồi,', 'Chị khoái nét này rồi đấy,')]
R['TalkNNpc_USen/G4_An/React/AN_React_First_Stranger.msbt.json::511_02'] = [('Anh đào nó rồi!', 'Chị ưng bụng rồi đấy!')]
R['TalkNNpc_USen/B2_Ha/Free/HA_FreeD_RumorOP_Action.msbt.json::159'] = [('khi anh đào cả ngày', 'khi tớ cắm cúi đào bới cả ngày trời')]
R['TalkNNpc_USen/B2_Ha/Free/HA_FreeD_RumorP_Action.msbt.json::105'] = [('thấy anh đào nghêu.', 'thấy cậu hì hục đào nghêu đấy nhé.')]
R['TalkNNpc_USen/B2_Ha/Free/HA_FreeD_RumorP_Action.msbt.json::134'] = [('thấy anh đào sông.', 'thấy cậu đào kênh dẫn nước đấy nhé.')]
R['TalkNNpc_USen/B2_Ha/Free/HA_FreeA_AlwaysA.msbt.json::026'] = [('Khi anh đào hố', 'Mỗi khi tớ dùng xẻng đào hố')]
R['TalkNNpc_USen/B3_Ko/Force/KO_Force_Flea.msbt.json::004'] = [('Anh đào bới rác\nđôi khi,', 'thỉnh thoảng bác cũng có bới rác tìm đồ thật,')]
R['TalkNNpc_USen/B3_Ko/Spot/KO_Spot_Museum_Fossil.msbt.json::003_02'] = [('Khi anh đào lên được', 'khi người ta đào bác lên,')]
R['TalkSys_USen/SYS_Motto.msbt.json::ham05'] = [('Cuộc sống chỉ là một bát anh đào.', 'Cuộc đời tươi đẹp và ngọt ngào biết bao.')]

# --- bailed (17) ---
R['TalkNNpc_USen/G4_An/Free/AN_FreeB_Furniture_Genre.msbt.json::041'] = [
    ('Chị không hiểu tại sao lại có người bảo lãnh\n {TAG:0e00320002000000}{TAG:0e007d00000002000000}.', 'Chị không hiểu sao lại có người lười uống\n{TAG:0e00320002000000}{TAG:0e007d00000002000000} nữa.'),
    ('cậu phải tránh uống nước\nđó,', 'ra ngoài thì phải giữ đủ nước cho cơ thể,')
]
R['TalkNNpc_USen/G4_An/Conv/AN_Conv_GE.msbt.json::011'] = [
    ('TÔI KHÔNG HẤP DẪN!', 'CHỊ ĐÂU CÓ QUÊ MÙA!'),
    ('Cậu phải bảo lãnh chị ra khỏi đây,', 'Nhóc phải cứu nguy cho chị phen này rồi,'),
    ('BẠN làm gì\nnghĩ', 'CẬU thấy')
]
R['TalkNNpc_USen/G4_An/Quest/AN_Quest_CatchFishInsect_End.msbt.json::201'] = [
    ('nếu không nó sẽ được bảo lãnh.', 'nếu không là nó chuồn mất đấy.')
]
R['TalkNNpc_USen/G4_An/Spot/AN_Spot_MysteryTour.msbt.json::009_03'] = [
    ('chúng chị bắt đầu cất cánh', 'chị vừa ngồi yên vị cất cánh'),
    ('chuyến về quê lần này,', 'chuyến đi lần này,'),
    ('nhóc chàng Wilbur đó nếu nhóc ấy có dụng cụ gì cho nhóc mượn nhé, và nhóc chị đã quất sạch cả một cửa hàng!', 'chú Wilbur xem có dụng cụ nào cho mượn không, chú ấy móc ra cả một cửa hàng tạp hóa luôn!'),
    ('đừng như thế chị.', 'đừng có đãng trí như chị.'),
    ('cậu giống chị, cậu có thể bug Wilbur để bảo lãnh cho cậu.', 'nhóc cũng đãng trí như chị, nhóc có thể nhờ chú Wilbur gỡ rối giùm cho.')
]
R['TalkNNpc_USen/G2_Ge/Free/GE_FreeD_RumorP_Action.msbt.json::122'] = [
    ('nghe nói cậu\nđồ nội thất quét và bảo lãnh.', 'nghe tiếng cậu đang hì hục\nkê dọn đồ đạc nên tớ đành chuồn về trước.'),
    ('Tớ muốn được nhìn thấy re-dec của cậu một lần', 'Tớ siêu muốn ghé ngắm diện mạo mới nhà cậu một khi')
]
R['TalkNNpc_USen/G2_Ge/OneRoom/GE_Facility_Hospital.msbt.json::001_05'] = [
    ('Bệnh nhân đó vừa bảo lãnh à?', 'Bệnh nhân đó vừa chuồn mất rồi sao?'),
    ('Chà, danh sách chờ là thế đấy\ncho!', 'Chà, vậy mới cần đến danh sách chờ chứ!')
]
R['TalkNNpc_USen/G2_Ge/React/GE_React_MoveIn.msbt.json::003'] = [
    ('Tớ muốn bảo lãnh việc dọn dẹp và đi nói\nxin chào mọi người.', 'Tớ muốn trốn dọn dẹp để chạy đi chào hỏi\nmọi người ghê.'),
    ('nhìn cũng thật tuyệt vời Ugh!', 'trông thật lộng lẫy nữa... Trời ơi!')
]
for lbl in ['001_03', '101_03', '201_03']:
    R[f'TalkNNpc_USen/G2_Ge/React/GE_React_First_Acquaintance.msbt.json::{lbl}'] = [
        ('Tớ đã bảo lãnh mọi thứ—và mọi người—tớ\nbiết!', 'Tớ đã gác lại hết mọi thứ—và chào tạm biệt\ntất cả mọi người—tớ từng quen biết!'),
        ('Tớ đã di chuyển! Đây! Hiện tại tớ đang sống ở đây!', 'Tớ đã dọn nhà! Tới đây! Giờ tớ sống ở đây rồi nè!'),
        ('Khoảng cách đi bộ từ nhà của cậu!', 'Đi bộ vài bước là sang tới nhà cậu luôn!')
    ]
R['TalkNNpc_USen/G2_Ge/React/GE_React_First_Acquaintance.msbt.json::022'] = [
    ('Đoán xem hiện giờ ai đang sống ở đây? TÔI!', 'Đoán xem ai đang sống ở đây nào? LÀ TỚ ĐÓ!'),
    ('họ đã bảo lãnh Boo.', 'người ta đã chuồn mất tiêu rồi, buồn ghê.')
]
R['TalkNNpc_USen/G2_Ge/React/GE_React_First_Acquaintance.msbt.json::321'] = [
    ('Mấy thằng ngu ở khu cắm trại', 'Một bạn vui tính nào đó ở khu cắm trại'),
    ('được mời\ntớ chuyển đến đây nên tớ, cậu biết đấy,\nchuyển đến đây.', 'rủ tớ chuyển tới đây nên tớ mới\ndọn tới nè.'),
    ('Nhưng họ đã bảo lãnh được rồi!', 'Thế mà bạn ấy lại lặn mất tăm rồi!'),
    ('giờ chúng tớ là hàng xóm rồi!', 'giờ tụi mình là hàng xóm của nhau rồi!'),
    ('Tớ thiiiiink quá', 'Tớ nghĩ là chuẩn luônnn...'),
    ('NHỮNG NGƯỜI BẠN TỐT NHẤT MỚI!', 'BẠN THÂN CHÍ CỐT MỚI TOANH!')
]
R['TalkNNpc_USen/G2_Ge/React/GE_React_First_Acquaintance.msbt.json::322'] = [
    ('Mình đang ở khu cắm trại', 'Hồi tớ ở khu cắm trại'),
    ('có vài người\nIsland Rando nói, "Cậu nên di chuyển\nđây!" Và tớ nói nó nghe hay lắm', 'có một bạn lạ mặt trên đảo bảo, "Cậu nên dọn tới đây đi!" Và tớ thấy ý đó nghe tuyệt cú mèo...'),
    ('Ngoại trừ việc ngẫu nhiên đó lên và bảo lãnh!', 'Thế mà người ta lại bùng kèo lặn mất tăm!'),
    ('Sitch của họ là gì? Họ nghĩ đó là\nhay mời rồi biến mất?', 'Chuyện gì với bạn ấy vậy trời? Tính rủ cho vui mồm rồi biến mất hả?'),
    ('Sitch CỦA BẠN chính là điều đó\ncậu thật tuyệt.', 'cậu thì lúc nào cũng siêu đỉnh.'),
    ('Cùng đi chơi BUNCH nhé!', 'Tụi mình phải đi chơi với nhau THẬT NHIỀU nhé!')
]
R['TalkNNpc_USen/G2_Ge/React/GE_React_First_Stranger.msbt.json::014'] = [
    ('Bây giờ tớ cảm thấy thật kinh tởm', 'Người tớ cứ khó chịu, mệt mỏi sao á...'),
    ('Gross  nghẹt mũi. bleh.', 'Eo ôi, nước mũi tèm lem luôn. Ghê quá.'),
    ('Ai mời\ncó người đến rồi bảo lãnh?', 'Ai lại mời người ta tới rồi chuồn mất tiêu hả trời?'),
    ('Một lần tớ thôi hắt hơi với mọi người', 'Ngay khi tớ dứt cơn hắt xì này đã...')
]
R['TalkNNpc_USen/G2_Ge/React/GE_React_First_Stranger.msbt.json::114'] = [
    ('Bây giờ tớ cảm thấy thật khập khiễng', 'Người tớ cứ khó chịu, mệt mỏi sao á...'),
    ('Gross  nghẹt mũi. bleh.', 'Eo ôi, nước mũi tèm lem luôn. Ghê quá.'),
    ('người mời tớ đã bảo lãnh!', 'người mời tớ lại chuồn mất tiêu rồi!'),
    ('Cậu nên đi nằm xuống', 'Tớ phải đi nằm nghỉ chút đây...')
]
R['TalkNNpc_USen/G2_Ge/React/GE_React_First_Stranger.msbt.json::214'] = [
    ('Bây giờ tớ cảm thấy thật tệ', 'Người tớ cứ khó chịu, mệt mỏi sao á...'),
    ('Gross  nghẹt mũi. bleh.', 'Eo ôi, nước mũi tèm lem luôn. Ghê quá.'),
    ('Hồi tớ đi cắm trại ở đây\nđược mời chuyển tới đây. tớ đã tìm ra\nnó sẽ rất vui.', 'Hồi tớ đi cắm trại ở đây thì được mời chuyển tới. Tớ nghĩ chắc sẽ vui lắm.'),
    ('Nhưng người mời tớ thì không\nsống ở đây nữa! {TAG:0e00000004000000}Ai làm thế? Ai mời\ncó người đến rồi bảo lãnh?', 'Thế mà người rủ tớ lại chẳng còn sống ở đây nữa! {TAG:0e00000004000000}Ai lại làm thế cơ chứ? Ai lại mời người ta tới rồi chuồn mất tiêu hả trời?'),
    ('Một khi tớ đã hết hắt hơi', 'Ngay khi tớ dứt cơn hắt xì này đã...')
]
R['TalkNNpc_USen/G2_Ge/Spot/GE_Spot_VisitP.msbt.json::403'] = [
    ('Thế thì tớ nên\nhoàn toàn được bảo lãnh!', 'Thế thì tớ xin phép chuồn về trước để cậu làm việc nhé!')
]

# --- wrap_head, square, no_sweat, couch_potato, thin_ice, in_shoes, burn_bridge, wet_behind_ears, flat_tire, thang_ngu, right_as_rain ---
R['TalkSNpc_USen/mka/SP_mka_HotelGuest.msbt.json::001_01'] = [
    ('tôi vẫn còn\nquấn đầu của tôi xung quanh nó.', 'tôi vẫn chưa dám tin vào mắt mình luôn đấy.'),
    ('Điều tôi biết là tôi thích nó!', 'Điều duy nhất tôi biết chắc là tôi thích mê nơi này!')
]
R['TalkSNpc_USen/otg/SP_otg_10_WherearenEvent_Party.msbt.json::120'] = [
    ('Thật khó để tôi quấn đầu\nxung quanh việc chúng tôi bận rộn như thế nào.', 'Tôi không thể ngờ nổi là chúng ta lại bận rộn đến mức này luôn đấy.'),
    ('công việc ở nhà trong kỳ nghỉ vẫn tiếp tục đến!', 'các đơn hàng thiết kế nhà nghỉ dưỡng cứ tới tấp bay về!'),
    ('Bạn sẽ không thấy tôi phàn nàn đâu!', 'Bận thế này thì chẳng ai nỡ phàn nàn câu nào đâu!')
]
R['TalkNNpc_USen/G3_Ot/Quest/OT_Quest_Delivery_Cloth.msbt.json::214'] = [
    ('Tôi không thể quấn đầu quanh mình\ntưởng rằng {TAG:0e0073000100020001cd} có được điều này\ncho tôi', 'Tôi thực sự không thể tin nổi là {TAG:0e0073000100020001cd} lại mua món này\ntặng mình đấy...')
]
R['TalkNNpc_USen/G2_Ge/Free/GE_FreeD_RumorN1.msbt.json::013_01'] = [
    ('đang di chuyển\nsáng mai! Tớ thậm chí không thể quấn đầu\ntớ xung quanh nó!', 'sẽ dọn nhà đi\nvào sáng mai! Tớ còn chưa kịp định thần\nlại luôn ấy!'),
    ('Tớ phải nắm bắt được, cậu biết không? Đã đến lúc ủng hộ quyết định của {TAG:0e0032000700100006006800690073000600680065007200} với chính tớ tốt nhất\nThái độ GO TEAM!', 'Phải sốc lại tinh thần thôi, cậu biết mà? Đã đến lúc ủng hộ quyết định của bạn ấy với tinh thần CỐ LÊN rực lửa nhất của tớ rồi!')
]
R['TalkSNpc_USen/rco/SP_rco_14_CoordinateNpcHouse.msbt.json::022'] = [
    ('chúng tôi đã có hình vuông bên ngoài,', 'chúng ta đã thu xếp xong xuôi phần ngoại thất rồi,')
]
R['TalkSNpc_USen/spn/SP_spn_Spot_WherearenGarden.msbt.json::110'] = [
    ('Tôi chắc chắn là may mắn\nđể có bạn trong góc của tôi. Phạt góc mà\nnày, không chỉ dành cho hình vuông.', 'Tôi thật may mắn khi có bạn luôn kề vai sát cánh ủng hộ. Có bạn đồng hành thế này ấm áp hơn nhiều chứ bộ.')
]
R['TalkNNpc_USen/G4_An/Quest/AN_Quest_Delivery_After.msbt.json::405'] = [
    ('Ra khỏi đây', 'Đùa nhau à?!'),
    ('Mọi thứ có thể là hình vuông ở giữa\nnhóc và {TAG:0e0073000100020000cd}, {TAG:0e000a0002000000}{TAG:0e0028000800040000cd0000}nhưng nhóc\nvà chị đang ở trên băng mỏng,', 'Chuyện giữa {TAG:0e0073000100020000cd} với chị có thể đã huề cả làng,{TAG:0e000a0002000000}{TAG:0e0028000800040000cd0000} nhưng giữa nhóc với chị thì nhóc đang đùa với lửa đấy,')
]
R['TalkNNpc_USen/B4_Zk/Approach/ZK_ApproachB_NickName.msbt.json::108'] = [
    ('Trở lại hình vuông một.', 'Lại quay về vạch xuất phát rồi.')
]
R['TalkNNpc_USen/B3_Ko/Quest/KO_Quest_CatchFishInsect_End.msbt.json::044'] = [
    ('Đây là một chút gì đó có thể giúp ích\nđưa chúng ta trở lại hình vuông.', 'Đây là chút quà mọn coi như để chú cháu mình huề nhau nhé.')
]
R['TalkNNpc_USen/B1_Bo/Free/BO_FreeD_RumorP_Favorite.msbt.json::107_09'] = [
    ('Không có mồ hôi!', 'Không sao đâu nè!'),
    ('Chúng tớ sẽ tìm ra nó,\nvà cả hai chúng tớ sẽ thật gọn gàng\ncác cậu ơi,', 'Tụi mình sẽ cùng tìm ra thôi, rồi cả hai đứa mình sẽ trở thành những người thật tuyệt vời,')
]
R['TalkNNpc_USen/B1_Bo/Quest/BO_Quest_CatchFishInsect_End.msbt.json::027'] = [
    ('Không có mồ hôi.', 'Không sao đâu nè.')
]
R['TalkNNpc_USen/B2_Ha/Approach/HA_ApproachC_Trade.msbt.json::401'] = [
    ('Không có mồ hôi,', 'Đừng bận tâm nhé,')
]
R['TalkNNpc_USen/G2_Ge/Quest/GE_Quest_CatchFishInsect_End.msbt.json::026'] = [
    ('Không có mồ hôi,', 'Không sao đâu nè,')
]
R['TalkNNpc_USen/G4_An/Free/AN_FreeB_Weather.msbt.json::013_03'] = [
    ('và làm cái việc như khoai tây đi văng của chị!', 'rồi tót về nhà nằm ườn lười biếng trên sô-pha xả hơi!')
]
R['TalkNNpc_USen/G3_Ot/Free/OT_FreeA_Questions.msbt.json::007'] = [
    ('chạm vào khoai tây đi văng bên trong của chúng tôi.', 'nuông chiều sự lười biếng xả hơi của bản thân đấy.')
]
R['TalkNNpc_USen/G3_Ot/Force/OT_Force_Megaphone.msbt.json::002'] = [
    ('"bình thường\nâm lượng nói" và {TAG:0e000a0002000000}"trên băng mỏng."', '"âm lượng nói chuyện vừa phải" và "đang đùa với lửa" đấy nhé.')
]
R['TalkNNpc_USen/G3_Ot/Approach/OT_ApproachC_Want.msbt.json::106'] = [
    ('nếu tôi\nđã ở trong đôi giày của bạn.', 'nếu ở vào vị trí của bạn, tôi cũng chẳng nỡ bán món đồ của mình đâu.')
]
R['TalkNNpc_USen/G1_Fu/Spot/FU_Spot_Camp_Invite.msbt.json::411'] = [
    ('Mình ghét phải đốt cây cầu của mình ở đây bởi\nlàm phiền Văn phòng Dân cư của bạn', 'Mình không muốn làm mất lòng mọi người ở đây khi cứ\nlàm phiền Văn phòng Dân cư quá nhiều lần đâu')
]
R['TalkSNpc_USen/bey/SP_bey_daily.msbt.json::154'] = [
    ('Sẽ cực kỳ thú vị ngay cả khi bạn\nsau tai vẫn còn ướt. {TAG:0e000a0002000000}Thêm bạn nữa\ncó thể gặp phải một số swag.', 'Sẽ cực kỳ vui nhộn ngay cả khi bạn mới là tấm chiếu mới vào nghề câu cá đấy. {TAG:0e000a0002000000}Lại còn có cơ hội rinh về cả đống quà độc quyền nữa chứ.')
]
R['TalkNNpc_USen/G4_An/React/AN_React_First_Acquaintance.msbt.json::321'] = [
    ('Ngoại trừ bây giờ lốp xẹp đã mời chị không sống ở đây nữa!', 'Ngoại trừ việc kẻ cà chớn đã mời chị chuyển tới đây thì nay lại chẳng còn sống ở đảo này nữa rồi!')
]
R['TalkNNpc_USen/B3_Ko/OneRoom/KO_FacilityEvent_Hospital.msbt.json::052_01'] = [
    ('dùng cái đó đi, đầu óc cháu sẽ ổn thôi\nnhư mưa ngay lập tức,', 'Dùng cái đó đi, đầu óc cháu sẽ khỏe khoắn, tỉnh táo trở lại ngay lập tức thôi,')
]
R['TalkNNpc_USen/B3_Ko/OneRoom/KO_FacilityEvent_Hospital.msbt.json::052_02'] = [
    ('Mặc cái đó vào là đầu cháu sẽ nổ tung\nngay như mưa ngay lập tức!', 'Đeo cái đó vào là đầu óc cháu sẽ khỏe khoắn, tỉnh táo trở lại ngay lập tức thôi!')
]
R['TalkNNpc_USen/B3_Ko/OneRoom/KO_FacilityEvent_Hospital.msbt.json::052_03'] = [
    ('Dùng cái đó đi, đầu óc cháu sẽ ổn thôi\nnhư mưa ngay lập tức,', 'Dùng cái đó đi, đầu óc cháu sẽ khỏe khoắn, tỉnh táo trở lại ngay lập tức thôi,')
]

# --- toi_ay & toi_chang (31 items) ---
R['TalkSNpc_USen/owl/SP_owl_30_CafeEvent.msbt.json::002'] = [
    ('có vẻ như tôi ấy đã đóng cửa rồi\nlên cửa hàng, và không ai xuất hiện\nbiết tôi ấy đã đi đâu.', 'có vẻ như bác ấy đã đóng cửa tiệm rồi, và chẳng ai biết bác ấy đã đi đâu cả.'),
    ('Brewster tích cực vượt qua\nGyroid,', 'Brewster mê mẩn Gyroid,')
]
R['TalkSNpc_USen/owl/SP_owl_30_CafeEvent.msbt.json::004_01'] = [
    ('Nếu tìm được tôi ấy, {TAG:0e000a0001000000}hãy nói với tôi ấy là tôi muốn\ntôi ấy đến', 'Nếu tìm được bác ấy, {TAG:0e000a0001000000}hãy nói với bác ấy là tôi muốn\nbác ấy đến')
]
R['TalkSNpc_USen/owl/SP_owl_30_CafeEvent.msbt.json::004_02'] = [
    ('Nếu tìm được tôi ấy, {TAG:0e000a0001000000}hãy nói với tôi ấy là tôi muốn\ntôi ấy đến', 'Nếu tìm được bác ấy, {TAG:0e000a0001000000}hãy nói với bác ấy là tôi muốn\nbác ấy đến')
]
R['TalkSNpc_USen/owl/SP_owl_30_CafeEvent.msbt.json::005'] = [
    ('chuyến lưu diễn của tôi ấy.', 'chuyến du ngoạn của bác ấy.')
]
R['TalkSNpc_USen/owl/SP_owl_30_CafeEvent.msbt.json::011_a'] = [
    ('Đúng, mình đã tìm thấy tôi ấy.', 'Đúng vậy, mình đã tìm thấy bác ấy.')
]
R['TalkSNpc_USen/owl/SP_owl_30_CafeEvent.msbt.json::012'] = [
    ('Tôi ấy đã nói gì thế?', 'Bác ấy đã nói gì thế?')
]
R['TalkSNpc_USen/owl/SP_owl_30_CafeEvent.msbt.json::012_a'] = [
    ('Tôi ấy nói, "Mình nghe thấy bạn."', 'Bác ấy nói: "Tôi nghe rồi."')
]
R['TalkSNpc_USen/owl/SP_owl_30_CafeEvent.msbt.json::012_b'] = [
    ('Tôi ấy nói: "Mình hiểu rồi!."', 'Bác ấy nói: "Tôi hiểu rồi."')
]
R['TalkSNpc_USen/owl/SP_owl_30_CafeEvent.msbt.json::013'] = [
    ('Đó Brewster là một người đúng giờ và\ntôi chàng chính xác, vì vậy tôi hy vọng tôi ấy sẽ\nlập tức tới đây.', 'Brewster là một người bạn đúng giờ và vô cùng cẩn trọng, nên tôi tin bác ấy sẽ sớm có mặt ở đây thôi.')
]
R['TalkSNpc_USen/owl/SP_owl_30_CafeEvent.msbt.json::014'] = [
    ('sự xuất hiện của tôi ấy ngay lập tức!', 'sự xuất hiện của bác ấy ngay lập tức!')
]
R['TalkSNpc_USen/owl/SP_owl_Comment_Fish.msbt.json::Fish_02216'] = [
    ('màu sắc của nam giới\ntrở nên sôi động nhất khi tôi ấy\nđang cố gắng thu hút bạn tình!', 'màu sắc của con đực trở nên rực rỡ nhất khi nó đang cố gắng thu hút bạn tình!')
]
R['TalkSNpc_USen/owl/SP_owl_Comment_Insect.msbt.json::Insect_02257'] = [
    ('chỉ có tôi con đực\nphát ra âm thanh đặc biệt đó!', 'chỉ có con đực mới phát ra âm thanh đặc biệt đó!')
]
R['TalkSNpc_USen/owl/SP_owl_Comment_Insect.msbt.json::Insect_02258'] = [
    ('khi tôi ấy cố gắng thu hút\nmột người phụ nữ!', 'khi nó cố gắng thu hút con cái!')
]
R['TalkSNpc_USen/alw/SP_alw_Spot_WherearenGarden.msbt.json::119_04'] = [
    ('nhìn thấy tôi ấy làm việc', 'nhìn thấy anh ấy làm việc')
]
R['TalkSNpc_USen/alw/SP_alw_HotelGuest.msbt.json::201_01'] = [
    ('thực ra tôi không thể khiến tôi ấy dừng lại\nđang nói về nó. Tôi nghĩ tôi ấy thích', 'thực ra tôi không thể ngăn anh ấy ngừng nói về căn phòng này. Tôi nghĩ anh ấy thích')
]
R['TalkSNpc_USen/alw/SP_alw_HotelGuest.msbt.json::201_02'] = [
    ('thực ra tôi không thể khiến tôi ấy dừng lại\nđang nói về nó. Tôi nghĩ tôi ấy thích', 'thực ra tôi không thể ngăn anh ấy ngừng nói về căn phòng này. Tôi nghĩ anh ấy thích')
]
R['TalkSNpc_USen/alw/SP_alw_HotelGuest.msbt.json::201_03'] = [
    ('thực ra tôi không thể khiến tôi ấy dừng lại\nđang nói về nó. Tôi nghĩ tôi ấy thích', 'thực ra tôi không thể ngăn anh ấy ngừng nói về căn phòng này. Tôi nghĩ anh ấy thích')
]
R['TalkSNpc_USen/alw/GEvent/SP_alw_GEvent_JuneBride.msbt.json::010_02'] = [
    ('khi tôi ấy hoàn thành', 'khi anh ấy hoàn thành')
]
R['TalkSNpc_USen/alw/GEvent/SP_alw_GEvent_JuneBride.msbt.json::016'] = [
    ('tôi chàng khéo léo của tôi  Cy-Guy đã làm một số đồ nội thất MỚI! Không phải tôi ấy là nhất sao?', 'anh xã khéo tay của tôi, Cy-Guy đã làm ra vài món đồ nội thất MỚI đấy! Anh ấy đỉnh nhất quả đất đúng không?')
]
R['TalkSNpc_USen/alw/GEvent/SP_alw_GEvent_JuneBride.msbt.json::016_pl'] = [
    ('tôi chàng khéo léo của tôi  Cy-Guy đã làm một số đồ nội thất MỚI! Không phải tôi ấy là nhất sao?', 'anh xã khéo tay của tôi, Cy-Guy đã làm ra vài món đồ nội thất MỚI đấy! Anh ấy đỉnh nhất quả đất đúng không?')
]
R['TalkSNpc_USen/alw/GEvent/SP_alw_GEvent_JuneBride.msbt.json::053'] = [
    ('giúp tôi ấy thực hiện nó', 'giúp anh ấy thực hiện nó')
]
R['TalkSNpc_USen/alw/GEvent/SP_alw_GEvent_JuneBride.msbt.json::053_01'] = [
    ('giúp tôi ấy thực hiện nó', 'giúp anh ấy thực hiện nó')
]
R['TalkSNpc_USen/gul/SP_gul.msbt.json::011'] = [
    ('tôi chàng may mắn!', 'anh chàng may mắn!')
]
R['TalkSNpc_USen/gul/SP_gul.msbt.json::103'] = [
    ('tôi chàng may mắn!', 'anh chàng may mắn!')
]
R['TalkSNpc_USen/owl/SP_owl_Comment_DiveFish.msbt.json::DiveFish_02845'] = [
    ('tôi chàng nhỏ bé này', 'chú ốc nhỏ bé này')
]
for lbl in ['00180', '00181', '00182']:
    R[f'TalkSNpc_USen/owl/SP_owl_Comment_Fossil.msbt.json::Fossil_{lbl}'] = [
        ('tôi chàng to lớn', 'chàng khủng long to lớn')
    ]
for lbl in ['00216', '00217', '00218', '00219', '00220', '07251']:
    R[f'TalkSNpc_USen/owl/SP_owl_Comment_Fossil.msbt.json::Fossil_{lbl}'] = [
        ('Tôi chàng mập mạp này', 'Chàng khủng long hộ pháp này')
    ]

# --- swag (17), fab (17), cray (2), rando (2), sitch (0 - done), nada (2), lotsa (1), peeps (1), skitter (1) ---
R['TalkSNpc_USen/bey/SP_bey_event.msbt.json::004'] = [
    ('Muốn lên mạng\ncho mình một ít swag cho', 'Muốn đổi điểm lấy vài món quà độc quyền cho')
]
R['TalkNNpc_USen/B4_Zk/Free/ZK_FreeG_Visitor.msbt.json::028'] = [
    ('Con cá đó\ncó nhiều swag hơn 99 phần trăm\nnhững người sống trên đất liền mà tôi biết!', 'Con cá đó toát lên thần thái chất chơi hơn 99% những người sống trên đất liền mà tôi biết đấy!')
]
R['TalkNNpc_USen/B4_Zk/Free/ZK_FreeA_Week.msbt.json::103_01'] = [
    ('Việc tham dự là tùy chọn— nhưng swag là bắt buộc!', 'Tham dự thì tùy ý—nhưng phong cách đỉnh chóp là bắt buộc đấy!')
]
R['TalkNNpc_USen/B4_Zk/GEvent/ZK_GEvent_ChristmasEve.msbt.json::155_01'] = [
    ('Cậu là SWAG LEGEND', 'Cậu đúng là HUYỀN THOẠI ĐẲNG CẤP')
]
R['TalkNNpc_USen/B4_Zk/GEvent/ZK_GEvent_BirthdayN_H.msbt.json::005'] = [
    ('tôi không có bất kỳ swag cho cậu.', 'tôi chưa kịp chuẩn bị món quà lưu niệm nào cho cậu.'),
    ('cậu hy vọng tin tốt là cậu có cho tôi một ít không?', 'tôi hy vọng tin mừng là cậu có quà cho tôi chứ?')
]
R['TalkNNpc_USen/B4_Zk/GEvent/ZK_GEvent_Halloween.msbt.json::003_01'] = [
    ('không thể để cậu rời đi mà không có bất kỳ swag nào.', 'không thể để cậu ra về tay không mà chẳng có chút quà nào được.')
]
R['TalkNNpc_USen/B4_Zk/Quest/ZK_Quest_CatchFishInsect_Begin.msbt.json::023'] = [
    ('nghiên cứu swag của nó.', 'học hỏi thần thái chất lừ của nó.')
]
R['TalkNNpc_USen/B4_Zk/Quest/ZK_Quest_VisitN_End.msbt.json::100'] = [
    ('như một biểu tượng cho swag của tôi,', 'như một món quà kỷ niệm mang phong cách của tôi,')
]
R['TalkNNpc_USen/B4_Zk/Select/ZK_Select_General.msbt.json::007_03'] = [
    ('Hãy nhìn vào tất cả những thứ swag đó!', 'Hãy ngắm nhìn phong cách đỉnh cao đó xem!')
]
R['TalkNNpc_USen/B4_Zk/OneRoom/ZK_Spot_WherearenGarden.msbt.json::003_02'] = [
    ('sân này có swag,', 'khu sân vườn này chất lừ,')
]
R['TalkNNpc_USen/B4_Zk/HotelGuest/ZK_HotelGuest.msbt.json::1201_03'] = [
    ('thêm một chút swag vào phòng của tôi.', 'thêm chút phong cách sang chảnh vào phòng của tôi.')
]
R['TalkNNpc_USen/B4_Zk/HotelGuest/ZK_HotelGuest.msbt.json::2201_01'] = [
    ('căn phòng này có một số swag nghiêm túc.', 'căn phòng này toát lên vẻ sang trọng đẳng cấp thực sự.')
]
R['TalkNNpc_USen/B4_Zk/React/ZK_React_Cooking.msbt.json::033'] = [
    ('món ăn với món swag bổ sung đó.', 'món ăn với hương vị đẳng cấp hơn hẳn.')
]
R['TalkNNpc_USen/B4_Zk/React/ZK_React_DIY.msbt.json::034'] = [
    ('nó bổ sung thêm một chút swag', 'nó tăng thêm phần tinh tế')
]
R['TalkNNpc_USen/B4_Zk/React/ZK_React_DIY.msbt.json::041'] = [
    ('nó bổ sung thêm một chút swag', 'nó tăng thêm phần tinh tế')
]
R['TalkNNpc_USen/B4_Zk/React/ZK_React_GEvent_Christmas.msbt.json::002_01'] = [
    ('với swag bổ sung.', 'với phong cách chất lừ hơn.')
]
R['TalkNNpc_USen/B2_Ha/Free/HA_FreeF_CatchFishFes.msbt.json::004'] = [
    ('nhận một số swag!', 'rinh về chiến lợi phẩm xịn xò!')
]

# fab
R['TalkNNpc_USen/B1_Bo/Quest/BO_Quest_Delivery_After.msbt.json::313'] = [
    ('"Đó là FAB!"', '"Đỉnh chóp luôn!"'),
    ('Fab {TAG:0e006e0000000000}', 'Tuyệt cú mèo...{TAG:0e006e0000000000}')
]
R['TalkNNpc_USen/G3_Ot/Free/OT_FreeB_Furniture_Theme.msbt.json::023'] = [
    ('cặp cướp biển FAB\nủng!', 'đôi ủng cướp biển\nlộng lẫy kiêu kỳ!')
]
R['TalkNNpc_USen/G2_Ge/Free/GE_FreeB_Weather.msbt.json::106'] = [
    ('thời tiết FAB này', 'thời tiết tuyệt đẹp này')
]
R['TalkNNpc_USen/G2_Ge/Free/GE_FreeD_RumorP_Action.msbt.json::142'] = [
    ('quá FAB đối với từ ngữ.', 'tuyệt cú mèo không lời nào tả xiết.')
]
R['TalkNNpc_USen/G2_Ge/Free/GE_FreeC_FurnitureN_Genre.msbt.json::010'] = [
    ('trông thật FAB!', 'trông thật lộng lẫy!')
]
R['TalkNNpc_USen/G2_Ge/Free/GE_FreeA_Questions.msbt.json::019'] = [
    ('nhìn FAB!', 'trông thật lung linh!')
]
R['TalkNNpc_USen/G2_Ge/Free/GE_FreeE_Snpc.msbt.json::016'] = [
    ('thực sự là FAB!', 'thực sự đỉnh chóp!')
]
R['TalkNNpc_USen/G2_Ge/Free/GE_FreeC_FurnitureP_Theme.msbt.json::999_02'] = [
    ('thật là FAB!', 'thật là sang xịn mịn!')
]
R['TalkNNpc_USen/G2_Ge/Free/GE_FreeA_ClothesP.msbt.json::501_02'] = [
    ('thực sự là FAB!', 'thực sự rất đỉnh!')
]
R['TalkNNpc_USen/G2_Ge/Select/GE_Select_Present.msbt.json::515'] = [
    ('rất FAB!', 'siêu lung linh!')
]
R['TalkNNpc_USen/G2_Ge/Select/GE_Select_Present.msbt.json::517'] = [
    ('nhìn FAB trên tớ!', 'trông thật lung linh trên người tớ!')
]
R['TalkNNpc_USen/G2_Ge/OneRoom/GE_Spot_WherearenGarden.msbt.json::113_02'] = [
    ('chỉ là FAB!', 'thật là tuyệt đỉnh!')
]
R['TalkNNpc_USen/G2_Ge/OneRoom/GE_FacilityEvent_Hospital.msbt.json::009'] = [
    ('nhân {TAG:0e000000030002000100}mới của FAB{TAG:0e00000003000200ffff}.', 'nhân viên {TAG:0e000000030002000100}tuyệt vời mới{TAG:0e00000003000200ffff}.')
]
R['TalkNNpc_USen/G2_Ge/Dream/GE_Dream_Field.msbt.json::003_02'] = [
    ('ngày càng nhiều FAB,', 'ngày càng lộng lẫy tuyệt vời hơn,')
]
R['TalkNNpc_USen/G2_Ge/React/GE_React_Sitting.msbt.json::102'] = [
    ('nghỉ FAB!', 'nghỉ ngơi tuyệt vời!'),
    ('cho kỳ nghỉ tuyệt vời tuyệt vời.', 'cho một kỳ nghỉ thư thái xả hơi.')
]
R['TalkNNpc_USen/G2_Ge/React/GE_React_Watching_Insect.msbt.json::010'] = [
    ('Con bướm nông nghiệp {TAG:0e00320000000400000203cd}được sinh ra với\nnhững màu sắc FAB đó!', 'Bướm Agrias {TAG:0e00320000000400000203cd}sinh ra đã sở hữu\nđôi cánh màu sắc rực rỡ tuyệt đẹp rồi!'),
    ('Tớ thật dẻo dai.\nTớ muốn có nhiều màu sắc!', 'Ghen tị ghê á.\nTớ cũng muốn có đôi cánh sặc sỡ như thế!')
]
R['TalkNNpc_USen/G2_Ge/Spot/GE_Spot_MysteryTour.msbt.json::001_02'] = [
    ('Fab được gặp cậu!', 'Rất vui được gặp cậu!')
]

# cray
R['TalkNNpc_USen/G2_Ge/Free/GE_FreeB_Furniture_Genre.msbt.json::022'] = [
    ('làm tớ nghĩ nó CRAY thế nào', 'làm tớ nghĩ chuyện này điên rồ biết bao')
]
R['TalkNNpc_USen/G2_Ge/Free/GE_FreeF_CatchInsectFes.msbt.json::002'] = [
    ('Sắp có được  le cray.', 'Trận đấu này sắp bung nóc rồi đấy.')
]

# rando
R['TalkNNpc_USen/G2_Ge/React/GE_React_First_Acquaintance.msbt.json::102_01'] = [
    ('hòn đảo Rando đó!', 'hòn đảo xa xôi ngoài khơi đó!')
]
R['TalkNNpc_USen/G2_Ge/React/GE_React_First_Stranger.msbt.json::311'] = [
    ('cư dân Rando nói tớ nên chuyển đi\nđây', 'cư dân lạ mặt rủ tớ dọn qua\nđây,'),
    ('Dù sao thì tên của Rando là', 'Dù sao thì tên của người lạ đó là')
]

# nada
R['TalkSNpc_USen/mol/SP_mol_FieldTidying.msbt.json::092'] = [
    ('Không có Bells! Nada! Zilch!', 'Không một xu Bells! Không tốn một cắc! Con số không tròn trĩnh!')
]
R['TalkNNpc_USen/B4_Zk/Free/ZK_FreeD_RumorP_Favorite.msbt.json::103_05'] = [
    ('nhưng cho đến nay⁠, nada.', 'nhưng đến nay vẫn chưa thấy tăm hơi đâu.')
]

# lotsa
R['TalkNNpc_USen/B3_Ko/Free/KO_FreeD_RumorP_Action.msbt.json::122'] = [
    ('với Lotsa giận dữ lẩm bẩm giữa', 'xen lẫn bao nhiêu là tiếng càu nhàu bực dọc...')
]

# peeps
R['TalkNNpc_USen/G2_Ge/Free/GE_FreeB_Spot.msbt.json::031'] = [
    ('Peeps thích dành thời gian ở đây kể từ', 'Mọi người thích tụ tập ở đây vì')
]

# skitter
R['TalkNNpc_USen/B3_Ko/React/KO_React_Run.msbt.json::009'] = [
    ('Đi skitter ở một nơi khác!', 'Mau bò lổm ngổm đi chỗ khác mau!')
]

# Verify all keys in R
print(f"Total keys mapped in R: {len(R)}")
missing_keys = [k for k in keys if k not in R]
if missing_keys:
    print(f"MISSING KEYS ({len(missing_keys)}):", missing_keys)

errors = 0
for k, reps in R.items():
    if k not in items:
        print(f"Key {k} not found in items!")
        errors += 1
        continue
    cur = items[k]['dst']
    new_text = cur
    for old_s, new_s in reps:
        if old_s not in new_text:
            print(f"Target phrase not found in {k}: {repr(old_s)}")
            errors += 1
        new_text = new_text.replace(old_s, new_s)
    
    old_tags = re.findall(r'\{TAG:[^}]+\}', cur)
    new_tags = re.findall(r'\{TAG:[^}]+\}', new_text)
    if old_tags != new_tags:
        print(f"Tag mismatch in {k}")
        errors += 1

print(f"Verification completed. Total errors: {errors}")
if errors == 0 and len(R) == len(keys):
    print("ALL 143 ITEMS PERFECTLY VERIFIED AND READY TO APPLY!")
