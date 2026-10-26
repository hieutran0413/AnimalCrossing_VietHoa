import json
import os
import re

base_dir = "translated"
tag_re = re.compile(r"\{TAG:[^}]+\}")

REMEDS = {}

def add(rel_path, label, new_dst, rule=""):
    REMEDS[(rel_path, label)] = (new_dst, rule)

# ==========================================
# GROUP 1: SPECIAL NPCs & HIGH-IMPACT DIALOGUES
# ==========================================

# 1. Celeste: spend time / catching up
add(
    "TalkSNpc_USen/ForCafe/Amiibo/SP_CafeAmiibo_ows.msbt.json", "101_01",
    "{TAG:0e0028000000040000cd0000}Hai anh em mình hiếm khi có dịp dành nhiều thời gian bên nhau thế này.{TAG:0e000a0002000000} {TAG:0e0028000200040000cd0000}Được ngồi lại hàn huyên tâm sự cùng anh ấy thật là tuyệt quá!",
    "celeste_spend_time_catching_up"
)

# 2. K.K. Slider: vacation digs / right jam / catch the mood
add(
    "TalkSNpc_USen/tkkB/SP_tkkB_Spot_WherearenGarden.msbt.json", "111_04",
    "{TAG:0e0028002900040000cd0000}Cậu biết tôi đang nghĩ gì không? {TAG:0e0028000d00040000cd0000}Tôi nghĩ đã đến lúc phải đệm một giai điệu nền cho căn biệt thự nghỉ dưỡng này rồi đấy...{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Nhưng tôi vẫn chưa tìm được giai điệu thật sự ăn khớp.{TAG:0e000a00000002002800}\n{TAG:0e0028002500040000cd0000}Cách duy nhất để bắt trọn được cảm xúc nơi đây{TAG:0e000a0002000000} chính là tự tay mình sáng tác ra một khúc ca mới.",
    "kk_slider_jam_digs_catch_mood"
)

# 3. Pirate Gullivarrr: catch your drift / bucko / pay me no mind
add(
    "TalkSNpc_USen/gul/SP_gulB.msbt.json", "067",
    "{TAG:0e0028002000040000cd0000}Hả? {TAG:0e000a0002000000}Nhóc đang hỏi cái gì cơ? {TAG:0e000a0002000000}\"Đó là một bộ đồ biến hình bằng đũa phép à?\"{TAG:0e000a00000002002800}{TAG:0e0028000000040000cd0000} Ý nhóc bảo bộ cánh hải tặc oai phong này chỉ là một bộ{TAG:0e006e0000000000}{TAG:0e0028002600040000cd0000} trang phục hóa trang thôi á?{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}E rằng ta chẳng hiểu nhóc đang nói cái quái gì đâu, nhóc con à.{TAG:0e000a0002000000} Nhóc đang nói thứ tiếng kỳ quặc gì thế hả.{TAG:0e000a00000002002800}\n{TAG:0e0028000800040000cd0000}Thôi {TAG:0e000a0001000000}nhóc {TAG:0e000a0001000000}đừng {TAG:0e000a0001000000}bận {TAG:0e000a0001000000}tâm {TAG:0e000a0001000000}đến ta làm gì. {TAG:0e000a0003000000}{TAG:0e0028000000040000cd0000}Arrr!",
    "gullivarrr_pirate_drift_persona"
)

# 4. Gulliver: communicator parts / buried in sand / dig up odd spots
add(
    "TalkSNpc_USen/gul/SP_gul.msbt.json", "031_02",
    "{TAG:0e0028000d00040000cd0000}Các {TAG:0e000000030002000100}{TAG:0e00320000000400000403cd}linh kiện bộ đàm{TAG:0e00000003000200ffff} của tôi sẽ chẳng nằm lộ liễu trên mặt cát đâu.{TAG:0e000a00000002002800} {TAG:0e0028003600040000cd0000}Chúng tinh quái lắm đấy...{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}Hẳn là chúng đã bị {TAG:0e000000030002000100}chôn vùi dưới cát{TAG:0e00000003000200ffff} ở đâu đó rồi.{TAG:0e000a00000002002800} {TAG:0e0028000000040000cd0000}Cứ cầm sẵn chiếc xẻng trên tay và đào thử những {TAG:0e000000030002000100}vệt nước kỳ lạ{TAG:0e00000003000200ffff} xem sao nhé!",
    "gulliver_communicator_dig"
)

# 5. Chip (bev_2): fishy breakfast / catch my drift
add(
    "TalkSNpc_USen/ForCafe/Amiibo/SP_CafeAmiibo_bev_2.msbt.json", "101_04",
    "{TAG:0e0028000400040000cd0000}Mmm. {TAG:0e000a0002000000}Chẳng có gì tuyệt bằng một tách cà phê nóng hổi sau bữa sáng ngập tràn \"hương vị cá tươi\", nếu cậu hiểu ý tôi muốn nói là gì rồi đấy.",
    "chip_catch_my_drift"
)

# 6. Joan (boa): Grandma / hospital / catching up to me
add(
    "TalkSNpc_USen/boa/SP_boa_WherearenEvent.msbt.json", "101",
    "{TAG:0e0028002000040000cd0000}Chào cháu nhé, nhóc con.{TAG:0e000a0001000000} Cháu làm gì ở đây thế này?{TAG:0e000a0002000000} Trong người có thấy khỏe không?{TAG:0e00000004000000}{TAG:0e0028003b00040000cd0000}{TAG:0e000a0002000000}Bà á?{TAG:0e000a0004000000} {TAG:0e0028000000040000cd0000}Ồ, chẳng có gì nghiêm trọng đâu cháu ơi.{TAG:0e000a00000002002800} {TAG:0e0028002900040000cd0000}Bà làm việc đồng áng suốt bao nhiêu năm trời, chỉ vậy thôi.{TAG:0e000a0002000000} Giờ tuổi già lưng còng gối mỏi nó bắt đầu đổ bệnh ra thôi ấy mà.{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Chắc cũng một phần do bao năm qua bà cứ còng lưng gánh mấy giỏ củ cải Turnip nặng trĩu trên vai nữa.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}May mà dạo này có cháu gái bà phụ gánh đỡ việc vận chuyển, nên bà mới chỉ cần tập trung chăm sóc mùa màng thôi.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Ấy chết, bà lại già mồm nói huyên thuyên mãi rồi.{TAG:0e000a0002000000} Đừng bận tâm đến bà già này nhé.{TAG:0e000a0002000000} Bà chỉ đến đây kiểm tra sức khỏe định kỳ thứ Hai như thường lệ thôi mà.{TAG:0e000a0002000000} {TAG:0e0028002500040000cd0000}Khà khà khà...{TAG:0e006e0000000000}",
    "joan_grandma_catching_up"
)

