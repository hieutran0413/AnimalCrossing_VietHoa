import json
import os
import re

fixes = {
    # 1. Reese in commune
    ("TalkSNpc_USen/spn/SP_spn_12_Commune_ShopOpen.msbt.json", "502"):
        "{TAG:0e0028002400040000cd0000}Rất vui được gặp bạn! {TAG:0e001400000018001600500030003e004e0032002c004e0030003e004e003200}{TAG:0e000a00000002002800}Tôi là {TAG:0e000000030002000300}Reese{TAG:0e00000003000200ffff}!{TAG:0e000a00000002002800} {TAG:0e00140000000c000a004e0032003e004e003100}{TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000}Và đây chính là Cyrus, anh xã yêu quý của tôi {TAG:0e00140001000c000a004e0032003e0050003000}{TAG:0e000000030002000300}Cy-Guy{TAG:0e00000003000200ffff}!",

    # 2. Harriet styling
    ("TalkSNpc_USen/poo/SP_poo_03_Commune_HairStyling.msbt.json", "013"):
        "{TAG:0e0028000200040000cd0000}Được rồi cưng ơi!{TAG:0e000a0002000000} {TAG:0e0028002400040000cd0000}Cưng đã làm tóc xong xuôi rồi đấy!",

    # 3. Kapp'n return song
    ("TalkSNpc_USen/kpp/Song/SP_kpp_Song_Return1.msbt.json", "001_01"):
        "{TAG:0e000000020002004b00}{TAG:0e0064000c000000}Lão {TAG:0e000000030002000300}Kapp'n{TAG:0e00000003000200ffff}{TAG:0e0064000c000000} đây {TAG:0e0064000c000000}như {TAG:0e0064000c000000}anh {TAG:0e0064000c000000}thợ {TAG:0e0064000c000000}cắt {TAG:0e0064000c000000}tóc, {TAG:0e0064000c000000}nơi {TAG:0e0064000c000000}các {TAG:0e0064000c000000}cháu {TAG:0e0064000c000000}trút {TAG:0e0064000c000000}nỗi {TAG:0e0064000c000000}lòng.\n{TAG:0e0064000c000000}Người {TAG:0e0064000c000000}biết {TAG:0e0064000c000000}lắng {TAG:0e0064000c000000}nghe {TAG:0e0064000c000000}như {TAG:0e0064000c000000}thế, {TAG:0e0064000c000000}ai {TAG:0e0064000c000000}ai {TAG:0e0064000c000000}cũng {TAG:0e0064000c000000}tìm {TAG:0e0064000c000000}đến!{TAG:0e00000004000000}{TAG:0e0064000c000000}Lão {TAG:0e0064000c000000}không {TAG:0e0064000c000000}cắt {TAG:0e0064000c000000}tóc {TAG:0e0064000c000000}được, {TAG:0e0064000c000000}nhưng {TAG:0e0064000c000000}sẵn {TAG:0e0064000c000000}lòng {TAG:0e0064000c000000}lắng {TAG:0e0064000c000000}nghe—\n{TAG:0e0064000c000000}ngay {TAG:0e0064000c000000}khi {TAG:0e0064000c000000}lão {TAG:0e0064000c000000}hát {TAG:0e0064000c000000}xong, {TAG:0e0064000c000000}hỡi {TAG:0e0064000c000000}chú {TAG:0e0064000c000000}cá {TAG:0e0064000c000000}nhỏ {TAG:0e0064000c000000}biển {TAG:0e0064000c000000}sâu!{TAG:0e000000020002006400}",

    # 4. Gulliver beach wakeup
    ("TalkSNpc_USen/gul/SP_gul.msbt.json", "005"):
        "{TAG:0e0028002200040000cd0000}C-chào buổi sáng!{TAG:0e000a0002000000} Hay buổi tối nhỉ?\nMắt tôi mờ tịt rồi{TAG:0e006e0000000000} {TAG:0e0028000000040000cd0000}Bạn thế nào vào cái\nbuổi bất-kể-là-mấy-giờ tuyệt vời này?{TAG:0e00000004000000}Khoan đã, {TAG:0e0028002600040000cd0000}đó có phải là người bạn trên cạn tôi yêu quý nhất,\n{TAG:0e006e0001000000}?{TAG:0e000a00000002002800} {TAG:0e0028000700040000cd0000}Đúng rồi! Xin chào!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}May mà đầu bạn to tướng như thế.{TAG:0e000a0002000000}\n{TAG:0e0028001400040000cd0000}Nên nhận ra cái bóng mờ mờ của bạn\ndễ ợt.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Bạn có muốn nghe chuyện vì sao LẦN NÀY\ntôi lại dạt vào bờ biển của bạn không?{TAG:0e000a0003000000}\n{TAG:0e0028002500040000cd0000}Ừ, tôi biết ngay là bạn muốn nghe mà.",

    # 5. Gulliver beach wakeup 008
    ("TalkSNpc_USen/gul/SP_gul.msbt.json", "008"):
        "{TAG:0e0028002e00040000cd0000}“Nhưng, hỡi ôi, bản chất của giấc mơ\nlà phải kết thúc{TAG:0e006e0000000000}”{TAG:0e00000004000000}{TAG:0e0028001a00040000cd0000}KHÒ! ẶC!{TAG:0e000a00000002002d00} {TAG:0e0028000f00040000cd0000}Ai?! Cái gì? Ở đâu?\nTôi sẽ giải thích thêm cả khi nào và tại sao\nhoàn toàn miễn phí luôn!\n{TAG:0e0028003b00040000cd0000}Người đằng kia!{TAG:0e000a0002000000} Sao lại đánh thức người ta thô bạo thế hả?{TAG:0e000a0002000000}\nBạn có biết mình đang đụng tới ai không?{TAG:0e00000004000000}{TAG:0e0028002000040000cd0000}Ôi!{TAG:0e000a0002000000} Là bạn à, {TAG:0e006e0001000000}!{TAG:0e000a00000002002800}{TAG:0e00000004000000}{TAG:0e0028001500040000cd0000}Thế thì khác rồi.{TAG:0e000a0002000000} Tôi bớt bực hơn\nCHÚT ĐỈNH rồi đấy.",

    # 6. Sable welcome back
    ("TalkSNpc_USen/hgs/SP_hgs.msbt.json", "050"):
        "{TAG:0e0028000600040000cd0000}A, {TAG:0e006e0001000000}!{TAG:0e000a0002000000}\nMừng bạn quay lại!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Thật, {TAG:0e000a0002000000}ừm,{TAG:0e0028003200040000cd0000}{TAG:0e000a0002000000} cảm ơn bạn đã luôn ủng hộ\n{TAG:0e000000030002000100}Tiệm May Chị Em Able{TAG:0e00000003000200ffff} để chúng mình có thể{TAG:0e006e0000000000}{TAG:0e0028001b00040000cd0000}{TAG:0e000a0002000000}hoàn thiện cửa hàng tốt nhất có thể!",

    # 7. Isabelle Happy New Year
    ("TalkSNpc_USen/sza/SP_sza_0_common.msbt.json", "000_05"):
        "{TAG:0e0028000700040000cd0000}{TAG:0e0028000700040000cd0000}Chúc mừng năm mới, {TAG:0e006e0001000000}!{TAG:0e00000004000000}{TAG:0e0028000300040000cd0000}Tôi thật sự rất vinh hạnh khi bạn chọn dành dù chỉ một khoảnh khắc nhỏ của ngày đặc biệt này bên tôi.\n{TAG:0e0028000500040000cd0000}Hãy{TAG:0e000a0001000000}{TAG:0e006e0000000000}{TAG:0e000a0002000000}cùng nhau gắn bó nhiều hơn nữa trong năm tới nhé!{TAG:0e0028001400040000cd0000}{TAG:0e000a0002000000}",

    # 8. Timmy cafe takeout
    ("TalkSNpc_USen/ForCafe/Normal_Takeout/SP_CafeTakeout_rcm.msbt.json", "006"):
        "{TAG:0e0028000200040000cd0000}Chào buổi tối, {TAG:0e006e0001000000}!{TAG:0e000a0002000000}\nBạn cũng đang thức khuya làm việc sao?{TAG:0e000a0002000000}\nCháu cũng vậy nè!",

    # 9. Tom Nook cafe takeout
    ("TalkSNpc_USen/ForCafe/Normal_Takeout/SP_CafeTakeout_rco.msbt.json", "006"):
        "{TAG:0e0028000200040000cd0000}Chào buổi tối, {TAG:0e006e0001000000}!{TAG:0e000a0002000000}\nCó vẻ đêm nay cả hai chúng ta đều phải thức khuya nhỉ, hm?",

    # 10. Celeste shooting stars
    ("TalkSNpc_USen/ows/SP_ows.msbt.json", "002"):
        "Chào buổi tối, {TAG:0e006e0001000000}.{TAG:0e000a0002000000}\nBạn có đang ngắm nhìn bầu trời đêm không?{TAG:0e000a0002000000}\n{TAG:0e0028000400040000cd0000}Đêm nay có nhiều sao băng tuyệt đẹp lắm đấy!\n{TAG:0e0028000200040000cd0000}Bạn có muốn cùng tôi chiêm ngưỡng buổi biểu diễn\nlộng lẫy nhất của thiên nhiên không?",

    # 11, 12. Music
    ("String_USen/Item/STR_ItemName_82_Music.msbt.json", "Music_02458"):
        "{TAG:0e00320000000400000003cd}I Love You",
    ("String_USen/Item/STR_ItemName_82_Music.msbt.json", "Music_02462"):
        "{TAG:0e00320000000400000003cd}To the Edge",
    ("String_USen/Item/STR_ItemName_82_Music.msbt.json", "Music_02435"):
        "{TAG:0e00320000000400000000cd}The K. Funk",

    # 13, 14, 15. Museum Art and Player Bag
    ("TalkSys_USen/SYS_Museum_Art.msbt.json", "art_00002"):
        "Những Thợ Săn Trong Tuyết\n               {TAG:0e000000020002004b00}Pieter Brueghel the Elder, 1565{TAG:0e000000020002006400}\n                {TAG:0e000000020002004b00}Sơn dầu trên bảng gỗ{TAG:0e000000020002006400}",
    ("TalkSys_USen/SYS_Museum_Art.msbt.json", "art_12624"):
        "Chiến Hạm Temeraire Dũng Cảm\n               {TAG:0e000000020002004b00}Joseph Mallord William Turner, 1839{TAG:0e000000020002006400}\n                {TAG:0e000000020002004b00}Sơn dầu trên vải toan{TAG:0e000000020002006400}",
    ("TalkSys_USen/SYS_Player.msbt.json", "110_32"):
        "Mặt trước túi có dòng chữ thêu bằng chỉ vàng. Những chữ đó là... \"Dân Phượt Vui Hơn Nhiều.\"",

    # 16. Saharah
    ("TalkSNpc_USen/cml/SP_cml_HotelGuest.msbt.json", "201_02"):
        "{TAG:0e0028002500040000cd0000}Tôi là một thương nhân đến tận xương tủy.{TAG:0e000a00000002002800}\n{TAG:0e0028002900040000cd0000}Tôi sẽ tiếp tục chu du và buôn bán và\nbuôn bán và chu du{TAG:0e006e0000000000} không ngừng nghỉ.{TAG:0e0028000000040000cd0000}{TAG:0e00000004000000}{TAG:0e0028000800040000cd0000}Giao thương luôn đứng đầu, không bao giờ đứng thứ hai.{TAG:0e000a0003000000}{TAG:0e0028000000040000cd0000}\nNgài Nook đã dạy tôi như thế.{TAG:0e000a0001000000} Đúng vậy, đúng vậy.{TAG:0e000a0002000000}\n{TAG:0e0028002600040000cd0000}Bạn thấy buồn cười lắm sao?",

    # 17. Kapp'n Song cancel
    ("TalkSNpc_USen/kpp/Song/SP_kpp_Song_Cancel.msbt.json", "001_04"):
        "{TAG:0e0028002600040000cd0000}Gì thế này?{TAG:0e000a0001000000} Cháu bị say sóng à?{TAG:0e000a0002000000} {TAG:0e0028000600040000cd0000}Thế thì,{TAG:0e000a0002000000}\ncứ coi bài hát của lão như khúc hát ru{TAG:0e000a0002000000} để giúp\nxoa dịu cái {TAG:0e000a001300020000cd}bụng đang cồn cào của cháu nhé.",

    # 18, 19. Kicks old chum
    ("TalkSNpc_USen/skk/SP_skk_02_Commune.msbt.json", "041"):
        "'Allo! {TAG:0e000a0001000000}Chào mừng đến với{TAG:0e006e0000000000}{TAG:0e000a0002000000} {TAG:0e0028001a00040000cd0000}Ái chà!{TAG:0e000a0002000000}\nLại là người bạn cũ của tôi rồi! {TAG:0e000a0002000000}{TAG:0e0028000600040000cd0000}Thật vui được gặp lại\nkhuôn mặt quen thuộc này.",
    ("TalkSNpc_USen/skk/SP_skk.msbt.json", "041"):
        "'Allo! {TAG:0e000a0001000000}Chào mừng đến với{TAG:0e006e0000000000}{TAG:0e000a0002000000} {TAG:0e0028001a00040000cd0000}Ái chà!{TAG:0e000a0002000000}\nLại là người bạn cũ của tôi rồi! {TAG:0e000a0002000000}{TAG:0e0028000600040000cd0000}Thật vui được gặp lại\nkhuôn mặt quen thuộc này.",

    # 20. Gulliver Amiibo
    ("TalkSNpc_USen/gul/SP_gul_Amiibo.msbt.json", "002"):
        "{TAG:0e0028001500040000cd0000}Rõ rồi! Cắm trại hả!{TAG:0e000a0001000000} Nghe có vẻ\nvui hết sảy đó.{TAG:0e00000004000000}{TAG:0e0028002000040000cd0000}Bạn vừa nói gì cơ?{TAG:0e000a0001000000} Bạn có nghe thấy\ntiếng rè rè đó không? {TAG:0e000a0002000000}{TAG:0e0028000b00040000cd0000}Là điện thoại của tôi đó.{TAG:0e000a0002000000}\nTiếng bạn cứ bị giật cục{TAG:0e006e0000000000}\n{TAG:0e000a000a000000}{TAG:0e000a000c000000}{TAG:0e0028000f00040000cd0000}{TAG:0e000000020002009600}ALÔ?{TAG:0e000a0001000000} ALÔÔÔ?{TAG:0e000a0002000000}\nTÔI KHÔNG NGHE THẤY GÌ CẢ!{TAG:0e000000020002006400}{TAG:0e00000004000000}{TAG:0e000a0009000000}{TAG:0e000a000c000000}{TAG:0e0028001200040000cd0000}{TAG:0e000000020002004b00}Trời đất. Cái máy này lúc nào cũng chập cờn.{TAG:0e000000020002006400}{TAG:0e000a0002000000}\n{TAG:0e000000030002000500}Cúp máy! {TAG:0e000a0001000000}Tút, tút, tút{TAG:0e006e0000000000}{TAG:0e00000003000200ffff}",

    # 21, 22. Redd
    ("TalkSNpc_USen/fox/SP_fox.msbt.json", "211_02"):
        "{TAG:0e0028003100040000cd0000}Tôi thích nhìn thấy ánh mắt khách hàng sáng rực lên\nkhi họ tìm thấy món đồ mình mong muốn.{TAG:0e000a0002000000} Cảm giác đó khiến mọi công sức đều đáng giá.{TAG:0e00000004000000}{TAG:0e0028003200040000cd0000}Nhưng mà đừng hiểu nhầm nhé, {TAG:0e000a0001000000}những đồng chuông Bell\nthì cũng tuyệt vời không kém đâu.",
    ("TalkSNpc_USen/fox/SP_fox_02_Commune.msbt.json", "028"):
        "{TAG:0e0028003100040000cd0000}Tôi thích nhìn thấy ánh mắt khách hàng sáng rực lên\nkhi họ tìm thấy món đồ mình mong muốn.{TAG:0e000a0002000000} Cảm giác đó khiến mọi công sức đều đáng giá.{TAG:0e00000004000000}{TAG:0e0028003200040000cd0000}Nhưng mà đừng hiểu nhầm nhé, {TAG:0e000a0001000000}những đồng chuông Bell\nthì cũng tuyệt vời không kém đâu.",

    # 23, 24, 25, 26. C.J.
    ("TalkSNpc_USen/bey/SP_bey_event.msbt.json", "037"):
        "{TAG:0e0028002400040000cd0000}Yo! {TAG:0e000a0002000000}Có chuyện gì thế, các fan thể thao biển! {TAG:0e000a0002000000}Tôi là {TAG:0e000000030002000300}C.J.\n{TAG:0e00000003000200ffff}đang truyền hình trực tiếp cho các bạn đây{TAG:0e006e0000000000}{TAG:0e000a0002000000} {TAG:0e0028002700040000cd0000}Khoan đã, DĨ NHIÊN\nlà tôi đang trực tiếp rồi. {TAG:0e000a0002000000}Tôi đứng ngay đây mà.{TAG:0e00000004000000}{TAG:0e0028003700040000cd0000}Dù sao đi nữa, {TAG:0e000a0002000000}tôi đang dẫn chương trình cho sự kiện mở màn mùa thể thao biển {TAG:0e006e0011000000},\n{TAG:0e000a0002000000}{TAG:0e000000030002000100}Giải Đấu Câu Cá{TAG:0e00000003000200ffff}!{TAG:0e00000004000000}{TAG:0e0028001800040000cd0000}Hãy lau sáng những lưỡi câu và chuẩn bị sẵn cần câu máy đi nhé, vì từ bây giờ\ncho đến {TAG:0e000000030002000100}{TAG:0e005a002500020001cd} {TAG:0e006e001500020001cd}{TAG:0e00000003000200ffff}, {TAG:0e000a0002000000}giải đấu chính thức BẮT ĐẦU!",

    ("TalkSNpc_USen/bey/SP_bey_event.msbt.json", "140"):
        "{TAG:0e0028003600040000cd0000}Ai đã sẵn sàng cho môn thể thao biển nào?{TAG:0e000a00000002002800}\n{TAG:0e0028000700040000cd0000}Bạn chứ ai! {TAG:0e000a0001000000}Nyuk {TAG:0e000a0001000000}nyuk!{TAG:0e00000004000000}{TAG:0e0028001800040000cd0000}Yo, tôi là {TAG:0e000000030002000300}C.J.{TAG:0e00000003000200ffff} và tôi đang dẫn dắt{TAG:0e006e0000000000}{TAG:0e000a0002000000}cho\n{TAG:0e000000030002000100}GIẢI ĐẤU CÂU CÁ{TAG:0e00000003000200ffff}!{TAG:0e000a00000002002800} Đỉnh cao của\nthể thao sông biển{TAG:0e000a0001000000}{TAG:0e0028003900040000cd0000}—khoan đã một chút.{TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}Chẳng phải lúc nãy tôi thấy bạn đang câu cá hăng say lắm sao?\nĐúng rồi! {TAG:0e000a0002000000}Tôi thấy rồi!{TAG:0e000a00000002002800} {TAG:0e0028002500040000cd0000}Bạn thực sự đã dốc hết sức mình đấy!{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Thế nào rồi? {TAG:0e000a0002000000}Vui chứ? {TAG:0e000a0001000000}Nyuk!",

    ("TalkSNpc_USen/bey/SP_bey_event.msbt.json", "159"):
        "{TAG:0e0028003600040000cd0000}Yo! {TAG:0e000a0002000000}Có chuyện gì thế! {TAG:0e000a0002000000}Tôi là {TAG:0e000000030002000300}C.J.{TAG:0e00000003000200ffff}, và tôi ở đây\ndẫn dắt{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028000700040000cd0000}cho {TAG:0e000000030002000100}GIẢI ĐẤU CÂU CÁ{TAG:0e00000003000200ffff}!{TAG:0e000a00000002002800}\nĐỉnh cao của{TAG:0e000a0001000000}{TAG:0e0028003900040000cd0000}—khoan đã một chút.{TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}Chẳng phải lúc nãy tôi thấy bạn đang câu cá hăng say lắm sao?\nĐúng rồi! {TAG:0e000a0002000000}Tôi thấy rồi!{TAG:0e000a00000002002800} {TAG:0e0028002500040000cd0000}Bạn thực sự đã dốc hết sức mình đấy!{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Thế nào rồi? {TAG:0e000a0002000000}Vui chứ? {TAG:0e000a0001000000}Nyuk!",

    ("TalkSNpc_USen/bey/SP_bey_event.msbt.json", "152"):
        "{TAG:0e0028003600040000cd0000}Yo! {TAG:0e000a0002000000}Có chuyện gì thế! {TAG:0e000a0002000000}Tôi là {TAG:0e000000030002000300}C.J.{TAG:0e00000003000200ffff}, và tôi ở đây\ndẫn dắt{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028000700040000cd0000}cho {TAG:0e000000030002000100}GIẢI ĐẤU CÂU CÁ{TAG:0e00000003000200ffff}!{TAG:0e000a00000002002800}\nĐỉnh cao của{TAG:0e000a0001000000}{TAG:0e0028003900040000cd0000}—khoan đã một chút.{TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}Chẳng phải lúc nãy tôi thấy bạn đang câu cá hăng say lắm sao?\nĐúng rồi! {TAG:0e000a0002000000}Tôi thấy rồi!{TAG:0e000a00000002002800} {TAG:0e0028002500040000cd0000}Bạn thực sự đã dốc hết sức mình đấy!{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Thế nào rồi? {TAG:0e000a0002000000}Vui chứ? {TAG:0e000a0001000000}Nyuk!",

    # 27, 28. Blathers
    ("TalkSNpc_USen/owl/SP_owl_Comment_Fossil.msbt.json", "Fossil_04664"):
        "{TAG:0e0028000600040000cd0000}Hóa thạch {TAG:0e000000030002000100}{TAG:0e00320000000400000203cd}acanthostega{TAG:0e00000003000200ffff}! {TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000}Được xem là\nmột trong những loài lưỡng cư đầu tiên trên Trái Đất,\nnó tồn tại rất lâu trước cả thời kỳ khủng long.\n{TAG:0e0028002900040000cd0000}Vì vừa mới tiến hóa từ loài cá không lâu trước đó,\nchúng vẫn còn mang và các \"bàn tay\"\ncó màng bơi rất rộng.\n{TAG:0e0028003100040000cd0000}Dũng cảm từ bỏ cuộc sống quen thuộc dưới nước\nđể dấn thân lên những vùng đất hoang sơ chưa ai biết tới{TAG:0e006e0000000000}{TAG:0e000a0003000000}\n{TAG:0e0028002800040000cd0000}chắc hẳn chúng đã vô cùng gan dạ!\n{TAG:0e0028000d00040000cd0000}Hmm{TAG:0e006e0000000000}{TAG:0e000a0004000000}{TAG:0e0028002600040000cd0000} Nhưng liệu có được tính là dũng cảm không\nkhi bản thân chẳng hề biết rõ\nmình đang làm cái gì nhỉ?",

    ("TalkSNpc_USen/owl/SP_owl_11_Museum1stTalk.msbt.json", "001_01"):
        "{TAG:0e0028002200040000cd0000}Cuối cùng thì,{TAG:0e000a00000002000d00} {TAG:0e000a000d000000}{TAG:0e000000030002000100}{TAG:0e00320004000000}{TAG:0e006e0008000000}{TAG:0e00000003000200ffff}{TAG:0f000a000d00}\n{TAG:0e000000030002000100}Bảo tàng{TAG:0e00000003000200ffff} cũng đã mở cửa! {TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000}Ngay chính trong\nngày hôm nay đây!{TAG:0e000a0002000000}\n{TAG:0e0028002200040000cd0000}Một kỳ công ấn tượng về kỹ thuật,{TAG:0e000a00000002000d00}\ntay nghề khéo léo,{TAG:0e000a00000002000d00}{TAG:0e0028003500040000cd0000} cùng trí tuệ tuyệt vời\ncủa cư dân hòn đảo, phải không nào?",

    # 29. Mabel
    ("TalkSNpc_USen/hgh/SP_hgh_00_Peddler.msbt.json", "153"):
        "{TAG:0e0028000200040000cd0000}Này, cảm ơn bạn đã ghé qua lần nữa nhé!{TAG:0e000a0003000000}\nBạn có{TAG:0e000a0002000000}{TAG:0e0028002600040000cd0000} muốn xem thêm món đồ nào không?",

    # 30, 31, 32. Tom Nook player transfer
    ("TalkSNpc_USen/rco/SP_rco_95_PlayerMoving.msbt.json", "2011"):
        "{TAG:0e0028000200040000cd0000}Vâng!{TAG:0e000a0002000000} Một {TAG:0e000000030002000100}người chơi đơn{TAG:0e00000003000200ffff} có thể chọn\n{TAG:0e000000030002000100}chuyển dọn{TAG:0e00000003000200ffff} sang một hòn đảo khác trên một\nmáy Nintendo Switch riêng biệt.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Nếu máy đích chưa có dữ liệu lưu của\ntrò chơi {TAG:0e000000030002000200}Animal Crossing: New Horizons{TAG:0e00000003000200ffff},{TAG:0e000a0001000000} người chơi sẽ đặt chân tới một hòn đảo mới.{TAG:0e0028000100040000cd0000}{TAG:0e00000004000000}Tuy nhiên,{TAG:0e000a0001000000} nếu máy đích đã có sẵn dữ liệu lưu,{TAG:0e000a0001000000}\nngười chơi có thể chuyển vào hòn đảo hiện có trên máy đó.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Có hai cách để chuyển dọn.{TAG:0e000a0002000000}\nCách thứ nhất là {TAG:0e000000030002000100}người chơi muốn chuyển dọn tự mình trao đổi trực tiếp với tôi{TAG:0e00000003000200ffff}.{TAG:0e0028000100040000cd0000}{TAG:0e00000004000000}Cách thứ hai áp dụng khi tài khoản của người chơi không còn liên kết với tài khoản người dùng trên hệ thống.{TAG:0e0028000100040000cd0000}{TAG:0e00000004000000}Trong trường hợp đó,{TAG:0e000a0001000000} {TAG:0e0028002500040000cd0000}một {TAG:0e000000030002000100}người chơi khác{TAG:0e00000003000200ffff} trên đảo có thể nói chuyện với tôi và {TAG:0e000000030002000100}thay mặt bạn bắt đầu thủ tục chuyển dọn{TAG:0e00000003000200ffff}.",

    ("TalkSNpc_USen/rco/SP_rco_95_PlayerMoving.msbt.json", "2012"):
        "{TAG:0e0028002900040000cd0000}Để chuyển sang một hòn đảo khác, bạn cần\nmột máy Nintendo Switch riêng biệt\nso với máy bạn đang sử dụng.{TAG:0e0028000100040000cd0000}{TAG:0e00000004000000}Bạn cũng sẽ cần một bản sao thứ hai của trò chơi {TAG:0e000000030002000200}Animal Crossing: New Horizons{TAG:0e00000003000200ffff}\nđang chạy trên chiếc máy đó.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Một phần của quá trình này cũng yêu cầu\nsử dụng kết nối không dây cục bộ.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Hãy chắc chắn rằng bạn có cả hai hệ máy,{TAG:0e000a0001000000}\ncả hai bản game,{TAG:0e000a0001000000} và kết nối không dây cục bộ trước khi bắt đầu nhé.",

    ("TalkSNpc_USen/rco/SP_rco_95_PlayerMoving.msbt.json", "2014"):
        "{TAG:0e0028002400040000cd0000}Chính xác!{TAG:0e000a0002000000} Để làm điều này, bạn sẽ cần dùng tùy chọn {TAG:0e000000030002000100}Chuyển dữ liệu người dùng (Transfer Your User Data){TAG:0e00000003000200ffff}\ntrên hệ thống này như một phần của thủ tục chuyển.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Trước tiên,{TAG:0e000a0001000000} trong phần cài đặt hệ thống,{TAG:0e000a0001000000} dùng tùy chọn {TAG:0e000000030002000100}Chuyển dữ liệu người dùng{TAG:0e00000003000200ffff} để chuyển người dùng sang máy đích.{TAG:0e0028000100040000cd0000}{TAG:0e00000004000000}Sau đó,{TAG:0e000a0001000000} trên máy đích,{TAG:0e000a0001000000} khởi chạy trò chơi {TAG:0e000000030002000200}Animal Crossing: New Horizons{TAG:0e00000003000200ffff}\nbằng tài khoản người dùng vừa được chuyển.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Tiếp theo,{TAG:0e000a0001000000} bắt đầu quy trình chuyển dọn trên máy đích.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Cuối cùng,{TAG:0e000a0001000000} vì dữ liệu người dùng đã chuyển đi,{TAG:0e000a0002000000} hãy nhờ {TAG:0e000000030002000100}một người chơi khác{TAG:0e00000003000200ffff} {TAG:0e000000030002000100}bắt đầu quy trình chuyển trên máy này{TAG:0e00000003000200ffff} thay mặt bạn.",

    # 33. Tom Nook Countdown
    ("TalkSNpc_USen/rco/GEvent/SP_rco_GEvent_Countdown.msbt.json", "100"):
        "{TAG:0e0028000200040000cd0000}A, {TAG:0e006e0001000000}!{TAG:0e000a0002000000} Xin chào, xin chào!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Tôi đang giúp mọi người chuẩn bị cho\nsự kiện Đếm Ngược Giao Thừa hôm nay đấy!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Tôi có vài món đồ tiệc tùng rất xịn sò để chào đón năm mới, bạn hãy xem qua nhé, hm?",

    # 34. Isabelle KK Slider
    ("TalkSNpc_USen/sza/SP_sza_50_IslandEvaluation.msbt.json", "505"):
        "{TAG:0e0014000300020005cd}{TAG:0e0028001a00040000cd0000}Thật không thể tin được!{TAG:0e00000004000000}{TAG:0e0028000300040000cd0000}Cuối cùng chúng ta cũng đạt được mục tiêu\nkhiến hòn đảo thu hút được sự chú ý\ncủa ĐẠI DANH CA {TAG:0e000000030002000300}K.K. Slider{TAG:0e00000003000200ffff}!\n{TAG:0e0028000200040000cd0000}Không những thế,{TAG:0e000a0001000000} anh ấy còn nói là\nđang tìm cơ hội ghé thăm hòn đảo đấy!",

    # 35. Pavé Festivale float
    ("TalkSNpc_USen/pck/SP_pck.msbt.json", "060"):
        "{TAG:0e0028000600040000cd0000}Giờ thì bạn đã xứng đáng nhận phần thưởng\nđặc biệt nhất trần đời rồi.{TAG:0e000a0002000000} {TAG:0e000000030002000300}Pavé{TAG:0e00000003000200ffff} xin trao tặng cho bạn{TAG:0e006e0000000000}{TAG:0e000000030002000100}{TAG:0e0028000700040000cd0000}{TAG:0e00000003000200ffff} chiếc {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}Xe diễu hành Festivale{TAG:0e00000003000200ffff}!",

    # 36. Flick Queen Alexandra Birdwing
    ("TalkSNpc_USen/chy/SP_chy_daily.msbt.json", "152"):
        "{TAG:0e0028000700040000cd0000}T-thật sao?{TAG:0e000a0002000000} Bạn muốn có một bức điêu khắc về\n{TAG:0e00320002000000}{TAG:0e000000030002000100}{TAG:0e007d00000002000100}{TAG:0e00000003000200ffff}?{TAG:0e000a00000002002800}\nThiên thần bay lượn giữa cõi nhân gian chúng ta ư?\n{TAG:0e0028000400040000cd0000}Những sinh linh huy hoàng ấy tựa như lăng kính\nđể chúng ta thấu suốt vẻ đẹp thuần khiết\ncủa Cõi Trùng Côn thiêng liêng.\n{TAG:0e0028002300040000cd0000}Tôi xin thề đây sẽ là kiệt tác tuyệt mỹ{TAG:0e000a0002000000} nhất của tôi, và tôi sẽ đặt tên cho nó là {TAG:0e000000030002000100}Bướm Đuôi Cánh Nữ Hoàng Alexandra Tráng Lệ{TAG:0e00000003000200ffff}!",

    # 37. Orville post office
    ("TalkSNpc_USen/dod/SP_dod_50_PostOffice.msbt.json", "010"):
        "Ô, chào {TAG:0e006e0001000000}!\nBạn có biết là giờ đây bạn đã có thể gửi\nthư cho những người bạn từng cùng chơi không?",

    # 38. Zipper Hotel Guest
    ("TalkSNpc_USen/pyn/SP_pyn_HotelGuest.msbt.json", "102_01"):
        "{TAG:0e0028002200040000cd0000}Tưng tửng tưng!{TAG:0e000a0002000000} Xin chào, xin chào!{TAG:0e000a0002000000} Nào\nhãy vỗ tay chào đón tôi đi, chú thỏ\nmay mắn của bạn đây!{TAG:0e000a0002000000} {TAG:0e0028001600040000cd0000}{TAG:0e000000020002004b00}Hoan hô cho tôi nào!{TAG:0e000000020002006400}{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Tôi là một Chuyên Gia Nhảy Nhót Rất Quan Trọng, đến\n{TAG:0e006e0008000000} để nghỉ mát.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Nói rõ là tôi đi nghỉ ngơi nhé.{TAG:0e000a00000002002800}\n{TAG:0e0028001400040000cd0000}Tôi hứa là mình không hề trốn việc đâu!",

    # 39. Zipper inventory
    ("TalkSNpc_USen/pyn/SP_pyn.msbt.json", "020"):
        "{TAG:0e0028002600040000cd0000}Sao nào?{TAG:0e000a0002000000} Cậu đã dọn chỗ trống trong\ntúi đồ chưa vậy hả?{TAG:0e00000004000000}{TAG:0e0028000800040000cd0000}{TAG:0e000000020002004b00}Này nhóc,{TAG:0e000a0002000000} ta không thể đưa quà cho cậu nếu cậu không chịu chừa chỗ trống đâu.{TAG:0e000000020002006400}",

    # 40. Kicks amiibo cafe
    ("TalkSNpc_USen/ForCafe/Amiibo/SP_CafeAmiibo_skk.msbt.json", "101_02"):
        "{TAG:0e0028002000040000cd0000}Ái chà, {TAG:0e000000030002000300}Brewster{TAG:0e00000003000200ffff} đúng là bậc thầy trong\nnghề pha chế.{TAG:0e000a0002000000} Thật truyền cảm hứng và cuốn hút,\nbạn có thấy vậy không?",

    # 41, 42. Kicks sitting cafe
    ("TalkSNpc_USen/ForCafe/Normal_Sitting/SP_CafeSitting_skk.msbt.json", "011_03"):
        "{TAG:0e0028002500040000cd0000}Làm giày cũng là cả một nghệ thuật đấy{TAG:0e006e0000000000}{TAG:0e000a0002000000} Mỗi\nđôi giày đều là độc nhất vô nhị.{TAG:0e000a0002000000} Từ cách chúng chuyển động,\ncho đến cả âm thanh chúng phát ra.{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Lắng nghe từng tiếng bước chân lách cách đặc trưng của một\nđôi giày mới{TAG:0e006e0000000000}{TAG:0e000a0002000000} Ahhh. {TAG:0e000a0002000000}Đó chính là một\ntrong những nét quyến rũ của cuộc đời này, nhỉ?{TAG:0e00000004000000}{TAG:0e0028001500040000cd0000}Và trời đất ơi, còn gì thú vị hơn\ntiếng gót giày vang vọng trong những dãy hành lang bóng loáng\ncủa một viện bảo tàng. {TAG:0e000a0002000000}Nhất là khi bạn{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028001a00040000cd0000}Ôi!{TAG:0e000a0001000000} Ừm{TAG:0e006e0000000000}{TAG:0e000a0002000000} đi đứng một cách trang nghiêm. {TAG:0e000a0002000000}{TAG:0e0028002700040000cd0000}Chắc chắn là\ntôi không hề có ý định nói \"chạy nhảy tung tăng\" đâu nhé.{TAG:0e000a0002000000}\nNhư thế thì không lịch sự chút nào. {TAG:0e000a0002000000}Tuyệt đối không.",

    ("TalkSNpc_USen/ForCafe/Normal_Sitting/SP_CafeSitting_skk.msbt.json", "021_02"):
        "{TAG:0e0028002500040000cd0000}Làm giày cũng là cả một nghệ thuật đấy{TAG:0e006e0000000000}{TAG:0e000a0002000000} Mỗi\nđôi giày đều là độc nhất vô nhị.{TAG:0e000a0002000000} Từ cách chúng chuyển động,\ncho đến cả âm thanh chúng phát ra.{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Lắng nghe từng tiếng bước chân lách cách đặc trưng của một\nđôi giày mới{TAG:0e006e0000000000}{TAG:0e000a0002000000} Ahhh. {TAG:0e000a0002000000}Đó chính là một\ntrong những nét quyến rũ của cuộc đời này, nhỉ?{TAG:0e00000004000000}{TAG:0e0028001500040000cd0000}Và trời đất ơi, còn gì thú vị hơn\ntiếng gót giày vang vọng trong những dãy hành lang bóng loáng\ncủa một viện bảo tàng. {TAG:0e000a0002000000}Nhất là khi bạn{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e00000004000000}{TAG:0e0028001a00040000cd0000}Ôi!{TAG:0e000a0001000000} Ừm{TAG:0e006e0000000000}{TAG:0e000a0002000000} đi đứng một cách trang nghiêm. {TAG:0e000a0002000000}{TAG:0e0028002700040000cd0000}Chắc chắn là\ntôi không hề có ý định nói \"chạy nhảy tung tăng\" đâu nhé.{TAG:0e000a0002000000}\nNhư thế thì không lịch sự chút nào. {TAG:0e000a0002000000}Tuyệt đối không.",

    # 43. Isabelle takeout early bird
    ("TalkSNpc_USen/ForCafe/Normal_Takeout/SP_CafeTakeout_sza.msbt.json", "001"):
        "{TAG:0e0028000200040000cd0000}Chào buổi sáng chú chim dậy sớm!{TAG:0e000a0002000000} Thật vui khi\nthấy bạn đã thức dậy tràn đầy năng lượng!",

    # 45, 46, 47, 48. Catchphrases
    ("String_USen/Npc/STR_NNpcPhrase.msbt.json", "cat15"): "meo-oa",
    ("String_USen/Npc/STR_NNpcPhrase.msbt.json", "cow00"): "bò-ò",
    ("String_USen/Npc/STR_NNpcPhrase.msbt.json", "dog17"): "gâu gâu",
    ("String_USen/Npc/STR_NNpcPhrase.msbt.json", "flg18"): "cậu biết đấy",

    # 49. Timmy orientation prologue
    ("Tutorials_USen/Tutorials_Prologue3_Orientation2_Rcm.msbt.json", "1001"):
        "{TAG:0e0028000000040000cd0000}Có một điều cháu cần thông báo cho bạn biết nè, {TAG:0e006e0001000000}.{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Thật không may, hành lý của bạn vẫn chưa tới nơi.{TAG:0e000a0001000000} Chuyến bay vận chuyển {TAG:0e000000030002000100}đồ đạc và nhà cửa của bạn{TAG:0e00000003000200ffff} đã bị hoãn.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Trước đây bạn từng tham gia Gói Khám Phá Đảo Hoang rồi,{TAG:0e000a0001000000} {TAG:0e0028002600040000cd0000}phải không ạ?{TAG:0e00000004000000}{TAG:0e0028003800040000cd0000}Tụi cháu rất xin lỗi vì sự bất tiện này, nhưng tối nay bạn có phiền nghỉ tạm trong lều giống mọi người không ạ?{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Đồ đạc của bạn sẽ tới vào ngày mai,{TAG:0e000a0001000000}\nvà tụi cháu sẽ rất vui lòng hỗ trợ lắp đặt mọi thứ ngay khi đó.{TAG:0e000a0002000000} {TAG:0e0028002400040000cd0000}Cảm ơn bạn đã thông cảm nhé!"
}

