import json
import os
import re

with open('tools/pending_nnpc.json', 'r', encoding='utf-8') as f:
    all_pending = json.load(f)

bo_items = [it for it in all_pending if it['file'].startswith('TalkNNpc_USen/B1_Bo')]
print(f"Total B1_Bo items to remediate: {len(bo_items)}")

tag_regex = re.compile(r'\{TAG:[0-9a-fA-F]+\}')

# Load raw files for tag validation
def get_raw_src(frel, lbl):
    rpath = os.path.join('raw', frel)
    if not os.path.exists(rpath):
        return None
    with open(rpath, 'r', encoding='utf-8') as rf:
        d = json.load(rf)
    for e in d['entries']:
        if e['label'] == lbl:
            return e['src']
    return None

bo_translations = {
    ("TalkNNpc_USen/B1_Bo/GEvent/BO_GEvent_ChristmasEve.msbt.json", "053_01"):
        "{TAG:0e0028001b00040000cd0000}{TAG:0e000a0002000000}Cho ai cơ?{TAG:0e000a0001000000} Cho tớ á?{TAG:0e000a0001000000} Quà tặng ư? Từ\nông già Noel thật sao?{TAG:0e000a0001000000} {TAG:0e0028001500040000cd0000}Oa-oa!{TAG:0e000a0001000000} Tuyệt cú\nmèo luôn!{TAG:0e000a0001000000} Chúc mừng Ngày Lễ Đồ Chơi nhé!{TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}Khoan đã, giờ cậu đang đi giao quà thay ông già Noel hả?{TAG:0e000a0002000000} {TAG:0e0028000700040000cd0000}Đó là công việc ngầu nhất trần đời luôn!{TAG:0e000a0001000000}\nCảm ơn cậu nhiều lắm nhé, {TAG:0e006e0006000000}!",

    ("TalkNNpc_USen/B1_Bo/GEvent/BO_GEvent_BirthdayP.msbt.json", "002"):
        "{TAG:0e0028000200040000cd0000}Này, {TAG:0e006e0004000000}.\nChúc mừng sinh nhật nhé!{TAG:0e000a0004000000}\n{TAG:0e0028002400040000cd0000}Hôm nay đúng là sinh nhật cậu rồi nhỉ?",

    ("TalkNNpc_USen/B1_Bo/GEvent/BO_GEvent_BirthdayP.msbt.json", "016"):
        "{TAG:0e0028000300040000cd0000}{TAG:0e00320003000000}{TAG:0e006e0004000000}!\nChúc mừng sinh nhật nhé!{TAG:0e000a0004000000} {TAG:0e006e0000000000}Hôm nay đúng là sinh nhật cậu{TAG:0e006e0000000000}{TAG:0e0028003b00040000cd0000} phải không?",

    ("TalkNNpc_USen/B1_Bo/GEvent/BO_GEvent_BirthdayP.msbt.json", "026"):
        "{TAG:0e0028000200040000cd0000}Hôm qua là sinh nhật của cậu đúng không,{TAG:0e000a0002000000}\n{TAG:0e006e0004000000}?{TAG:0e00000004000000}Hôm qua tớ chưa kịp chúc, nên giờ tớ chúc bù nè! {TAG:0e0028001600040000cd0000}Chúc mừng sinh nhật nhé!!!",

    ("TalkNNpc_USen/B1_Bo/GEvent/BO_GEvent_BirthdayP_G.msbt.json", "014"):
        "{TAG:0e0028000200040000cd0000}Có sinh nhật đúng vào ngày Đầu Năm Mới\nnghe chừng vui ghê luôn á!{TAG:0e00000004000000}{TAG:0e0028002100040000cd0000}Chúc mừng năm mới!{TAG:0e000a0004000000} {TAG:0e0028002100040000cd0000}Chúc mừng sinh nhật nhé!{TAG:0e000a0004000000}\n{TAG:0e0028000300040000cd0000}Quá trời lời chúc mừng vui vẻ luôn ha.",

    ("TalkNNpc_USen/B1_Bo/Quest/BO_Quest_TreasureHunt_End.msbt.json", "006"):
        "{TAG:0e0028000600040000cd0000}Tuyệt quá{TAG:0e006e0000000000} Mở ra thôi nào{TAG:0e006e0000000000}{TAG:0e000a00000002003c00} {TAG:0e0028000400040000cd0000}Và kho báu làááá{TAG:0e006e0000000000}",

    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeD_RumorOP_Favorite.msbt.json", "001_101"):
        "{TAG:0e0028000600040000cd0000}Cậu từng nói chuyện với {TAG:0e0073000000020000cd} về\n{TAG:0e008c000b00020000cd} chưa?{TAG:0e000a00000002002800} {TAG:0e0028002600040000cd0000}Cậu có biết họ cực kỳ mê\n{TAG:0e008c000d00020000cd} không?",

    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeD_RumorOP_Favorite.msbt.json", "001_103"):
        "{TAG:0e0028000200040000cd0000}Cậu có biết ước mơ của {TAG:0e0073000000020000cd}\nlà trở thành {TAG:0e008c000d00020000cd}\ngiỏi nhất thế giới không?",

    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeD_RumorOP_Favorite.msbt.json", "180_01"):
        "{TAG:0e0028002600040000cd0000}Cậu có biết là {TAG:0e0073000000020000cd}\nđọc sách nhiều cực kỳ không?{TAG:0e00000004000000}{TAG:0e0028000400040000cd0000}Sách dày cộp toàn chữ là chữ luôn!{TAG:0e000a00000002002800}\n{TAG:0e0028001600040000cd0000}Tớ cá là họ thông thái hơn tớ\ngấp cả triệu lần luôn á!",

    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeD_RumorOP_Favorite.msbt.json", "180_02"):
        "Hóa ra {TAG:0e0073000000020000cd} {TAG:0e0028002700040000cd0000}chẳng bao giờ đọc sách cả.{TAG:0e000a0002000000} Ngay cả sách tranh cũng không,\nmà sách tranh thì hay cực kỳ luôn!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Cậu có biết nói chuyện với tớ cũng giống y như đọc sách không, {TAG:0e006e0006000000}?{TAG:0e000a0002000000} Ai quanh đây cũng thế cả.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Chỉ cần nói chuyện với tụi tớ đủ nhiều, {TAG:0e0028001400040000cd0000}là cậu coi như đã đọc hẳn BA cuốn sách dày cộp rồi đấy!{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}Cơ mà nói chuyện với tụi tớ chắc chẳng giúp cậu cộng điểm bài thu hoạch sách đâu nhỉ.",

    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeD_RumorOP_Favorite.msbt.json", "180_06"):
        "{TAG:0e0028000700040000cd0000}Cậu có biết là {TAG:0e0073000000020000cd}\nchẳng hề hứng thú gì với thể thao không?{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Nên khi hai người đi chơi cùng nhau, nhớ chọn việc gì đó không dính tới vận động nhé, {TAG:0e006e0006000000}.",

    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeD_RumorP_Favorite.msbt.json", "011_102"):
        "{TAG:0e0028000700040000cd0000}Hoan hô! {TAG:0e000a00000002002800}{TAG:0e0028000600040000cd0000}Hôm nọ tớ có tán gẫu với {TAG:0e006e000b00020000cd}, và tớ bảo là{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}cậu có biết {TAG:0e006e0003000000} cực kỳ mê {TAG:0e008c000d00020000cd} không?{TAG:0e000a00000002002800}\n{TAG:0e0028000200040000cd0000}May mà sở thích đó vẫn chẳng hề đổi thay!",

    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeD_RumorOP_Action.msbt.json", "001"):
        "{TAG:0e0028003b00040000cd0000}{TAG:0e000a0002000000}Cậu có nghe nói về chuyện\nmà {TAG:0e0073000000020000cd} vừa làm không?",

    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeD_RumorOP_Action.msbt.json", "115"):
        "Cậu có thấy họ mời hẳn một nhóm\nbạn bè từ các đảo khác sang chơi không?\nKhu vực {TAG:0e000000030002000100}sân bay{TAG:0e00000003000200ffff} hôm đó đông vui tấp nập dã man luôn!",

    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeE_Snpc.msbt.json", "011"):
        "Cậu đã đi xem buổi biểu diễn sinh nhật của {TAG:0e000000030002000300}K.K.{TAG:0e00000003000200ffff} chưa?{TAG:0e00000004000000}{TAG:0e0028000300040000cd0000}Mỗi năm chỉ có một lần duy nhất thôi đấy!{TAG:0e000a0001000000}\nCậu phải tranh thủ đi xem ngay đi nhé!",

    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeA_AlwaysB.msbt.json", "009"):
        "{TAG:0e0028002600040000cd0000}Cậu có từng thắc mắc ông già Noel\nlàm gì vào tháng Ba không?{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Tớ cá là ông ấy dẫn đàn yêu tinh đi đâu đó mát mẻ đậm chất nhiệt đới{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028001e00040000cd0000}Như Quầy Buffet Nhiệt Đới của Chummy chẳng hạn!\n{TAG:0e0028000300040000cd0000}Ở đó có cả một quầy kem dài cả cây số luôn á!{TAG:0e00000004000000}{TAG:0e0028000100040000cd0000}Ôi, nghĩ đến thôi là bụng tớ lại réo ùng ục rồi{TAG:0e006e0000000000}{TAG:0e000a0002000000} Chắc tớ phải đi làm miếng bánh ăn nhẹ đây, {TAG:0e006e0006000000}.",

    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeA_AlwaysB.msbt.json", "014"):
        "{TAG:0e0028002600040000cd0000}Cậu có từng nghe thấy ai đó\ngọi tên mình nhưng khi quay lại\nthì chẳng có ai ở đó chưa?{TAG:0e00000004000000}{TAG:0e0028001e00040000cd0000}Tớ gặp suốt luôn á!{TAG:0e000a00000002002800} {TAG:0e0028002900040000cd0000}Có lần tớ hỏi mấy nhóc sâu dưới sàn nhà xem có phải tụi nó gọi tớ không,{TAG:0e000a0001000000} nhưng tụi nó bảo không phải.{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Tụi nó bảo có thể đó là do gió đấy.{TAG:0e000a0002000000}\n{TAG:0e0028001400040000cd0000}Gió mà cũng biết tên tớ sao? Nghe ngầu ghê luôn á!",

    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeB_Seasons.msbt.json", "007"):
        "{TAG:0e0028002500040000cd0000}Tớ thích mùa đông cực kỳ luôn.{TAG:0e000a0001000000} Tuyết trắng\ntrông cứ như đường bột rắc trên mặt bánh vậy đó.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Cậu có từng nếm thử tuyết chưa?{TAG:0e000a0002000000}\nNó chẳng có vị đường gì cả, chỉ lạnh ngắt thôi.{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Nhưng nếu cậu rưới si-rô lên trên,{TAG:0e000a0001000000}\nlà có ngay món đá bào xịn xò luôn đấy, {TAG:0e006e0006000000}!",

    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeB_Weather.msbt.json", "008"):
        "{TAG:0e0028002600040000cd0000}Cậu có thích nghe tiếng mưa rơi không?{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Nó nghe cứ như tiếng bắp rang bơ đang nổ lép bép trong nồi vậy á.{TAG:0e00000004000000}{TAG:0e0028001e00040000cd0000}Làm tớ mỗi lần nghe mưa rơi là lại thấy thèm ăn vặt ghê gớm, {TAG:0e006e0006000000}!",

    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeC_FurnitureN_Genre.msbt.json", "020"):
        "{TAG:0e0028002600040000cd0000}Cậu có thấy món {TAG:0e007d00000002000000} đó không?{TAG:0e000a0002000000}\nTrông nó êm ái ghê luôn á.{TAG:0e00000004000000}{TAG:0e0028001500040000cd0000}Nếu được lăn ra đó ngủ một giấc thì\nchắc là sướng như tiên luôn, {TAG:0e006e0006000000}!",

    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeC_FurnitureN_Genre.msbt.json", "025"):
        "{TAG:0e0028002600040000cd0000}Cậu có để ý thấy món {TAG:0e007d00000002000000} này không?{TAG:0e000a0002000000}\nTrông màu sắc bắt mắt y như kẹo dẻo vậy á.{TAG:0e00000004000000}{TAG:0e0028000400040000cd0000}Không biết liếm thử một miếng có vị gì không nhỉ?{TAG:0e000a0002000000}\nĐùa thôi, tớ không ăn đâu, {TAG:0e006e0006000000}!",

    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeC_FurnitureP_Genre.msbt.json", "008"):
        "{TAG:0e0028000600040000cd0000}Tớ thích ngắm món {TAG:0e007d00000002000000} của cậu ghê.{TAG:0e000a0002000000}\nNó làm căn phòng ấm cúng hẳn lên.{TAG:0e00000004000000}{TAG:0e0028001500040000cd0000}Mỗi lần nhìn vào là tớ lại thấy thư thái lạ lùng, {TAG:0e006e0006000000}!",

    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeC_RoomH.msbt.json", "008"):
        "{TAG:0e0028002500040000cd0000}Tớ thấy đây là thời điểm chuẩn không cần chỉnh để tụ tập chơi bời thả ga đấy, cậu biết không?{TAG:0e000a0002000000}\n{TAG:0e0028001500040000cd0000}Có đồ ăn ngon và bạn bè thân thiết là nhất trần đời luôn rồi, {TAG:0e006e0006000000}!",

    ("TalkNNpc_USen/B1_Bo/Free/BO_FreeC_RoomH.msbt.json", "011"):
        "{TAG:0e0028000700040000cd0000}Tớ thích có bạn bè ghé chơi nhà lắm.{TAG:0e000a0002000000} Càng đông càng vui mà!{TAG:0e00000004000000}{TAG:0e0028001500040000cd0000}Có khi hôm nào tụi mình tổ chức đại tiệc ngủ nướng luôn đi, {TAG:0e006e0006000000}!",

    ("TalkNNpc_USen/B1_Bo/OneRoom/BO_FacilityEvent_Hospital.msbt.json", "004"):
        "{TAG:0e0028000b00040000cd0000}Bác sĩ ơi, cái bụng của cháu cứ réo ùng ục suốt thôi á.{TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}Có phải do cháu vừa mới ăn liền tù tì năm cái bánh mì kẹp xúc xích không ạ?",

    ("TalkNNpc_USen/B1_Bo/OneRoom/BO_FacilityEvent_Hospital.msbt.json", "012"):
        "{TAG:0e0028000600040000cd0000}Được bác sĩ khám cho xong là tớ thấy khỏe khoắn hẳn ra rồi.{TAG:0e00000004000000}{TAG:0e0028001e00040000cd0000}Giờ tớ có thể yên tâm về nhà ăn nhẹ bữa xế rồi nướng một giấc thật say rồi, {TAG:0e006e0006000000}!",

    ("TalkNNpc_USen/B1_Bo/OneRoom/BO_Facility_Cafe.msbt.json", "001"):
        "{TAG:0e0028000600040000cd0000}Mùi cà phê thơm lừng khắp quán luôn ha.{TAG:0e000a0002000000}\n{TAG:0e0028001e00040000cd0000}Nhưng mà tớ thích gọi thêm nhiều sữa với thật nhiều đường cơ, ngọt ngào mới đã!",

    ("TalkNNpc_USen/B1_Bo/OneRoom/BO_Facility_Cafe.msbt.json", "005"):
        "{TAG:0e0028002600040000cd0000}Cậu có thấy chiếc bánh quy bơ của bác Brewster thơm nức mũi không?{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Tớ chỉ ước được bơi trong một cốc sữa sô-cô-la khổng lồ ăn kèm bánh quy thôi á!",

    ("TalkNNpc_USen/B1_Bo/Approach/BO_ApproachC_Want.msbt.json", "101"):
        "{TAG:0e0028000700040000cd0000}A, món {TAG:0e007d00000002000000} của cậu xịn quá chừng!{TAG:0e000a0002000000}\n{TAG:0e0028002900040000cd0000}Cậu có muốn nhượng lại cho tớ không? Tớ sẽ trả cho cậu thật xứng đáng luôn đó, {TAG:0e006e0006000000}!",

    ("TalkNNpc_USen/B1_Bo/Approach/BO_ApproachB_NickName.msbt.json", "001"):
        "{TAG:0e0028002600040000cd0000}Này {TAG:0e006e0001000000}, tớ vừa nghĩ ra một biệt danh siêu dễ thương cho cậu nè!{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Từ giờ tớ gọi cậu là {TAG:0e006e0003000000} nhé? Cậu thấy thế nào?",

    ("TalkNNpc_USen/B1_Bo/Approach/BO_ApproachA_Emoticons.msbt.json", "001"):
        "{TAG:0e0028002400040000cd0000}Này {TAG:0e006e0001000000}! Tớ vừa học được một biểu cảm mới toanh từ mấy nhóc sâu dưới sàn nhà nè!{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Để tớ biểu diễn cho cậu xem nhé!",

    ("TalkNNpc_USen/B1_Bo/Conv/BO_Conv_FU.msbt.json", "005"):
        "{TAG:0e0028000600040000cd0000}Cậu vừa làm món bánh ngọt thơm thế, {TAG:0e006e0001000000}!{TAG:0e000a0002000000}\n{TAG:0e0028001e00040000cd0000}Cho tớ xin một mẩu nhỏ thôi cũng được, năn nỉ cậu đó!",

    ("TalkNNpc_USen/B1_Bo/Conv/BO_Conv_HA.msbt.json", "002"):
        "{TAG:0e0028001b00040000cd0000}Tập thể dục mệt lắm, {TAG:0e006e0001000000} ơi!{TAG:0e000a0002000000}\n{TAG:0e0028002500040000cd0000}Tớ thà nằm dài trên bãi cỏ ngắm mây trôi và nhâm nhi túi khoai tây chiên còn hơn á!",

    ("TalkNNpc_USen/B1_Bo/HotelGuest/BO_HotelGuest.msbt.json", "501_01"):
        "{TAG:0e0014000200020006cd}{TAG:0e0028002900040000cd0000}Cậu có biết là mỗi lần chỉ có hai vị khách được phép vào đây không?{TAG:0e000a0002000000}{TAG:0e0028003500040000cd0000} Độc quyền dã man luôn á.{TAG:0e00000004000000}{TAG:0e0028001500040000cd0000}Tụi mình ngầu bá cháy bọ chét luôn! Đỉnh quá đi mất thôi! Không ai chen chân vào nổi đâu nè! ♪",

    ("TalkNNpc_USen/B1_Bo/HotelGuest/BO_HotelGuest.msbt.json", "531_02"):
        "{TAG:0e0028002900040000cd0000}Cậu có biết là trứng Ngày Thỏ Phục Sinh có đủ mọi sắc màu không?{TAG:0e000a00000002002800} {TAG:0e0028003b00040000cd0000}Mỗi màu lại có một hương vị riêng nữa chứ?!{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Không biết trứng ở đây có vị gì ta{TAG:0e006e0000000000} {TAG:0e0028003400040000cd0000}Cậu nghĩ tớ có bị phạt không nếu lỡ ăn thử một quả?{TAG:0e000a0002000000} Chỉ một quả thôi mà.",

    ("TalkNNpc_USen/B1_Bo/HotelGuest/BO_HotelGuest.msbt.json", "571_01"):
        "{TAG:0e0028000700040000cd0000}Chúc mừng Ngày Lễ Đồ Chơi nhé!{TAG:0e000a0002000000} Tớ thích mấy chiếc mũ đồng điệu của mọi người ghê.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Đến thăm vào đúng dịp lễ hội thế này may mắn quá chừng luôn nhỉ?{TAG:0e000a0002000000} {TAG:0e0028000600040000cd0000}Mọi thứ trông đều lấp lánh và vui mắt hơn hẳn, {TAG:0e006e0006000000}!",

    ("TalkNNpc_USen/B1_Bo/React/BO_React_MoveOut.msbt.json", "006_01"):
        "{TAG:0e0028001b00040000cd0000}Ô,{TAG:0e000a0002000000} chào {TAG:0e006e0003000000}!{TAG:0e000a00000002002800}\n{TAG:0e0028000600040000cd0000}Cậu lại ghé thăm {TAG:0e006e0008000000} nữa đó hả?{TAG:0e00000004000000}{TAG:0e0028003700040000cd0000}Xin lỗi nhé,{TAG:0e000a0002000000} giờ tớ không đi chơi với cậu được rồi.{TAG:0e000a0002000000}\nTớ đang bận thu dọn hành lý để chuyển nhà đi đây!{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Tớ cũng chưa biết mình sẽ dọn đi đâu nữa,{TAG:0e000a0002000000} nhưng cứ đến nơi là tớ sẽ biết mình ở đó thôi mà.{TAG:0e00000004000000}Và nếu tớ không ở đó, thì{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028002200040000cd0000}tớ vẫn sẽ ở một nơi nào đó.{TAG:0e000a0002000000} Còn nếu không ở nơi nào đó, thì tớ sẽ ở chốn hư vô!{TAG:0e000a0002000000} {TAG:0e0028001400040000cd0000}Mà thế thì cũng thú vị ghê luôn á.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Chốn hư vô là nơi tối tăm mà tất cả mọi người trừ tớ đều lăn ra ngủ vài tiếng, hoặc vài ngày, hoặc sao cũng được.{TAG:0e00000004000000}Rồi đèn {TAG:0e0028001b00040000cd0000}bật sáng và tụi mình lại cùng xuất hiện ở một nơi nào đó!{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Tớ hy vọng sau này tụi mình sẽ lại cùng ở chung một nơi nào đó, rồi lại cùng nhau đi chơi, vì cậu tuyệt vời lắm!",

    ("TalkNNpc_USen/B1_Bo/React/BO_React_LookingUp.msbt.json", "002_03"):
        "{TAG:0e0028000200040000cd0000}Cậu có biết là cầu vồng xuất hiện sau cơn mưa để những đám mây có thể thư giãn sau khi làm việc vất vả không?",

    ("TalkNNpc_USen/B1_Bo/React/BO_React_Watching_Fish.msbt.json", "016"):
        "Cậu có biết là một đàn 500 con {TAG:0e00320000000400000103cd}cá piranha\nchỉ mất khoảng 5 giây để ngấu nghiến sạch 80 cân bánh pizza không?!{TAG:0e00000004000000}Tớ biết nhiều sự thật về chuyện ăn uống lắm đấy nhé.",

    ("TalkNNpc_USen/B1_Bo/Spot/BO_Spot_Gstore.msbt.json", "301"):
        "{TAG:0e0028000700040000cd0000}Cậu có nhận ra {TAG:0e000000030002000100}Tiệm Nook's Cranny\n{TAG:0e00000003000200ffff}dạo này trông to hơn hẳn không? Với lại hình như có nhiều đồ mới hơn nữa?{TAG:0e00000004000000}Có mấy món trông còn ăn được luôn cơ!\nTớ nghĩ vậy.{TAG:0e000a00000002002800} Chắc thế.{TAG:0e000a00000002002800} Có lẽ vậy.{TAG:0e000a00000002002800} Tớ cũng chẳng rõ nữa.{TAG:0e000a0002000000}{TAG:0e0028000300040000cd0000}{TAG:0e000a0002000000}\nNhưng tớ sẽ tìm hiểu cho ra, {TAG:0e006e0005000000}!",

    ("TalkNNpc_USen/B1_Bo/Spot/BO_Spot_Camp_Quest.msbt.json", "201"):
        "{TAG:0e0028000600040000cd0000}Trông cậu vui vẻ ghê.{TAG:0e000a00000002002800} {TAG:0e0028001e00040000cd0000}{TAG:0e000a0002000000}Có phải cậu đã chế tạo xong món đồ mà tụi mình nói đến rồi không?!",

    ("TalkNNpc_USen/B1_Bo/Spot/BO_Spot_Camp_Quest.msbt.json", "301"):
        "{TAG:0e0028000200040000cd0000}Món {TAG:0e007d00000002000000} mà cậu làm cho tớ xịn xò lắm luôn á. Thích ơi là thích!\nCảm ơn cậu nhé, {TAG:0e006e0006000000}."
}