# 7-8. Redd: cousin / cut a deal / count on it
add(
    "TalkSNpc_USen/fox/GEvent/SP_fox_GEvent_Fireworks.msbt.json", "204",
    "{TAG:0e0028003700040000cd0000}Xin lỗi nhé, quầy Xổ Số của Redd đóng cửa mất rồi.{TAG:0e000a0004000000} {TAG:0e0028001b00040000cd0000}{TAG:0e000a0002000000}Ồ!{TAG:0e000a0001000000}\nÔ kìa, chẳng phải là người anh em chí cốt của tôi đây sao!{TAG:0e000a0002000000}\n{TAG:0e0028002400040000cd0000}Dạo này khỏe không, {TAG:0e006e0001000000}?{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Ngặt nỗi bây giờ tôi lại không có thời gian để hàn huyên rồi. {TAG:0e000a0001000000}Tôi phải dọn dẹp cái quầy trò chơi nhỏ này của tôi đã.{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Cậu biết đấy, tiếc là cậu không ghé qua sớm hơn. {TAG:0e000a0001000000}Hồi nãy ai nấy đều chơi vui hết nấc với mức giá cực kỳ hời luôn.{TAG:0e00000004000000}{TAG:0e0028003300040000cd0000}Nhưng đừng lo, chúng ta sẽ còn khối cơ hội khác để bàn chuyện làm ăn béo bở mà. {TAG:0e000a0001000000}Cứ tin ở tôi đi!",
    "redd_cousin_fireworks_204"
)
add(
    "TalkSNpc_USen/fox/GEvent/SP_fox_GEvent_Fireworks.msbt.json", "205",
    "{TAG:0e0028003700040000cd0000}Xin lỗi nhé, quầy Xổ Số của Redd đóng cửa mất rồi.{TAG:0e000a0004000000} {TAG:0e0028001b00040000cd0000}{TAG:0e000a0002000000}Ồ!{TAG:0e000a0001000000}\nÔ kìa, chẳng phải là người anh em mới quen của tôi đây sao!{TAG:0e000a0002000000}\n{TAG:0e0028002400040000cd0000}Dạo này khỏe không, {TAG:0e006e0001000000}?{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Hừm...{TAG:0e006e0000000000} {TAG:0e0028002600040000cd0000}{TAG:0e000a0002000000}Không phải hồi nãy chú em tính mua vài tác phẩm nghệ thuật từ tôi sao?{TAG:0e000a0002000000} {TAG:0e0028002500040000cd0000}Tạm gác lại chuyện đó đã, hôm khác chúng ta lại bàn chuyện làm ăn nhé.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Bây giờ tôi phải thu dọn cho xong cái quầy trò chơi nhỏ này của tôi đã.{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Cậu biết đấy, tiếc là cậu không ghé qua sớm hơn. {TAG:0e000a0001000000}Hồi nãy ai nấy đều chơi vui hết nấc với mức giá cực kỳ hời luôn.{TAG:0e00000004000000}{TAG:0e0028003300040000cd0000}Nhưng đừng lo, chúng ta sẽ còn khối cơ hội khác để bàn chuyện làm ăn béo bở mà. {TAG:0e000a0001000000}Cứ tin ở tôi đi!",
    "redd_cousin_fireworks_205"
)

# 9. Blathers: patron of the arts
add(
    "TalkSNpc_USen/owl/SP_owl_00_Common.msbt.json", "406",
    "{TAG:0e0028000300040000cd0000}Hô hô! {TAG:0e000a0001000000}Tuyệt diệu làm sao!{TAG:0e000a0001000000} Ôi, một ngày ngập tràn hân hoan!{TAG:0e000a00000002002800}\n{TAG:0e0028000200040000cd0000}Đây chính là kiệt tác cuối cùng mà viện bảo tàng cần để hoàn thiện trọn vẹn bộ sưu tập nghệ thuật của chúng ta!\n{TAG:0e0028002900040000cd0000}Phòng trưng bày nghệ thuật của hòn đảo giờ đây đã được lấp đầy bởi những tác phẩm tinh túy và xuất sắc nhất của nền nghệ thuật nhân loại.\n{TAG:0e0028000400040000cd0000}Và trái tim khiêm nhường của người quản lý bảo tàng này đang dâng trào niềm tri ân vô hạn.\n{TAG:0e0028002200040000cd0000}Chính bạn, {TAG:0e000a0001000000}{TAG:0e006e0001000000},{TAG:0e000a0001000000} chính BẠN mới là một nhà bảo trợ nghệ thuật chân chính đích thực!{TAG:0e000a0002000000}{TAG:0e0028001600040000cd0000}\nTôi xin được nghiêng mình bái phục bạn!{TAG:0e000a00000002003200}{TAG:0e0028000600040000cd0000}",
    "blathers_patron_of_arts"
)

# 10. Blathers: angelfish
add(
    "TalkSNpc_USen/owl/SP_owl_Comment_Fish.msbt.json", "Fish_02247",
    "{TAG:0e0028000600040000cd0000}Loài {TAG:0e000000030002000100}{TAG:0e00320000000400000203cd}cá thần tiên{TAG:0e00000003000200ffff}{TAG:0e000a00000002001e00}{TAG:0e0028002500040000cd0000} quả thực là một sinh vật kiều diễm tuyệt vời. Hãy nhìn nét thanh tao toát lên từ những chiếc vây lộng lẫy kia xem!{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Thế nhưng trái ngược hoàn toàn với cái tên hoa mỹ ấy,{TAG:0e000a0002000000} loài sinh vật kiều diễm này lại nổi tiếng là hung hăng vô cùng...{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}Chúng chẳng ngần ngại gì việc rượt đuổi đến cùng{TAG:0e000a00000002002800}{TAG:0e0028001200040000cd0000} những chú cá bé nhỏ hơn mình!{TAG:0e00000004000000}{TAG:0e0028003a00040000cd0000}Thậm chí, chúng còn tấn công cả chính đồng loại của mình nữa cơ đấy!{TAG:0e000a0002000000}\nDường như chẳng có chú cá nào được an toàn bên cạnh những \"kẻ bắt nạt đội lốt thiên thần\" này cả.{TAG:0e00000004000000}Thật khiến người ta phải tự hỏi ai là người đã nghĩ ra cái tên đó nữa.{TAG:0e000a00000002001e00}{TAG:0e0028002700040000cd0000} Diện mạo bên ngoài{TAG:0e000a0002000000}—\nvà cả những cái tên—{TAG:0e000a0002000000}đúng là có thể đánh lừa người ta mà.",
    "blathers_angelfish_commentary"
)