tag_regex = re.compile(r'\{TAG:[0-9a-fA-F]+\}')

applied_count = 0
for (frel, lbl), new_dst in fixes.items():
    fpath = os.path.join('translated', frel)
    if not os.path.exists(fpath):
        print(f"File not found: {fpath}")
        continue
    with open(fpath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Verify tag parity with raw or current if raw exists
    raw_path = os.path.join('raw', frel)
    ref_src = None
    if os.path.exists(raw_path):
        with open(raw_path, 'r', encoding='utf-8') as rf:
            raw_data = json.load(rf)
        for e in raw_data['entries']:
            if e['label'] == lbl:
                ref_src = e['src']
                break
    
    found = False
    for e in data['entries']:
        if e['label'] == lbl:
            found = True
            if ref_src:
                raw_tags = tag_regex.findall(ref_src)
                new_tags = tag_regex.findall(new_dst)
                if raw_tags != new_tags:
                    print(f"TAG MISMATCH in {frel}:{lbl}!")
                    print("RAW TAGS:", raw_tags)
                    print("NEW TAGS:", new_tags)
                    continue
            e['dst'] = new_dst
            applied_count += 1
            break
    if not found:
        print(f"Label {lbl} not found in {frel}")
    else:
        with open(fpath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Successfully applied {applied_count} / {len(fixes)} non-NNpc remediations!")
