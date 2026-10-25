import json, os, re

def check_tags(src, dst):
    t_src = re.findall(r'\{TAG:[^}]+\}', src)
    t_dst = re.findall(r'\{TAG:[^}]+\}', dst)
    return t_src == t_dst

# Mapping of (rel_path, label) -> new_dst
fixes = {
    # SP_boa_Spot_WherearenGarden
    ("TalkSNpc_USen/boa/SP_boa_Spot_WherearenGarden.msbt.json", "001"):
        "{TAG:0e0028001a00040000cd0000}Chao ôi! Nơi này còn đáng yêu hơn cả những gì bà tưởng tượng nữa!{TAG:0e000a0002000000}{TAG:0e0028001500040000cd0000} Một chốn nghỉ ngơi tuyệt vời thế này có thể khiến một bà lão cảm thấy trẻ lại đấy cháu ạ.",
    ("TalkSNpc_USen/boa/SP_boa_Spot_WherearenGarden.msbt.json", "001_01"):
        "{TAG:0e0028002200040000cd0000}Được rồi, cháu ngoan, bà giao lại hết cho cháu nhé.{TAG:0e000a0002000000}{TAG:0e0028000200040000cd0000} Bà nóng lòng muốn xem căn nhà hoàn thành sẽ ra sao lắm đấy.",
    ("TalkSNpc_USen/boa/SP_boa_Spot_WherearenGarden.msbt.json", "005"):
        "{TAG:0e0028000600040000cd0000}Không phải lo đâu, cháu ngoan, ở cái tuổi xế chiều này thì chờ đợi là ngón nghề của bà rồi.{TAG:0e000a0002000000}{TAG:0e0028002900040000cd0000} Cháu cứ thong thả làm cho kỹ nhé.",
    ("TalkSNpc_USen/boa/SP_boa_Spot_WherearenGarden.msbt.json", "011"):
        "{TAG:0e0028000600040000cd0000}Nếu có một điều bà đúc kết được trong đời, thì đó là việc gì làm cẩn thận ắt sẽ thành công mỹ mãn.{TAG:0e000a0002000000}{TAG:0e0028000300040000cd0000} Cảm ơn cháu rất nhiều vì điều đó nhé, cháu ngoan.",
    ("TalkSNpc_USen/boa/SP_boa_WherearenEvent.msbt.json", "104_02"):
        "{TAG:0e0028000600040000cd0000}Bà chưa từng thấy ai ăn nhiều củ cải như đứa cháu gái cưng của bà cả.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Có lần bà làm cho con bé món salad khoai tây củ cải mà phải có ÍT NHẤT{TAG:0e000a0001000000} một nửa là củ cải.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Thế mà con bé ăn vèo một cái hết sạch rồi còn xin thêm nữa chứ.{TAG:0e000a00000002002800} {TAG:0e0028000200040000cd0000}Hyeh heh heh{TAG:0e006e0000000000}",

    # SP_boc.msbt.json
    ("TalkSNpc_USen/boc/SP_boc.msbt.json", "001"):
        "{TAG:0e0028002400040000cd0000}Xin chào! {TAG:0e000a0002000000}Tớ là {TAG:0e000000030002000300}Daisy Mae{TAG:0e00000003000200ffff}!{TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}Cậu có biết bà của tớ không, {TAG:0e000000030002000300}bà Joan{TAG:0e00000003000200ffff} ấy?{TAG:0e000a00000002002800}\n{TAG:0e0028000200040000cd0000}Bà tớ quen biết rộng lắm, nên tớ lúc nào cũng hỏi thử mọi người xem sao.\n{TAG:0e0028002900040000cd0000}Dù sao thì bà bảo tớ đã đủ lớn để phụ giúp công việc gia đình rồi, nên tớ có mặt ở đây nè!\n{TAG:0e0028001a00040000cd0000}Ôi! {TAG:0e000a0002000000}Tớ quên chưa nói với cậu nghề truyền thống của nhà tớ là gì mất rồi.{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Đó là bán củ cải đấy!{TAG:0e000a0002000000} Cậu đã nghe nói đến {TAG:0e000000030002000100}Thị trường Cổ phiếu Củ cải của bà Joan{TAG:0e00000003000200ffff} bao giờ chưa?{TAG:0e00000004000000}{TAG:0e0028002200040000cd0000}Cứ mỗi sáng Chủ nhật tớ lại mang một mẻ củ cải tươi rói tới đây, nên cậu cứ ghé qua chào tớ bất cứ lúc nào nhé!",

    ("TalkSNpc_USen/boc/SP_boc.msbt.json", "003"):
        "{TAG:0e000000020002004b00}{TAG:0e0028001200040000cd0000}Ui chao ôi, ngốc quá đi, {TAG:0e000000030002000300}Daisy Mae{TAG:0e00000003000200ffff}.{TAG:0e000a0002000000}\nLại quên bẵng mất bài rao bán hàng rồi!{TAG:0e00000004000000}{TAG:0e000000020002004b00}{TAG:0e0028002700040000cd0000}{TAG:0e000000020002004b00}Bà dặn đi dặn lại bao nhiêu lần rồi,\nđáng lẽ giờ này tớ phải thuộc làu làu rồi chứ nhỉ{TAG:0e006e0000000000}{TAG:0e000000020002006400}{TAG:0e00000004000000}{TAG:0e0028003500040000cd0000}Thế thì{TAG:0e006e0000000000} cậu có muốn nghe tớ giải thích xem {TAG:0e000000030002000100}Thị trường Cổ phiếu Củ cải của bà Joan{TAG:0e00000003000200ffff} vận hành thế nào không?",

    ("TalkSNpc_USen/boc/SP_boc.msbt.json", "005"):
        "{TAG:0e0028003900040000cd0000}{TAG:0e000000020002004b00}Ừm{TAG:0e006e0000000000} Được rồi, mày làm được mà{TAG:0e006e0000000000}{TAG:0e000000020002006400}{TAG:0e00000004000000}{TAG:0e0028003500040000cd0000}Vậy nhé! {TAG:0e000a0002000000}Củ cải là một loại củ vừa ngon vừa bổ, rất thích hợp để làm dưa muối hay nấu món hầm{TAG:0e006e0000000000}\n{TAG:0e0028001200040000cd0000}Ối!{TAG:0e000a0002000000} Bà Joan lúc nào cũng dặn là củ cải thị trường chỉ để bán kiếm lời chứ không phải để ăn. {TAG:0e000a0002000000}Tớ toàn quên khuấy đi mất!\n{TAG:0e0028002900040000cd0000}Dù sao đi nữa, nếu cậu chốt kèo đúng thời điểm, chúng có thể đem lại khoản lợi nhuận kếch xù cho tài khoản ngân hàng của cậu đấy!\n{TAG:0e0028002600040000cd0000}Tớ có nên giải thích tiếp không nhỉ?",

    ("TalkSNpc_USen/boc/SP_boc.msbt.json", "006"):
        "{TAG:0e0028001400040000cd0000}A-heeheehee! {TAG:0e000a0002000000}Tớ cũng chẳng trách cậu đâu!{TAG:0e000a0002000000}\n{TAG:0e0028000200040000cd0000}Bà Joan lúc nào cũng nói thao thao bất tuyệt với mọi người về củ cải suốt ngày ấy mà.",

    ("TalkSNpc_USen/boc/SP_boc.msbt.json", "007"):
        "{TAG:0e0028000700040000cd0000}Được rồi!{TAG:0e000a0004000000} {TAG:0e0028000d00040000cd0000}Giờ thì để xem nào{TAG:0e006e0000000000}\nCủ cải được bán theo từng bó 10 củ một.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Giá cả biến động mỗi tuần một khác, nhưng cậu có thể mua bao nhiêu bó tùy thích miễn là túi đồ còn chỗ chứa.{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Cậu mua củ cải từ tớ vào sáng Chủ nhật, rồi trong tuần có thể đem bán lại cho {TAG:0e000000030002000100}Tiệm Nook's Cranny{TAG:0e00000003000200ffff}!{TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}Cậu vẫn theo kịp chứ?",

    ("TalkSNpc_USen/boc/SP_boc.msbt.json", "008"):
        "{TAG:0e0028003400040000cd0000}Được rồi, đây là phần thực sự quan trọng, nên tớ sẽ cố gắng giải thích thật cẩn thận{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Giá củ cải tại {TAG:0e000000030002000100}Tiệm Nook's Cranny{TAG:0e00000003000200ffff} thay đổi mỗi ngày hai lần! Một giá vào buổi sáng và một giá vào buổi chiều.{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Bí quyết là phải đợi giá tăng cao hơn giá cậu đã mua của tớ rồi hãy bán! Như vậy mới có lãi.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Bà Joan lúc nào cũng dặn là muốn kiếm tiền thì phải mua rẻ bán đắt!{TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}Cậu muốn nghe nốt phần cuối không?",

    ("TalkSNpc_USen/boc/SP_boc.msbt.json", "032"):
        "{TAG:0e0028003900040000cd0000}Và phần cuối cùng, phần mà bà Joan lúc nào cũng bảo là tối quan trọng{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000c00040000cd0000}Củ cải sẽ bị thối rữa và hỏng sạch vào Chủ nhật tuần kế tiếp!{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Nên cậu phải bán hết trước ngày đó nhé, nếu không là củ cải hỏng hết và mất sạch vốn đấy!{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Tóm lại: mua vào sáng Chủ nhật, kiểm tra giá tại Tiệm Nook's Cranny hằng ngày, và bán trước Chủ nhật tuần sau!",

    ("TalkSNpc_USen/boc/SP_boc.msbt.json", "033"):
        "{TAG:0e0028000200040000cd0000}Tớ nghĩ thế là hết rồi đó{TAG:0e006e0000000000} {TAG:0e0028001a00040000cd0000}Ôi!{TAG:0e000a0002000000} {TAG:0e0028002400040000cd0000}Bà Joan cũng nhờ tớ gửi món này cho cậu đấy! Cậu kiểm tra hộp thư xem nhé!",

    ("TalkSNpc_USen/boc/SP_boc.msbt.json", "034"):
        "{TAG:0e0028002400040000cd0000}Xin chào!{TAG:0e000a00000002002800} {TAG:0e0028000000040000cd0000}Tớ là {TAG:0e000000030002000300}Daisy Mae{TAG:0e00000003000200ffff}!{TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}Cậu có biết bà Joan của tớ không? Bà bảo tớ đã đủ lớn để đi bán củ cải rồi! Cứ mỗi sáng Chủ nhật tớ lại tới đây mang theo củ cải tươi rói, cậu nhớ ghé ủng hộ nhé!",

    # SP_boc_Amiibo
    ("TalkSNpc_USen/boc/SP_boc_Amiibo.msbt.json", "101"):
        "Xin chào!{TAG:0e000a0002000000} {TAG:0e0028002200040000cd0000}Đây là {TAG:0e000000030002000300}{TAG:0e006e000a000000}{TAG:0e00000003000200ffff}, cậu cứ giao mọi chuyện củ cải cho tớ nhé!{TAG:0e000a0001000000} {TAG:0e006e0000000000}{TAG:0e0028002000040000cd0000}Hả?{TAG:0e000a0002000000} Không phải chuyện củ cải sao?{TAG:0e00000004000000}{TAG:0e0028001a00040000cd0000}Trời đất ơi!{TAG:0e000a0001000000} Cả một ngôi nhà nghỉ dưỡng ư?{TAG:0e000a0001000000} Trên một hòn đảo á?!{TAG:0e000a0001000000} Cùng với bà Joan sao?!{TAG:0e000a0002000000} {TAG:0e0028002500040000cd0000}Tớ cần phải làm gì nào?{TAG:0e00000004000000}Tớ giao hết lại cho cậu được chứ?{TAG:0e000a0002000000} {TAG:0e0028000700040000cd0000}Chao ôi,{TAG:0e000a0001000000} thế thì tuyệt quá!{TAG:0e000a0002000000} Cảm ơn cậu rất nhiều nhiều nhé!",

    ("TalkSNpc_USen/boc/SP_boc_Amiibo.msbt.json", "301"):
        "Xin chào! {TAG:0e006e000a000000} đây!{TAG:0e000a0003000000} {TAG:0e0028002500040000cd0000}Mọi chuyện củ cải cứ để hết cho{TAG:0e006e0000000000}{TAG:0e000a0003000000} {TAG:0e0028002600040000cd0000}Hả?{TAG:0e000a0001000000} Không phải về củ cải sao?{TAG:0e00000004000000}{TAG:0e0028001a00040000cd0000}Thật á?{TAG:0e000a0002000000} Một chuyến đi tới {TAG:0e006e0008000000} ư?{TAG:0e000a0003000000} {TAG:0e0028003800040000cd0000}Veeyai pea?{TAG:0e000a0003000000} Đó là một giống nông sản mới hả cậu?{TAG:0e00000004000000}{TAG:0e0028003200040000cd0000}Thật vui vì cậu đã nghĩ tới tớ, vậy nên, chắc chắn rồi.{TAG:0e000a0002000000} Tớ đoán thế?{TAG:0e000a0002000000} Tớ vừa làm xong việc nhà giúp bà Joan rồi, nên{TAG:0e006e0000000000}{TAG:0e0028002200040000cd0000} tớ sẽ qua ngay đây!",

    # SP_boc_HotelGuest
    ("TalkSNpc_USen/boc/SP_boc_HotelGuest.msbt.json", "201_01"):
        "{TAG:0e0028002500040000cd0000}Được ở trong một quán trọ tuyệt vời thế này làm tớ vui sướng khôn xiết, chỉ có điều{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028000b00040000cd0000}tớ hơi lo một chuyện{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}Tớ không nghĩ là mình có thể{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e000000020002006400}{TAG:0e0028000f00040000cd0000}tự buộc đai lưng vào buổi sáng được!{TAG:0e000000020002006400}{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}{TAG:0e0028002700040000cd0000}Tớ đã tập luyện rồi, nhưng{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028000b00040000cd0000}bình thường toàn nhờ bà Joan giúp thôi!",

    ("TalkSNpc_USen/boc/SP_boc_HotelGuest.msbt.json", "201_02"):
        "{TAG:0e0028002900040000cd0000}Dạo này tớ hay ra đồng phụ giúp bà, học cách trồng trọt các loại nông sản!{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Bà Joan bảo một ngày nào đó tớ sẽ trở thành một chủ trang trại đại tài đấy!",

    ("TalkSNpc_USen/boc/SP_boc_HotelGuest.msbt.json", "201_03"):
        "{TAG:0e0028003100040000cd0000}Hôm nay tớ hy vọng được nếm thử mấy món ăn ngon của {TAG:0e006e0008000000}!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Bà Joan luôn dặn là phải ăn uống đầy đủ mới mau lớn và khỏe mạnh được!",

    ("TalkSNpc_USen/boc/SP_boc_HotelGuest.msbt.json", "201_05"):
        "{TAG:0e0028001500040000cd0000}Căn phòng này tuyệt quá! Tớ ước gì bà Joan cũng được tận mắt nhìn thấy.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Chắc chắn bà sẽ thích mê cho mà xem!",

    # SP_boc_Spot_WherearenGarden
    ("TalkSNpc_USen/boc/SP_boc_Spot_WherearenGarden.msbt.json", "024"):
        "{TAG:0e0028001600040000cd0000}Ôi, hào hứng quá! {TAG:0e000a00000002002800}{TAG:0e0028002400040000cd0000}Cậu đang nghĩ đến cái tên mới nào thế?",

    ("TalkSNpc_USen/boc/SP_boc_Spot_WherearenGarden.msbt.json", "109"):
        "{TAG:0e0028001a00040000cd0000}Bạn cùng phòng sao? {TAG:0e000a0002000000}Ý cậu là một ai đó ngoài bà Joan ra ấy hả?{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Ai thế nhỉ, cậu nói cho tớ biết đi!",

    ("TalkSNpc_USen/boc/SP_boc_Spot_WherearenGarden.msbt.json", "119_03"):
        "{TAG:0e0028003500040000cd0000}Chiếc tạp dề của tớ trông dễ thương chứ? {TAG:0e000a0002000000}Tớ không thích tự khoe khoang đâu, nhưng phải công nhận là chiếc tạp dề này nhìn cưng xỉu luôn á!",

    ("TalkSNpc_USen/boc/SP_boc_Spot_WherearenGarden.msbt.json", "119_04"):
        "{TAG:0e0028002900040000cd0000}Tớ thường đội rổ củ cải trên đầu khi giúp bà Joan, vì làm thế dễ hơn là bưng bằng hai tay nhiều.{TAG:0e000a00000002002800} {TAG:0e0028001400040000cd0000}Lại còn rèn luyện được dáng đi siêu chuẩn nữa chứ, a-heeheehee!"
}

applied = 0
for (rel_path, label), new_dst in fixes.items():
    full_path = os.path.join('translated', rel_path)
    with open(full_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    entries = data.get('entries', data) if isinstance(data, dict) else data
    for item in entries:
        if item.get('label') == label:
            src = item.get('src', '')
            if not check_tags(src, new_dst):
                print(f"[TAG MISMATCH] {rel_path}:{label}")
                continue
            item['dst'] = new_dst
            applied += 1
            break
    with open(full_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Applied {applied} / {len(fixes)} fixes in boc/boa.")