# 11. Flick: chitinous patron
add(
    "TalkSNpc_USen/chy/SP_chy_event.msbt.json", "051",
    "{TAG:0e0028002000040000cd0000}Cái gì cơ?{TAG:0e000a0002000000} Vô vàn những vẻ đẹp độc bản hội tụ thế này ư?{TAG:0e000a0002000000}\nLời thỉnh cầu gửi tới thế giới côn trùng của tôi đã được hồi đáp,{TAG:0e000a0002000000}\nvà câu trả lời vang lên là \"Bzzzzzz!\"\n{TAG:0e0028003100040000cd0000}{TAG:0e000000030002000400}Có phải là lúc này chăng? {TAG:0e000a0002000000}Có phải tôi sắp được diện kiến vị thần bảo trợ mang lớp vỏ kitin vĩ đại của mình?{TAG:0e00000003000200ffff}{TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}Hừm. {TAG:0e000a0002000000}Thứ lỗi cho tôi.{TAG:0e000a0002000000} Bạn có đồng ý nhận\n{TAG:0e005a00140002000300} cho chúng không?",
    "flick_chitinous_patron"
)

# 12. Flick: choice Hold on
add(
    "TalkSNpc_USen/chy/SP_chy_event.msbt.json", "123_b",
    "Khoan đã.",
    "flick_choice_hold_on"
)

# 13. Harvey: explore and patronize co-ops
add(
    "TalkSNpc_USen/spn/SP_spn_11_Commune_LandExpansion.msbt.json", "1006_01",
    "{TAG:0e0028000d00040000cd0000}Tôi vừa nói đến đâu rồi nhỉ?{TAG:0e000a0004000000} {TAG:0e0028001a00040000cd0000}Ồ, đúng rồi!{TAG:0e000a0002000000} Đang đứng giữa khu cộng đồng mơ ước mà tất cả chúng ta cùng chung tay xây dựng!{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Giờ đây, chúng ta đã có đủ mọi gian hàng hợp tác xã đáng yêu để cậu tha hồ khám phá và ghé thăm ủng hộ bất cứ lúc nào rảnh rỗi.{TAG:0e00000004000000}{TAG:0e0028000300040000cd0000}Tôi hy vọng cậu sẽ tìm thấy những điều làm mình thích thú.{TAG:0e000a00000002002800} {TAG:0e0028002200040000cd0000}Bảo trọng nhé, hẹn gặp lại cậu sau, được chứ?",
    "harvey_patronize_coops"
)

# 14. Isabelle: bamboo caught my eye
add(
    "TalkSNpc_USen/PublicAnnouncement/SP_PublicAnnouncement_01_Sza.msbt.json", "618_01",
    "{TAG:0e0028003100040000cd0000}Sáng nay, ánh mắt mình chợt dừng lại bên một khóm tre xanh mát{TAG:0e000a0001000000} và điều đó làm mình nhớ ra một mẩu chuyện thú vị về cây cỏ đấy.\n{TAG:0e0028002600040000cd0000}Mọi người có biết khoảng thời gian này trong năm là thời điểm hoàn hảo nhất để thu hoạch tre tươi hay{TAG:0e000a0001000000} \"{TAG:0e000000030002000100}{TAG:0e00320000000400000403cd}măng xuân non{TAG:0e00000003000200ffff}\" không ạ?",
    "isabelle_bamboo_caught_eye"
)

# 15. Isabelle: keep island tidy
add(
    "TalkSNpc_USen/sza/SP_sza_50_IslandEvaluation.msbt.json", "034",
    "{TAG:0e0028002000040000cd0000}Một số ý kiến đóng góp có nhắc rằng đang có {TAG:0e000000030002000100}quá nhiều đồ đạc vứt bừa bãi khắp nơi{TAG:0e00000003000200ffff}, làm cảnh quan hòn đảo bị lộn xộn đấy ạ.\n{TAG:0e0028000000040000cd0000}Chúng mình hãy cùng nhau dọn dẹp để giữ cho hòn đảo luôn sạch đẹp và tinh tươm nhé!{TAG:0e0028000200040000cd0000} Thêm vào đó, việc này cũng mang lại lợi ích kinh tế rất tốt nữa.\n{TAG:0e0028002900040000cd0000}Cửa hàng Nook's Cranny luôn nhận thu mua lại bất kỳ món đồ nào mà mọi người không còn dùng đến hoặc không thể cất giữ trong nhà nữa đấy ạ.{TAG:0e0028000200040000cd0000}{TAG:0e000a0002000000}",
    "isabelle_tidy_island"
)

# 16. Tom Nook: hold on to belongings
add(
    "TalkSNpc_USen/rco/SP_rco_01_StartingMaingame.msbt.json", "1004",
    "{TAG:0e006e0000000000}{TAG:0e0028001a00040000cd0000}Ôi trời! {TAG:0e000a0001000000}Có vẻ như cậu đã bắt đầu nhét đầy túi đồ của mình bằng những thứ nhặt được trên đảo rồi nhỉ.{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Hành lý cũ của cậu sẽ không nhét vừa vào túi nếu cứ để thế này. Tuy nhiên, những món đồ mới này cũng có thể rất quan trọng với cậu...{TAG:0e006e0000000000}\n{TAG:0e0028001e00040000cd0000}{TAG:0e000a0002000000}Tôi biết rồi! {TAG:0e000a0001000000}Tôi sẽ tạm giữ giúp những thứ cậu đang mang theo, rồi giao lại hành lý cũ cho cậu ngay bây giờ nhé!{TAG:0e000a0002000000} {TAG:0e0028002500040000cd0000}Vâng, vâng!",
    "tom_nook_hold_on_belongings"
)

# 17. Snowman: DIY workshop
add(
    "TalkObj_USen/OBJ_Snowman.msbt.json", "113",
    "Tôi đã dùng phép thuật tuyết để đặt món đó vào túi đồ của bạn rồi. Bây giờ bạn hãy tham gia {TAG:0e000000030002000100}khóa học chế tác DIY{TAG:0e00000003000200ffff} đó đi, rồi bắt tay vào làm đồ nhé!",
    "snowman_diy_workshop"
)

