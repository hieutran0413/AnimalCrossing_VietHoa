import os
import json
import re

with open('/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/tools/core_157_items.json', 'r', encoding='utf-8') as f:
    items = json.load(f)

with open('/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/tools/core_keys_to_process.json', 'r', encoding='utf-8') as f:
    keys = json.load(f)

def clean_text(k, dst):
    new_dst = dst
    
    # 1. dig_cherry
    if k == 'TalkSNpc_USen/tkk/SP_tkk.msbt.json::054':
        new_dst = re.sub(r'Anh đào\.', 'Tôi hiểu mà.', new_dst)
    elif k == 'TalkSNpc_USen/tkk/SP_tkk_Amiibo.msbt.json::302':
        new_dst = re.sub(r'Này, anh đào,\s*nhưng', 'Này, tôi hiểu thành ý của bạn chứ, nhưng', new_dst)
        new_dst = re.sub(r'Đừng đổ mồ hôi\.', 'Đừng bận tâm nhé.', new_dst)
        new_dst = re.sub(r'Chúng tôi luôn có thể làm phiền\s*một ngày khác\.', 'Chúng ta luôn có thể hòa nhạc vào một dịp khác mà.', new_dst)
    elif k == 'TalkSNpc_USen/tkk/SP_tkk_HotelGuest.msbt.json::001_01':
        new_dst = re.sub(r'nhãn, nhưng anh đào không gian\.', 'danh xưng này lắm, nhưng không gian ở đây thì tôi kết rồi đấy.', new_dst)
        new_dst = re.sub(r'Những chuyện như thế này làm tôi bối rối\.', 'Những nơi thế này khiến đuôi tôi muốn vẫy tít mù.', new_dst)
    elif k == 'TalkSNpc_USen/tkkB/SP_tkkB_Spot_WherearenGarden.msbt.json::001':
        new_dst = re.sub(r'Anh đào đào, cậu đào\?', 'Chỗ này chất lừ luôn, bạn thấy sao?', new_dst)
    elif k == 'TalkSNpc_USen/tkkB/SP_tkkB_Amiibo.msbt.json::101':
        new_dst = re.sub(r'Ừ, anh đào\s*đó\.', 'Ừ, tôi ưng ý đấy.', new_dst)
        new_dst = re.sub(r'Anh làm hết việc cho em\s*trong khi tôi thư giãn\? Groovy\.', 'Cậu làm hết mọi việc cho tôi trong khi tôi thư giãn? Quá đỉnh.', new_dst)
        new_dst = re.sub(r'Nghe có vẻ như chuyện đó đã không còn nữa\.', 'Kèo này nghe thơm đấy.', new_dst)
    elif k == 'TalkNNpc_USen/B1_Bo/Free/BO_FreeD_RumorP_Favorite.msbt.json::106_06':
        new_dst = re.sub(r'Anh đào (\{TAG:[^}]+\})thế\s*nhiều quá, tớ sẽ (\{TAG:[^}]+\})tra cứu', r'Tớ mê \1nhiều quá trời luôn, tớ sẽ \2tìm hiểu thêm', new_dst)
    elif k == 'TalkNNpc_USen/B1_Bo/Free/BO_FreeA_ClothesP.msbt.json::101_05':
        new_dst = re.sub(r'Anh đào mặc\s*những thứ tương tự mọi lúc quá\.', 'Tớ cũng khoái mặc hoài một kiểu đồ này lắm.', new_dst)
    elif k == 'TalkNNpc_USen/B1_Bo/Free/BO_FreeC_RoomG.msbt.json::001':
        new_dst = re.sub(r'Anh đào nhà tớ\.', 'Tớ kết nhà cậu rồi đấy.', new_dst)
    elif k == 'TalkNNpc_USen/B1_Bo/GEvent/BO_GEvent_Fireworks.msbt.json::005':
        new_dst = re.sub(r'Vì anh đào được nó rồi!"', 'Vì tớ khoái mê ly luôn rồi!"', new_dst)
    elif k == 'TalkNNpc_USen/B1_Bo/Quest/BO_Quest_VisitN_Trade.msbt.json::005':
        new_dst = re.sub(r'Nếu có thứ gì đó mà anh đào được,', 'Nếu có món nào mà cậu ưng ý,', new_dst)
        new_dst = re.sub(r'tớ có thể bán nó\s*gửi cậu,', 'tớ có thể để lại nó cho cậu,', new_dst)
    elif k == 'TalkNNpc_USen/B1_Bo/Quest/BO_Quest_Delivery_Give.msbt.json::412':
        new_dst = re.sub(r'biết (\{TAG:[^}]+\})gì\s*thứ anh đào được!', r'biết \1tớ khoái món gì ghê!', new_dst)
    elif k == 'TalkNNpc_USen/B1_Bo/Select/BO_Select_Present.msbt.json::512':
        new_dst = re.sub(r'Chúng anh đào\s*cùng một âm nhạc!', 'Tụi mình chung gu âm nhạc ghê!', new_dst)
        new_dst = re.sub(r'Các cậu âm nhạc ơi!', 'Đôi bạn cùng gu là đây chứ đâu!', new_dst)
    elif k == 'TalkNNpc_USen/G4_An/Free/AN_FreeD_RumorP_Action.msbt.json::159':
        new_dst = re.sub(r'Anh đào được cả đống rồi\s*của họ ngày hôm qua,', 'Hôm qua nhóc đào được cả đống Gyroid luôn,', new_dst)
    elif k == 'TalkNNpc_USen/G4_An/Free/AN_FreeC_FurnitureP_Theme.msbt.json::999_02':
        new_dst = re.sub(r'anh đào được!', 'chị lại siêu khoái gu này đấy nhé!', new_dst)
        new_dst = re.sub(r'vì chúng chị là cậu\.', 'vì chị em mình thân nhau đấy.', new_dst)
    elif k == 'TalkNNpc_USen/G4_An/React/AN_React_Missing30.msbt.json::003_01':
        new_dst = re.sub(r'Anh đào được rồi,', 'Chị khoái nét này rồi đấy,', new_dst)
    elif k == 'TalkNNpc_USen/G4_An/React/AN_React_First_Stranger.msbt.json::511_02':
        new_dst = re.sub(r'Anh đào nó rồi!', 'Chị ưng bụng rồi đấy!', new_dst)
    elif k == 'TalkNNpc_USen/B2_Ha/Free/HA_FreeD_RumorOP_Action.msbt.json::159':
        new_dst = re.sub(r'khi anh đào cả ngày', 'khi tớ cắm cúi đào bới cả ngày trời', new_dst)
    elif k == 'TalkNNpc_USen/B2_Ha/Free/HA_FreeD_RumorP_Action.msbt.json::105':
        new_dst = re.sub(r'thấy anh đào nghêu\.', 'thấy cậu hì hục đào nghêu đấy nhé.', new_dst)
    elif k == 'TalkNNpc_USen/B2_Ha/Free/HA_FreeD_RumorP_Action.msbt.json::134':
        new_dst = re.sub(r'thấy anh đào sông\.', 'thấy cậu đào kênh dẫn nước đấy nhé.', new_dst)
    elif k == 'TalkNNpc_USen/B2_Ha/Free/HA_FreeA_AlwaysA.msbt.json::026':
        new_dst = re.sub(r'Khi anh đào hố', 'Mỗi khi tớ dùng xẻng đào hố', new_dst)
    elif k == 'TalkNNpc_USen/B3_Ko/Force/KO_Force_Flea.msbt.json::004':
        new_dst = re.sub(r'Anh đào bới rác\s*đôi khi,', 'thỉnh thoảng bác cũng có bới rác tìm đồ thật,', new_dst)
    elif k == 'TalkNNpc_USen/B3_Ko/Spot/KO_Spot_Museum_Fossil.msbt.json::003_02':
        new_dst = re.sub(r'Khi anh đào lên được', 'khi người ta đào bác lên,', new_dst)
        new_dst = re.sub(r'cháu có thể làm được không\s*chắc là bác sẽ bị đào lên nguyên vẹn phải không\?', 'cháu nhớ canh chừng cho bác được nguyên vẹn một khối nhé?', new_dst)
    elif k == 'TalkSys_USen/SYS_Motto.msbt.json::ham05':
        new_dst = 'Cuộc đời tươi đẹp và ngọt ngào biết bao.'

    # 2. bailed
    new_dst = re.sub(r'bảo lãnh\s*\{TAG:0e00320002000000\}', r'lười uống {TAG:0e00320002000000}', new_dst)
    new_dst = re.sub(r'tránh uống nước', 'giữ đủ nước cho cơ thể', new_dst)
    new_dst = re.sub(r'TÔI KHÔNG HẤP DẪN!', 'CHỊ ĐÂU CÓ QUÊ MÙA!', new_dst)
    new_dst = re.sub(r'bảo lãnh chị ra khỏi đây,', 'cứu nguy cho chị phen này rồi,', new_dst)
    new_dst = re.sub(r'BẠN làm gì\s*nghĩ', 'CẬU thấy', new_dst)
    new_dst = re.sub(r'nếu không nó sẽ được bảo lãnh\.', 'nếu không là nó chuồn mất đấy.', new_dst)
    new_dst = re.sub(r'Kiểm tra xem\.', 'Nghe nè.', new_dst)
    new_dst = re.sub(r'chúng chị\s*bắt đầu cất cánh', 'máy bay\nbắt đầu cất cánh', new_dst)
    new_dst = re.sub(r'chuyến về quê lần này,', 'chuyến đi lần này,', new_dst)
    new_dst = re.sub(r'Một phút trước chị đã hỏi nhóc chàng', 'Vừa nãy chị hỏi chú', new_dst)
    new_dst = re.sub(r'nếu nhóc ấy có dụng cụ gì cho nhóc mượn nhé,', 'xem có dụng cụ nào cho mượn không,', new_dst)
    new_dst = re.sub(r'và nhóc chị đã quất sạch cả một cửa hàng!', 'chú ấy móc ra cả một cửa hàng luôn!', new_dst)
    new_dst = re.sub(r'đừng như thế\s*chị\.', 'đừng có đãng trí\nnhư chị.', new_dst)
    new_dst = re.sub(r'để bảo lãnh cho cậu\.', 'để gỡ rối giùm cho.', new_dst)
    new_dst = re.sub(r'đồ nội thất quét và bảo lãnh\.', 'kê dọn đồ đạc nên tớ đành chuồn về trước.', new_dst)
    new_dst = re.sub(r'Bệnh nhân đó vừa bảo lãnh à\?', 'Bệnh nhân đó vừa chuồn mất rồi sao?', new_dst)
    new_dst = re.sub(r'Tớ muốn bảo lãnh việc dọn dẹp', 'Tớ muốn trốn việc dọn dẹp', new_dst)
    new_dst = re.sub(r'Tớ đã bảo lãnh\s*mọi thứ—và mọi người—tớ biết!', 'Tớ đã gác lại hết\nmọi thứ—và chào tạm biệt tất cả mọi người—tớ từng quen biết!', new_dst)
    new_dst = re.sub(r'Tớ đã bảo lãnh mọi thứ—và mọi người—tớ\s*biết!', 'Tớ đã gác lại hết\nmọi thứ—và chào tạm biệt tất cả mọi người—tớ từng quen biết!', new_dst)
    new_dst = re.sub(r'Tớ đã di chuyển!', 'Tớ đã dọn nhà!', new_dst)
    new_dst = re.sub(r'Hiện tại tớ đang sống ở đây!', 'Giờ tớ sống ở đây rồi nè!', new_dst)
    new_dst = re.sub(r'họ đã bảo lãnh', 'bạn ấy đã lặn mất tăm rồi', new_dst)
    new_dst = re.sub(r'Nhưng họ đã bảo lãnh được rồi!', 'Thế mà bạn ấy lại lặn mất tăm rồi!', new_dst)
    new_dst = re.sub(r'Ngoại trừ việc ngẫu nhiên đó lên và bảo lãnh!', 'Thế mà người ta lại bùng kèo lặn mất tăm!', new_dst)
    new_dst = re.sub(r'Ai mời\s*có người đến rồi bảo lãnh\?', 'Ai lại mời người ta tới rồi chuồn mất tiêu hả trời?', new_dst)
    new_dst = re.sub(r'người mời tớ đã bảo lãnh!', 'người mời tớ lại chuồn mất tiêu rồi!', new_dst)
    new_dst = re.sub(r'Thế thì tớ nên\s*hoàn toàn được bảo lãnh!', 'Thế thì tớ xin phép chuồn về trước để cậu làm việc nhé!', new_dst)

    # 3. wrap_head, square, no_sweat, couch_potato, thin_ice, in_shoes, burn_bridge, wet_behind_ears, flat_tire, thang_ngu, right_as_rain
    new_dst = re.sub(r'quấn đầu của tôi xung quanh nó\.', 'dám tin vào mắt mình luôn đấy.', new_dst)
    new_dst = re.sub(r'Thật khó để tôi quấn đầu\s*xung quanh việc chúng tôi bận rộn như thế nào\.', 'Tôi không thể ngờ nổi là chúng ta lại bận rộn đến mức này luôn đấy.', new_dst)
    new_dst = re.sub(r'Tôi không thể quấn đầu quanh mình\s*tưởng rằng', 'Tôi thực sự không thể tin nổi là', new_dst)
    new_dst = re.sub(r'quấn đầu\s*tớ xung quanh nó!', 'định thần lại luôn ấy!', new_dst)
    new_dst = re.sub(r'sáng mai! (\{TAG:[^}]+\})Tớ thậm chí không thể', r'sáng mai! \1Tớ còn chưa kịp', new_dst)
    new_dst = re.sub(r'chúng tôi đã có hình vuông bên ngoài,', 'chúng ta đã thu xếp xong xuôi phần ngoại thất rồi,', new_dst)
    new_dst = re.sub(r'Tôi chắc chắn là may mắn\s*để có bạn trong góc của tôi\.', 'Tôi thật may mắn khi có bạn kề vai sát cánh ủng hộ.', new_dst)
    new_dst = re.sub(r'Phạt góc\s*mà này, không chỉ dành cho hình vuông\.', 'Có bạn đồng hành thế này ấm áp hơn nhiều chứ bộ.', new_dst)
    new_dst = re.sub(r'Ra khỏi đây', 'Đùa nhau à?!', new_dst)
    new_dst = re.sub(r'Mọi thứ có thể là hình vuông ở giữa\s*nhóc', 'Chuyện có thể đã huề cả làng ở giữa\nnhóc', new_dst)
    new_dst = re.sub(r'nhưng nhóc\s*và chị đang ở trên băng mỏng,', 'nhưng giữa nhóc\nvới chị thì nhóc đang đùa với lửa đấy,', new_dst)
    new_dst = re.sub(r'Trở lại hình vuông một\.', 'Lại quay về vạch xuất phát rồi.', new_dst)
    new_dst = re.sub(r'đưa chúng ta trở lại hình vuông\.', 'để chú cháu mình huề nhau nhé.', new_dst)
    new_dst = re.sub(r'Không có mồ hôi!', 'Không sao đâu nè!', new_dst)
    new_dst = re.sub(r'Không có mồ hôi\.', 'Không sao đâu nè.', new_dst)
    new_dst = re.sub(r'Không có mồ hôi,', 'Đừng bận tâm nhé,', new_dst)
    new_dst = re.sub(r'và làm cái việc như khoai tây đi văng của chị!', 'rồi tót về nhà nằm ườn lười biếng trên sô-pha xả hơi!', new_dst)
    new_dst = re.sub(r'chạm vào khoai tây đi văng bên trong của chúng tôi\.', 'nuông chiều sự lười biếng xả hơi của bản thân đấy.', new_dst)
    new_dst = re.sub(r'"trên băng mỏng\."', '"đang đùa với lửa" đấy nhé.', new_dst)
    new_dst = re.sub(r'nếu tôi\s*đã ở trong đôi giày của bạn\.', 'nếu ở vào vị trí của bạn, tôi cũng chẳng nỡ bán món đồ của mình đâu.', new_dst)
    new_dst = re.sub(r'Mình ghét phải đốt cây cầu của mình ở đây', 'Mình không muốn làm mất lòng mọi người ở đây', new_dst)
    new_dst = re.sub(r'sau tai vẫn còn ướt\.', 'mới là tấm chiếu mới vào nghề câu cá đấy.', new_dst)
    new_dst = re.sub(r'Ngoại trừ bây giờ lốp xẹp đã mời chị', 'Ngoại trừ việc kẻ cà chớn đã mời chị', new_dst)
    new_dst = re.sub(r'Mấy thằng ngu', 'Một bạn vui tính nào đó', new_dst)
    new_dst = re.sub(r'(dùng|Dùng|Mặc) cái đó vào là đầu cháu sẽ nổ tung\s*ngay như mưa ngay lập tức!', 'Đeo cái đó vào là đầu óc cháu sẽ khỏe khoắn, tỉnh táo trở lại ngay lập tức thôi!', new_dst)
    new_dst = re.sub(r'đầu óc cháu sẽ ổn thôi\s*như mưa ngay lập tức,', 'đầu óc cháu sẽ khỏe khoắn, tỉnh táo trở lại ngay lập tức thôi,', new_dst)

    # 4. toi_ay & toi_chang
    new_dst = re.sub(r'tôi chàng bảnh bao', 'anh chàng bảnh bao', new_dst)
    new_dst = re.sub(r'tôi chàng có màu sắc rực rỡ', 'chú ốc có màu sắc rực rỡ', new_dst)
    new_dst = re.sub(r'Tôi chàng to lớn này', 'Chàng khủng long to lớn này', new_dst)
    new_dst = re.sub(r'Tôi chàng mập mạp này', 'Chàng khủng long hộ pháp này', new_dst)
    new_dst = re.sub(r'tôi chàng khéo léo của tôi\s*Cy-Guy', 'anh xã khéo tay của tôi, Cy-Guy', new_dst)
    
    if 'alw' in k:
        new_dst = re.sub(r'\btôi ấy\b', 'anh ấy', new_dst)
        new_dst = re.sub(r'\bTôi ấy\b', 'Anh ấy', new_dst)
    elif 'SP_owl_30_CafeEvent' in k:
        new_dst = re.sub(r'\btôi ấy\b', 'bác ấy', new_dst)
        new_dst = re.sub(r'\bTôi ấy\b', 'Bác ấy', new_dst)
        new_dst = re.sub(r'và\s*tôi chàng chính xác,', 'và vô cùng cẩn trọng,', new_dst)
        new_dst = re.sub(r'Brewster tích cực vượt qua\s*Gyroid,', 'Brewster mê mẩn Gyroid,', new_dst)
        new_dst = re.sub(r'Tôi ấy nói, "Mình nghe thấy bạn\."', 'Bác ấy nói: "Tôi nghe rồi."', new_dst)
        new_dst = re.sub(r'Tôi ấy nói: "Mình hiểu rồi!\."', 'Bác ấy nói: "Tôi hiểu rồi."', new_dst)
    elif 'Comment_Fish' in k or 'Comment_Insect' in k:
        new_dst = re.sub(r'màu sắc của nam giới\s*trở nên sôi động nhất khi tôi ấy', 'màu sắc của con đực trở nên rực rỡ nhất khi nó', new_dst)
        new_dst = re.sub(r'chỉ có tôi con đực', 'chỉ có con đực', new_dst)
        new_dst = re.sub(r'khi tôi ấy cố gắng', 'khi nó cố gắng', new_dst)

    # 5. English leaks
    new_dst = re.sub(r'nhưng swag là bắt buộc!', 'nhưng phong cách đỉnh chóp là bắt buộc đấy!', new_dst)
    new_dst = re.sub(r'SWAG LEGEND', 'HUYỀN THOẠI ĐẲNG CẤP', new_dst)
    new_dst = re.sub(r'không có bất kỳ swag cho cậu\.', 'chưa kịp chuẩn bị món quà lưu niệm nào cho cậu.', new_dst)
    new_dst = re.sub(r'mà không có bất kỳ swag nào\.', 'mà chẳng có chút quà nào được.', new_dst)
    new_dst = re.sub(r'nghiên cứu swag của nó\.', 'học hỏi thần thái chất lừ của nó.', new_dst)
    new_dst = re.sub(r'biểu tượng cho swag của tôi,', 'món quà kỷ niệm mang phong cách của tôi,', new_dst)
    new_dst = re.sub(r'tất cả những thứ swag đó!', 'phong cách đỉnh cao đó xem!', new_dst)
    new_dst = re.sub(r'sân này có swag,', 'khu sân vườn này chất lừ,', new_dst)
    new_dst = re.sub(r'thêm một chút swag vào phòng của tôi\.', 'thêm chút phong cách sang chảnh vào phòng của tôi.', new_dst)
    new_dst = re.sub(r'có một số swag nghiêm túc\.', 'toát lên vẻ sang trọng đẳng cấp thực sự.', new_dst)
    new_dst = re.sub(r'món ăn với món swag bổ sung đó\.', 'món ăn với hương vị đẳng cấp hơn hẳn.', new_dst)
    new_dst = re.sub(r'bổ sung thêm một chút swag', 'tăng thêm phần tinh tế', new_dst)
    new_dst = re.sub(r'với swag bổ sung\.', 'với phong cách chất lừ hơn.', new_dst)
    new_dst = re.sub(r'nhận một số swag!', 'rinh về chiến lợi phẩm xịn xò!', new_dst)
    new_dst = re.sub(r'một số swag\.', 'cả đống quà độc quyền nữa chứ.', new_dst)
    new_dst = re.sub(r'cho mình một ít swag cho', 'lấy vài món quà độc quyền cho', new_dst)
    new_dst = re.sub(r'có nhiều swag hơn', 'toát lên thần thái chất chơi hơn', new_dst)

    new_dst = re.sub(r'thời tiết FAB này', 'thời tiết tuyệt đẹp này', new_dst)
    new_dst = re.sub(r'quá FAB đối với từ ngữ\.', 'tuyệt cú mèo không lời nào tả xiết.', new_dst)
    new_dst = re.sub(r'trông thật FAB!', 'trông thật lộng lẫy!', new_dst)
    new_dst = re.sub(r'nhìn FAB!', 'trông thật lung linh!', new_dst)
    new_dst = re.sub(r'thực sự là FAB!', 'thực sự đỉnh chóp!', new_dst)
    new_dst = re.sub(r'thật là FAB!', 'thật là sang xịn mịn!', new_dst)
    new_dst = re.sub(r'rất FAB!', 'siêu lung linh!', new_dst)
    new_dst = re.sub(r'nhìn FAB trên tớ!', 'trông thật lung linh trên người tớ!', new_dst)
    new_dst = re.sub(r'chỉ là FAB!', 'thật là tuyệt đỉnh!', new_dst)
    new_dst = re.sub(r'"Đó là FAB!"', '"Đỉnh chóp luôn!"', new_dst)
    new_dst = re.sub(r'Fab (\{TAG:[^}]+\})', r'Tuyệt cú mèo...\1', new_dst)
    new_dst = re.sub(r'cặp cướp biển FAB\s*ủng!', 'đôi ủng cướp biển lộng lẫy kiêu kỳ!', new_dst)
    new_dst = re.sub(r'mới của FAB', 'tuyệt vời mới', new_dst)
    new_dst = re.sub(r'ngày càng nhiều FAB,', 'ngày càng lộng lẫy tuyệt vời hơn,', new_dst)
    new_dst = re.sub(r'nghỉ FAB!', 'nghỉ ngơi tuyệt vời!', new_dst)
    new_dst = re.sub(r'Con bướm nông nghiệp (\{TAG:[^}]+\})được sinh ra với\s*những màu sắc FAB đó!', r'Bướm Agrias \1sinh ra đã sở hữu đôi cánh rực rỡ tuyệt đẹp rồi!', new_dst)
    new_dst = re.sub(r'Tớ thật dẻo dai\.\s*Tớ muốn có nhiều màu sắc!', 'Ghen tị ghê á. Tớ cũng muốn có đôi cánh sặc sỡ như thế!', new_dst)
    new_dst = re.sub(r'Fab được gặp cậu!', 'Rất vui được gặp cậu!', new_dst)

    new_dst = re.sub(r'nó CRAY thế nào', 'chuyện này điên rồ biết bao', new_dst)
    new_dst = re.sub(r'Sắp có được\s*le cray\.', 'Trận đấu này sắp bung nóc rồi đấy.', new_dst)
    new_dst = re.sub(r'hòn đảo Rando đó!', 'hòn đảo xa xôi ngoài khơi đó!', new_dst)
    new_dst = re.sub(r'cư dân Rando nói tớ nên chuyển đi\s*đây', 'cư dân lạ mặt rủ tớ dọn qua đây,', new_dst)
    new_dst = re.sub(r'Dù sao thì tên của Rando là', 'Dù sao thì tên của người lạ đó là', new_dst)
    new_dst = re.sub(r'Sitch của họ là gì\? Họ nghĩ đó là\s*hay mời rồi biến mất\?', 'Chuyện gì với họ vậy trời? Tính rủ cho vui mồm rồi biến mất hả?', new_dst)
    new_dst = re.sub(r'Sitch CỦA BẠN chính là điều đó\s*cậu thật tuyệt\.', 'cậu thì lúc nào cũng siêu đỉnh.', new_dst)
    new_dst = re.sub(r'Không có Bells! Nada! Zilch!', 'Không một xu Bells! Không tốn một cắc! Con số không tròn trĩnh!', new_dst)
    new_dst = re.sub(r'\bnada\.', 'vẫn chưa thấy tăm hơi đâu.', new_dst)
    new_dst = re.sub(r'với Lotsa giận dữ lẩm bẩm giữa', 'xen lẫn bao nhiêu là tiếng càu nhàu bực dọc...', new_dst)
    new_dst = re.sub(r'Peeps thích dành thời gian ở đây kể từ', 'Mọi người thích tụ tập ở đây vì', new_dst)
    new_dst = re.sub(r'Đi skitter ở một nơi khác!', 'Mau bò lổm ngổm đi chỗ khác mau!', new_dst)
    new_dst = re.sub(r'Gross\s*nghẹt mũi\.\s*bleh\.', 'Eo ôi, nước mũi tèm lem luôn. Ghê quá.', new_dst)
    new_dst = re.sub(r'Bây giờ tớ cảm thấy thật khập khiễng', 'Người tớ cứ khó chịu, mệt mỏi sao á...', new_dst)
    new_dst = re.sub(r'Bây giờ tớ cảm thấy thật tệ', 'Người tớ cứ khó chịu, mệt mỏi sao á...', new_dst)
    new_dst = re.sub(r'Bây giờ tớ cảm thấy thật kinh tởm', 'Người tớ cứ khó chịu, mệt mỏi sao á...', new_dst)

    return new_dst

# Test run across all keys
modified_files = set()
success = 0
for k in keys:
    rel = items[k]['file']
    lbl = items[k]['label']
    dst = items[k]['dst']
    
    new_d = clean_text(k, dst)
    old_tags = re.findall(r'\{TAG:[^}]+\}', dst)
    new_tags = re.findall(r'\{TAG:[^}]+\}', new_d)
    assert old_tags == new_tags, f"Tag mismatch in {k}"
    
    if new_d != dst:
        success += 1
        # Apply to file
        fp = os.path.join('/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/translated', rel)
        with open(fp, 'r', encoding='utf-8') as f:
            d = json.load(f)
        for e in d.get('entries', []):
            if e.get('label') == lbl:
                e['dst'] = new_d
                break
        with open(fp, 'w', encoding='utf-8') as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
        modified_files.add(rel)

print(f"Applied fixes to {success} entries across {len(modified_files)} files.")