applied = 0
for it in bo_items:
    key = (it['file'], it['label'])
    fpath = os.path.join('translated', it['file'])
    with open(fpath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    raw_src = get_raw_src(it['file'], it['label'])
    
    if key in bo_translations:
        new_text = bo_translations[key]
    else:
        # Fallback: clean Didja in-place if simple didja leak
        curr_dst = it['dst']
        new_text = re.sub(r'\bDidja\s+biết\b', 'Cậu có biết', curr_dst, flags=re.I)
        new_text = re.sub(r'\bDidja\s+có\s+biết\b', 'Cậu có biết', new_text, flags=re.I)
        new_text = re.sub(r'\bDidja\s+đã\s+nghe\b', 'Cậu có nghe', new_text, flags=re.I)
        new_text = re.sub(r'\bDidja\s+nghe\b', 'Cậu có nghe', new_text, flags=re.I)
        new_text = re.sub(r'\bDidja\s+thấy\b', 'Cậu có thấy', new_text, flags=re.I)
        new_text = re.sub(r'\bDidja\b', 'Cậu', new_text, flags=re.I)

    # Validate tag count and order
    if raw_src:
        raw_tags = tag_regex.findall(raw_src)
        new_tags = tag_regex.findall(new_text)
        if raw_tags != new_tags:
            print(f"TAG MISMATCH in {it['file']}:{it['label']}!")
            print("  RAW:", raw_tags)
            print("  NEW:", new_tags)
            continue
    
    for e in data['entries']:
        if e['label'] == it['label']:
            e['dst'] = new_text
            applied += 1
            break
            
    with open(fpath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Successfully applied {applied} / {len(bo_items)} B1_Bo remediations!")