# 18. Harriet: hold on to this / clear space
add(
    "TalkSNpc_USen/poo/SP_poo_Spot_WherearenMainField.msbt.json", "002_002",
    "{TAG:0e0028002000040000cd0000}Ối chà! {TAG:0e000a0002000000}Túi đồ của cậu đầy ắp mất rồi.{TAG:0e000a0002000000} {TAG:0e0028000600040000cd0000}Tạm thời tôi sẽ giữ giúp món này cho cậu nhé.{TAG:0e000a0001000000} Cậu mau đi dọn bớt chỗ trống trong túi rồi quay lại đây nha, được không?",
    "harriet_hold_on_space"
)

# 19. Phineas: take care of yard
add(
    "TalkSNpc_USen/fsl/SP_fsl_Spot_WherearenGarden.msbt.json", "119_03",
    "{TAG:0e0028002500040000cd0000}Tôi luôn cố gắng quan sát và cổ vũ mọi người khi họ làm tốt.{TAG:0e000a00000002002800} {TAG:0e0028000600040000cd0000}Điều đó cũng tiếp thêm động lực để tôi làm hết sức mình.\n{TAG:0e0028002200040000cd0000}Lấy cái sân vườn của tôi làm ví dụ nhé,{TAG:0e000a0001000000} {TAG:0e000a0002000000}tôi luôn muốn chăm chút cho nó thật chu đáo nhất có thể.{TAG:0e000a0002000000} Chà,{TAG:0e000a0001000000} có công mài sắt có ngày nên kim mà,{TAG:0e000a0001000000} {TAG:0e0028001400040000cd0000}arrrk ark ark!",
    "phineas_take_care_yard"
)

# 20. Cyrus & Reese: keep party going
add(
    "TalkSNpc_USen/alw/GEvent/SP_alw_GEvent_JuneBride.msbt.json", "085",
    "{TAG:0e0028001500040000cd0000}Tuyệt quá! {TAG:0e000a0002000000}Không khí đỉnh thật đấy!{TAG:0e000a0002000000} Mọi người ơi, chúng ta tiếp tục quẩy tiệc tưng bừng nào!",
    "cyrus_keep_party_going"
)

# 21-26. Label letters: tailors tickets & 3,000 Bells
label_letters = [
    ("101", "Cảm ơn bạn vì sự giúp đỡ hôm trước nhé. Tôi xin gửi tặng bạn một {TAG:0e00320000000400000103cd}vé tiệm may để bày tỏ lòng biết ơn của mình. Bạn có thể dùng vé này để đổi lấy một món đồ thời trang trị giá từ 3.000 Bells trở xuống tại tiệm may. Hãy nhớ sử dụng vé nhé."),
    ("102", "Cảm ơn bạn đã hỗ trợ tôi trong nghiên cứu thiết kế hôm trước nhé. Tôi xin gửi tặng bạn một {TAG:0e00320000000400000103cd}vé tiệm may để cảm ơn thời gian quý báu của bạn. Bạn có thể đổi vé lấy một món đồ trị giá từ 3.000 Bells trở xuống tại tiệm may. Chúc bạn mua sắm vui vẻ!"),
    ("103", "Tôi xin gửi tặng bạn một {TAG:0e00320000000400000103cd}vé tiệm may để nói lời cảm ơn bạn đã giúp đỡ tôi hôm trước. Bạn thực sự vô cùng tốt bụng! Bạn có thể dùng phiếu đổi lấy một món đồ trị giá từ 3.000 Bells trở xuống tại tiệm may nhé. Chúc bạn mua sắm thật vui!"),
    ("104", "Sự giúp đỡ của bạn hôm trước thực sự rất hữu ích đối với tôi. Tôi xin gửi tặng bạn hai {TAG:0e00320000000400000403cd}vé tiệm may như một món quà cảm ơn chân thành. Bạn có thể đổi lấy những món đồ thời trang trị giá từ 3.000 Bells trở xuống tại tiệm may. Chúc bạn diện đồ thật xinh!"),
    ("105", "Tôi thực sự đánh giá rất cao sự hỗ trợ thiết kế của bạn hôm trước! Tôi xin gửi tặng bạn hai {TAG:0e00320000000400000403cd}vé tiệm may để nói lời cảm ơn. Bạn có thể đổi chúng tại tiệm may lấy những món đồ trị giá từ 3.000 Bells trở xuống. Tôi rất hy vọng bạn sẽ thích và sử dụng chúng."),
    ("106", "Bạn thật tốt bụng khi đã nhiệt tình giúp đỡ tôi trong quá trình nghiên cứu thời trang hôm trước. Tôi xin gửi bạn hai {TAG:0e00320000000400000403cd}vé tiệm may để bày tỏ lòng tri ân. Hãy dùng chúng để đổi lấy những món đồ trị giá từ 3.000 Bells trở xuống tại tiệm may của các chị em tôi nhé. Chúc bạn shopping vui hết nấc!")
]
for lbl, txt in label_letters:
    add("Mail_USen/SNpc/hgc/MAIL_SNpc_hgc.msbt.json", lbl, txt, "label_tailors_ticket_bells")

# ==========================================
# GROUP 2: VILLAGERS BANNED CALQUES & PERSONAS
# ==========================================

# Jock: scorpion/tarantula take care of it
add(
    "TalkNNpc_USen/B2_Ha/React/HA_React_Poison.msbt.json", "001",
    "{TAG:0e0028001c00040000cd0000}ỐI GIỜI ƠI!{TAG:0e000a00000002002800}{TAG:0e000a0009000000} {TAG:0e0028000b00040000cd0000}Bình tĩnh đừng có hoảng loạn nhé,{TAG:0e006e0000000000}{TAG:0e000a0002000000} nhưng mà... cậu đang bị theo dõi đấy.{TAG:0e00000004000000}{TAG:0e0028000800040000cd0000}Cẩn thận!{TAG:0e000a0002000000} Trông nó như sắp lao vào tấn công kìa!{TAG:0e000a0002000000} Tính thế này đi, cậu ra tay xử lý nó đi{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028002200040000cd0000} còn tớ bọc lót phía sau cho!",
    "jock_tarantula_take_care_of_it"
)

# Jock: checking out lamp
add(
    "TalkNNpc_USen/B2_Ha/Free/HA_FreeC_FurnitureN_Genre.msbt.json", "017",
    "{TAG:0e001400020002000acd}{TAG:0e0014000200020009cd}{TAG:0e0028003800040000cd0000}Ồ...{TAG:0e006e0000000000} Cậu đang ngắm nghía món {TAG:0e007d00000002000000}{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0014000300020006cd}{TAG:0e0014000300020003cd}{TAG:0e0028001200040000cd0000} của tớ đấy à? Tớ hay bị gặp ác mộng rằng có ai đó lẻn vào ăn trộm hết cơ bắp của tớ.{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Nên bật chiếc đèn sáng trưng này sẽ giúp tớ dễ dàng kiểm tra xem cơ bắp vẫn còn nguyên vẹn hay không rồi yên tâm ngáy tiếp!",
    "jock_checking_out_muscles"
)

# Cranky: good ol' furniture
add(
    "TalkNNpc_USen/B3_Ko/Approach/KO_ApproachC_Sell.msbt.json", "102",
    "{TAG:0e0028002500040000cd0000}Bác biết là cháu sẽ giữ gìn nó cẩn thận giúp bác mà, {TAG:0e006e0005000000}. {TAG:0e000a0002000000}{TAG:0e0028000600040000cd0000}Món đồ {TAG:0e007d00000002000000} gắn bó bao năm của lão già này...{TAG:0e006e0000000000}",
    "cranky_good_ol_furniture"
)

# Cranky: hospital take care of it
add(
    "TalkNNpc_USen/B3_Ko/OneRoom/KO_Facility_Hospital.msbt.json", "201_01",
    "{TAG:0e001400020002000ecd}{TAG:0e0028002200040000cd0000}Đừng lo lắng gì cả nhé.{TAG:0e000a0002000000} Bác cháu mình sẽ chăm sóc và chữa trị cho cháu thật chu đáo, {TAG:0e006e0006000000}.{TAG:0e000a0002000000} Có lẽ vậy.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}À đùa thôi, trêu cháu tí!{TAG:0e000a0002000000} Bất kể là bệnh gì đi nữa thì bọn bác cũng sẽ giải quyết dứt điểm thôi.{TAG:0e000a0002000000} {TAG:0e0028001400040000cd0000}Gahaha!",
    "cranky_hospital_take_care"
)

# Cranky: sweat small stuff / chug along
add(
    "TalkNNpc_USen/B3_Ko/Free/KO_FreeA_Week.msbt.json", "203",
    "{TAG:0e0028002700040000cd0000}Bác chẳng bao giờ bận tâm mấy chuyện vặt vãnh đâu.{TAG:0e0028002900040000cd0000}\nPhương châm của lão già này là cứ chọn lấy một con đường rồi thong thả vững bước mà đi thôi.",
    "cranky_sweat_small_stuff"
)

# Smug: checking out place
add(
    "TalkNNpc_USen/B4_Zk/Quest/ZK_Quest_Delivery_Give.msbt.json", "309",
    "{TAG:0e0028002900040000cd0000}Cậu có nhớ lần trước tôi ghé chơi và chiêm ngưỡng nhà cậu không? {TAG:0e000a0002000000}Lúc đó tôi cứ cảm thấy dường như có điểm gì đó còn thiếu thiếu...{TAG:0e006e0000000000}\n{TAG:0e0028000700040000cd0000}Thế nên tôi đã chuẩn bị món này cho cậu đây! {TAG:0e000a0002000000}Tôi tin đây chính là mảnh ghép hoàn hảo để hoàn thiện phong cách mà cậu đang xây dựng đấy.",
    "smug_checking_out_place"
)

# Smug: DIY craze
add(
    "TalkNNpc_USen/B4_Zk/React/ZK_React_DIY.msbt.json", "020",
    "{TAG:0e0028003100040000cd0000}Thử tưởng tượng xem! {TAG:0e000a0002000000}Sẽ ra sao nếu như món đồ {TAG:0e007d00000002000002} của tôi trở thành cơn sốt DIY đình đám tiếp theo chứ!\nCậu hoàn toàn có thể góp phần tạo nên một hiện tượng mang tầm cỡ quốc tế đấy, {TAG:0e006e0005000000}!",
    "smug_diy_craze"
)

# Smug: fall reading
add(
    "TalkNNpc_USen/B4_Zk/Free/ZK_FreeB_Seasons.msbt.json", "107",
    "{TAG:0e0028000d00040000cd0000}Mùa thu giống như một nốt giao mùa lãng đãng giữa năm, cậu có thấy vậy không?{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Đây quả là khoảng thời gian lý tưởng để đắm mình đọc nốt vài cuốn sách hay và thực sự tập trung vào {TAG:0e0087000800020000cd}.",
    "smug_fall_reading_107"
)
add(
    "TalkNNpc_USen/B4_Zk/Free/ZK_FreeB_Seasons.msbt.json", "108",
    "{TAG:0e0028000d00040000cd0000}Mùa thu giống như một nốt giao mùa lãng đãng giữa năm, cậu có thấy vậy không?{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Đây quả là khoảng thời gian lý tưởng để đắm mình đọc nốt vài cuốn sách hay và thực sự tập trung vào {TAG:0e0087000800020000cd}.",
    "smug_fall_reading_108"
)

# Smug: under the weather / catch up
add(
    "TalkNNpc_USen/B4_Zk/React/ZK_React_First_Acquaintance.msbt.json", "214",
    "{TAG:0e0028001200040000cd0000}Ồ, {TAG:0e006e0003000000}...{TAG:0e006e0000000000}{TAG:0e000a00000002002800} {TAG:0e0028002300040000cd0000}Thứ lỗi cho tôi nhé, tôi rất vui khi gặp lại cậu, chỉ là người tôi đang hơi...{TAG:0e006e0000000000}{TAG:0e000a0002000000} hắtttt...{TAG:0e006e0000000000}{TAG:0e000a0002000000} hắttttt...{TAG:0e006e0000000000}\n{TAG:0e000a000a000000}{TAG:0e0028002c00040000cd0000}{TAG:0e000a000c000000}{TAG:0e00000002000200c800}HẮT-XÌ!{TAG:0e000000020002006400}{TAG:0e000a0009000000}{TAG:0e00000004000000}{TAG:0e0028002b00040000cd0000}Tôi định bảo là trong người tôi đang hơi bị cảm mạo một chút.{TAG:0e00000004000000}{TAG:0e0028002a00040000cd0000}Hôm nào khỏe lại tụi mình nhất định phải ngồi hàn huyên nhé.{TAG:0e000a0002000000} Tôi có vài tin tức sốt dẻo về hòn đảo {TAG:0e0073000000020000cd} mà tôi đang nóng lòng muốn chia sẻ cùng cậu đây.",
    "smug_under_weather_catch_up"
)

# Normal: checked out home exterior
add(
    "TalkNNpc_USen/G1_Fu/React/FU_React_AfterCoordinateNpcHouse.msbt.json", "006_01",
    "{TAG:0e0028000200040000cd0000}Mình phải cảm ơn bạn mới được!{TAG:0e000a0002000000}{TAG:0e0028000400040000cd0000} Sáng nay mình vừa ra ngắm nhìn ngoại thất mới tinh của căn nhà, và mình mê tít luôn!\nMỗi lần có ai đi ngang qua là mình lại muốn khoe ngay,{TAG:0e0028003500040000cd0000} \"Đấy, nhà xinh của mình đấy!\" Hi hi, cảm ơn bạn một lần nữa nhé, {TAG:0e006e0006000000}.",
    "normal_checked_out_exterior"
)

# Normal: fresh baked cake
add(
    "TalkNNpc_USen/G1_Fu/Free/FU_FreeF_Fireworks.msbt.json", "005",
    "{TAG:0e0028003100040000cd0000}Mình yêu cảm giác hồi hộp và rạo rực ngập tràn trong lồng ngực ngay trước khi màn pháo hoa rực rỡ bắt đầu.{TAG:0e000a0001000000} Bạn có thấy vậy không?\n{TAG:0e0028000200040000cd0000}Cảm giác ấy hệt như lúc cắt một chiếc bánh bông lan mới ra lò vậy đó, {TAG:0e006e0005000000}.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Dù bạn đã làm chiếc bánh ấy bao nhiêu lần đi chăng nữa,{TAG:0e000a0001000000} thì bạn vẫn luôn hồi hộp không biết điều gì đang đón chờ.{TAG:0e000a0002000000}{TAG:0e0028002100040000cd0000} Thật sự háo hức làm sao!",
    "normal_fresh_baked_cake"
)

# Normal: catch up on reading
add(
    "TalkNNpc_USen/G1_Fu/Free/FU_FreeA_First01.msbt.json", "020",
    "{TAG:0e0028000d00040000cd0000}Nếu thời tiết cứ tiếp tục mát mẻ thế này,{TAG:0e000a0002000000} có lẽ mình nên thư giãn trong nhà và {TAG:0e0028003600040000cd0000}tranh thủ đọc nốt mấy cuốn sách còn dang dở thôi...{TAG:0e000a0001000000}{TAG:0e006e0000000000}",
    "normal_catch_up_reading"
)

# Normal: catch up on chores
add(
    "TalkNNpc_USen/G1_Fu/Free/FU_FreeA_Week.msbt.json", "106_03",
    "{TAG:0e0028000600040000cd0000}Mình rất thích khoảng thời gian rảnh rỗi,{TAG:0e000a0002000000} mặc dù{TAG:0e0028000b00040000cd0000} mình thường dành phần lớn ngày cuối tuần để dọn dẹp việc nhà cho xong,{TAG:0e000a0002000000} {TAG:0e006e0005000000}.",
    "normal_catch_up_chores"
)

# Normal: plaza catch up
add(
    "TalkNNpc_USen/G1_Fu/Free/FU_FreeB_Spot.msbt.json", "031",
    "{TAG:0e0028003100040000cd0000}Quảng trường quả thực là một nơi tuyệt vời để gặp gỡ và hàn huyên với các cư dân khác trên đảo.{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Thỉnh thoảng mình rảo bước qua đây chỉ để xem sẽ tình cờ gặp được ai đó,{TAG:0e000a0002000000} {TAG:0e006e0005000000}.",
    "normal_plaza_catch_up"
)

# Normal: catch up with Celeste
add(
    "TalkNNpc_USen/G1_Fu/Free/FU_FreeE_Snpc.msbt.json", "018",
    "{TAG:0e0028002000040000cd0000}Ôi!{TAG:0e000a00000002002800} Mình cần phải {TAG:0e0028003900040000cd0000}tranh thủ đến gặp chị {TAG:0e000000030002000300}Celeste{TAG:0e00000003000200ffff}{TAG:0e000a0002000000} trong lúc chị ấy vẫn còn ở quanh đây mới được.{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Mình rất muốn hỏi chị ấy về một chòm sao{TAG:0e000a0002000000} mà mình đang định đưa vào một bài thơ mới...{TAG:0e000a0001000000}{TAG:0e006e0000000000}",
    "normal_catch_up_celeste"
)

# Normal: catch up in a bit
add(
    "TalkNNpc_USen/G1_Fu/Quest/FU_Quest_TreasureHunt_Talk.msbt.json", "100",
    "{TAG:0e0028000b00040000cd0000}Xin lỗi bạn nhé, mình đang tham gia trò chơi truy tìm kho báu mất rồi.\n{TAG:0e0028000600040000cd0000}Lát nữa tụi mình trò chuyện sau nha, được không bạn?",
    "normal_catch_up_in_a_bit"
)

# Peppy: so cool / take good care
add(
    "TalkNNpc_USen/G2_Ge/Approach/GE_ApproachC_Want.msbt.json", "303",
    "{TAG:0e0028003200040000cd0000}Đỉnh. Thực sự.{TAG:0e000a0002000000} Tớ nhất định sẽ nâng niu và giữ gìn món này thật cẩn thận luôn á!",
    "peppy_so_cool_take_care"
)

# Peppy: plant try hard
add(
    "TalkNNpc_USen/G2_Ge/Select/GE_Select_Present.msbt.json", "401",
    "{TAG:0e0028002400040000cd0000}A ya! Một chậu cây xinh xắn! Tớ sẽ dốc hết lòng chăm sóc cho em ấy thật tươi tốt luôn!",
    "peppy_plant_care"
)

# Peppy: missing 30 fun to catch up on
add(
    "TalkNNpc_USen/G2_Ge/React/GE_React_Missing30.msbt.json", "004_02",
    "{TAG:0e0028002000040000cd0000}Ôi! {TAG:0e00320003000000}{TAG:0e006e0003000000}!{TAG:0e000a0001000000}\n{TAG:0e0028000200040000cd0000}Lâu lắm rồi mới gặp lại nha! Cậu khỏe không thế?!{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Có phải cậu bận đi luyện tập sở thích ruột là món {TAG:0e0087000800020000cd} không đấy?\n{TAG:0e0028002600040000cd0000}Hả? Đó không phải sở thích của cậu á?{TAG:0e000a0003000000}\n{TAG:0e0028000800040000cd0000}Kệ đi! Cơ mà cậu không được biến mất tăm mất tích mà chẳng nói tiếng nào thế đâu nha!{TAG:0e00000004000000}{TAG:0e0028003500040000cd0000}Giờ cậu phải bù đắp thời gian đã mất bằng cách đi chơi với tớ đấy!{TAG:0e000a00000002003c00}\nTụi mình còn bao nhiêu là trò vui để cùng nhau quẩy bù lại đấy!",
    "peppy_missing30_catch_up_fun"
)

# Snooty: look into rumor
add(
    "TalkNNpc_USen/G3_Ot/Free/OT_FreeF_Easter.msbt.json", "100",
    "Tin tôi đi bạn yêu à, {TAG:0e0028002700040000cd0000}tôi KHÔNG thích đi buôn chuyện đầu làng cuối xóm đâu...{TAG:0e006e0000000000}{TAG:0e000a0002000000}nhưng mà{TAG:0e000a0001000000}\n{TAG:0e0028001500040000cd0000}bạn sẽ không thể tin nổi tin đồn tôi vừa hóng được đâu!\n{TAG:0e0028003400040000cd0000}Tôi nghe nói có chuyện vô cùng kỳ lạ xảy ra khi người ta đi tour đảo bằng {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}Vé Nook Miles{TAG:0e00000003000200ffff}...{TAG:0e006e0000000000}\nTôi nghe bảo là{TAG:0e006e0000000000}{TAG:0e0028003900040000cd0000} trứng màu{TAG:0e006e0000000000}{TAG:0e000a0001000000} đang chui ra từ trong các tảng đá trên mấy hòn đảo đó đấy.{TAG:0e000a0002000000}\n{TAG:0e0028001a00040000cd0000}Trứng màu đấy bạn yêu ơi! {TAG:0e000a0001000000}Từ trong ĐÁ đấy!\n{TAG:0e0028001200040000cd0000}Lại còn khá nhiều nữa cơ, tin nổi không chứ!{TAG:0e00000004000000}Bạn biết tôi còn nghe thấy gì nữa không?{TAG:0e000a0002000000}{TAG:0e0028003900040000cd0000} Nghe đâu hiện tượng ấy cũng có thể đang diễn ra ở các hòn đảo khác nữa.\n{TAG:0e0028000d00040000cd0000}Biết đâu nó cũng đang xảy ra ngay trên chính hòn đảo của chúng ta thì sao nhỉ?{TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000} Bạn nhất định phải đi tìm hiểu thử xem sao nhé, {TAG:0e006e0006000000}.",
    "snooty_look_into_rumor"
)

# Sisterly: grocery checkout
add(
    "TalkNNpc_USen/G4_An/Free/AN_FreeA_AlwaysA.msbt.json", "001_03",
    "{TAG:0e0028003200040000cd0000}Chị nhớ có lần chị vào cửa hàng tạp hóa.{TAG:0e000a0002000000} Lúc đó đang vội quá nên chị chẳng buồn lấy xe đẩy luôn.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Thế là trước khi kịp nhận ra, hai tay chị đã ôm cả đống đồ từ kem,{TAG:0e000a0001000000} dưa muối,{TAG:0e000a0001000000} bánh pizza,{TAG:0e000a0001000000} cà phê,{TAG:0e000a0001000000} trứng gà,{TAG:0e000a0001000000} bánh pancake,{TAG:0e000a0001000000} sô-cô-la...{TAG:0e006e0000000000}{TAG:0e000a0002000000} đủ thứ trên đời!{TAG:0e00000004000000}{TAG:0e0028000500040000cd0000}Chị đang ôm khư khư đống đồ đi ra quầy tính tiền thì chân bị trượt một phát.{TAG:0e000a0002000000} Chị cố giữ cái \"tháp đồ ăn\" ấy thăng bằng, nhưng mà...{TAG:0e006e0000000000} Thôi rồi lượm ơi...{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028003200040000cd0000}Dọn dẹp chiến trường ở lối đi số bốn ngay và luôn, {TAG:0e006e0005000000}!",
    "sisterly_grocery_checkout"
)

# Sisterly: check out your place
add(
    "TalkNNpc_USen/G4_An/Quest/AN_Quest_VisitP_Begin.msbt.json", "207",
    "{TAG:0e0028002500040000cd0000}Cuối cùng chị cũng có dịp sang thăm ngắm nghía chỗ ở của cậu rồi!{TAG:0e000a00000002002800} {TAG:0e0028001400040000cd0000}Ha ha ha! {TAG:0e000a0002000000}Háo hức ghê!",
    "sisterly_check_out_place"
)

# Sisterly: checking out livelier spots
add(
    "TalkNNpc_USen/G4_An/HotelGuest/AN_HotelGuest.msbt.json", "2201_01",
    "Chà chà...{TAG:0e006e0000000000}{TAG:0e0028000200040000cd0000} ĐÂY mới đúng chuẩn là một viện {TAG:0e000000030002000100}bảo tàng{TAG:0e00000003000200ffff} chứ!{TAG:0e000a0002000000} Kiểu như, khi đi du lịch chị thường thích khám phá những chỗ náo nhiệt sôi động hơn cơ, nhưng mà...{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Nhìn đâu chị cũng thấy những thứ khiến mình không tài nào rời mắt ra được.{TAG:0e000a0002000000} Chị quên cả chớp mắt luôn rồi nè, {TAG:0e006e0006000000}!",
    "sisterly_museum_livelier_spots"
)

# Sisterly: digging the vibe
add(
    "TalkNNpc_USen/G4_An/React/AN_React_First_Stranger.msbt.json", "002_01",
    "{TAG:0e0028001b00040000cd0000}Chào người bạn mới nhé!{TAG:0e000a00000002002800} {TAG:0e0028002900040000cd0000}Tên chị là {TAG:0e006e000a000000}, {TAG:0e000a0002000000}vừa mới chuyển tới từ đảo {TAG:0e0073000200020000cd}.{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}U là trời, {TAG:0e000a0002000000}{TAG:0e0073000000020000cd} nói chuẩn thật đấy!{TAG:0e000a0002000000}\n{TAG:0e0028003600040000cd0000}Hòn đảo này đỉnh chóp dã man! {TAG:0e000a0002000000}Chị cực kỳ kết bầu không khí tuyệt vời ở nơi này luôn đấy, {TAG:0e006e0005000000}.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Dù sao thì! {TAG:0e000a0002000000}Rất vui được làm quen với cậu nhé.{TAG:0e000a0002000000} {TAG:0e0028002200040000cd0000}Hẹn sớm gặp lại cậu trên đảo!",
    "sisterly_digging_the_vibe"
)

# Sisterly: gyroids not con quay
add(
    "TalkNNpc_USen/G4_An/Free/AN_FreeD_RumorOP_Action.msbt.json", "159",
    "{TAG:0e0028000200040000cd0000}Họ cứ miệt mài thế thôi,{TAG:0e000a0001000000} đào lên hết bức tượng Gyroid này đến bức tượng Gyroid khác.{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Mấy bức tượng Gyroid đúng là số một luôn.{TAG:0e000a0002000000} Chị cũng chẳng hiểu vì sao nữa, nhưng mỗi lần đứng cạnh chúng,{TAG:0e000a0001000000} chị lại cảm thấy mọi chuyện rồi sẽ ổn thỏa cả thôi.",
    "sisterly_gyroid_not_con_quay"
)

# Lazy: dig bullies
add(
    "TalkNNpc_USen/B1_Bo/Force/BO_Force_Hit.msbt.json", "003",
    "{TAG:0e0028001d00040000cd0000}Ái da!{TAG:0e000a00000002002800} {TAG:0e0028000800040000cd0000}Đừng có bắt nạt tớ chứ!{TAG:0e000a0002000000}\nTớ không thích những kẻ hay bắt nạt đâu nhé.{TAG:0e0028000900040000cd0000}{TAG:0e0028000100040000cd0000}",
    "lazy_dig_bullies"
)

# Lazy: take real good care
add(
    "TalkNNpc_USen/B1_Bo/Free/BO_FreeA_Want.msbt.json", "105_03",
    "{TAG:0e0028000600040000cd0000}A ha ha ha! Cuối cùng tớ cũng có được rồi!{TAG:0e000a00000002002800}\n{TAG:0e0028000400040000cd0000}Món {TAG:0e007d00000002000000} của tớ!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Cảm ơn cậu nhiều nhé, {TAG:0e006e0004000000}!{TAG:0e000a00000002002800}\n{TAG:0e0028002200040000cd0000}Tớ hứa sẽ nâng niu và giữ gìn em nó thật là, {TAG:0e000a0002000000}thật là, {TAG:0e000a0002000000}thật là, {TAG:0e000a0002000000}thật là, {TAG:0e000a0002000000}thật là, {TAG:0e000a0002000000}thật là, {TAG:0e000a0002000000}thật là, THẬT LÀ cẩn thận luôn!",
    "lazy_real_good_care"
)

# Lazy: approach sell take care
add(
    "TalkNNpc_USen/B1_Bo/Approach/BO_ApproachC_Sell.msbt.json", "203",
    "{TAG:0e0028000000040000cd0000}Tất cả những gì tớ mong là cậu hứa sẽ giữ gìn nó thật cẩn thận giúp tớ nhé!{TAG:0e000a0004000000} {TAG:0e0028001400040000cd0000}{TAG:0e000a0002000000}Đó là lời mà bà tớ luôn dặn đấy!",
    "lazy_approach_sell_care"
)

# Lazy: mosquito bites catching up
add(
    "TalkNNpc_USen/B1_Bo/HotelGuest/BO_HotelGuest.msbt.json", "001_01_01",
    "{TAG:0e0028002900040000cd0000}Tớ đã nóng lòng muốn ghé thăm nơi này từ lâu lắm rồi!{TAG:0e000a0003000000}{TAG:0e0028003200040000cd0000}\nHoặc là do đống nốt muỗi đốt ấy cuối cùng cũng bắt đầu ngứa ran lên làm tớ nhấp nhổm không yên.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Cơ mà, {TAG:0e000a0001000000}tớ hào hứng đi khám phá mọi ngóc ngách lắm rồi đấy!\n{TAG:0e000a0002000000}{TAG:0e0028003100040000cd0000}Tớ cá là mình sẽ tìm ra vài chỗ ăn vặt tuyệt đỉnh ở quanh đây cho mà xem, {TAG:0e006e0006000000}!",
    "lazy_mosquito_catching_up"
)

# Lazy: let's catch up
add(
    "TalkNNpc_USen/B1_Bo/HotelGuest/BO_HotelGuest.msbt.json", "002_02",
    "{TAG:0e0028002200040000cd0000}Rất vui được gặp lại cậu!{TAG:0e000a0002000000} Tên tớ là {TAG:0e006e000a000000}. Tên cậu là gì nhỉ?{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Ơ khoan đã nè...{TAG:0e006e0000000000}{TAG:0e000a0002000000} Trông cậu giống hệt như {TAG:0e006e0001000000} luôn á.{TAG:0e00000004000000}{TAG:0e0028001400040000cd0000}Thế thì đúng rồi, vì cậu chính là người đó mà! A ha ha ha!{TAG:0e000a0002000000} Mất một lúc não và mắt của tớ mới kết nối lại với nhau được.{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Gặp lại cậu vui ghê!{TAG:0e000a0002000000} Hôm nay tớ ở lại khách sạn này,{TAG:0e000a0001000000} nên khi nào cậu rảnh thì tụi mình ngồi hàn huyên tán gẫu nhé, {TAG:0e006e0006000000}!",
    "lazy_hotel_catch_up"
)

# Lazy: a lot to catch up on
add(
    "TalkNNpc_USen/B1_Bo/HotelGuest/BO_HotelGuest.msbt.json", "103_03",
    "{TAG:0e0028002500040000cd0000}Lâu lắm rồi tụi mình chưa ngồi trò chuyện với nhau nhỉ? Tụi mình có bao nhiêu là chuyện để kể cho nhau nghe đấy, {TAG:0e006e0001000000}!{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}Vì tớ chỉ ở đây hôm nay thôi,{TAG:0e000a0001000000} nên tụi mình phải nói thật nhanh lên mới kịp!{TAG:0e000a0002000000} Ơ, ừm...{TAG:0e006e0000000000}{TAG:0e000a0002000000} {TAG:0e0028000f00040000cd0000}Ái chà, đầu óc tớ không chịu nổi áp lực này rồi!",
    "lazy_hotel_catch_up_103"
)

print(f"Defined {len(REMEDS)} core remediations so far.")
