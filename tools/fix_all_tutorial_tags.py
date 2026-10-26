#!/usr/bin/env python3
import os, sys, json, re

TAG_RE = re.compile(r'\{TAG:[0-9a-fA-F]+\}')
REPO_ROOT = '/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa'
BASE_TRANS = os.path.join(REPO_ROOT, 'translated', 'Tutorials_USen')
BASE_RAW = os.path.join(REPO_ROOT, 'raw', 'Tutorials_USen')

FIXES = {
    'Tutorials_Prologue3_Orientation1.msbt.json': {
        '001': '{TAG:0e0028002600040000cd0000}Được rồi, mọi người đã có mặt đông đủ chưa nhỉ?{TAG:0e000a0002000000} {TAG:0e0028000d00040000cd0000}Để xem nào{TAG:0e006e0000000000}',
        '006': '{TAG:0e0028000000040000cd0000}Giờ xin nhường lại cho chú, {TAG:0e000000030002000300}chú Nook{TAG:0e00000003000200ffff}.{TAG:0e000a0002000000}\nBa nhà thám hiểm của chúng ta\nđã sẵn sàng bắt đầu rồi ạ!',
        '011': 'Nhưng{TAG:0e006e0000000000}{TAG:0e0028000700040000cd0000}việc quan trọng trước hết. {TAG:0e000a0002000000}Đúng vậy, đúng vậy!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Tôi muốn mỗi người hãy tự chọn cho mình một vị trí ưa thích. {TAG:0e000a0002000000}Đó là bước đầu tiên để cắm rễ và an cư lạc nghiệp đấy!\n{TAG:0e0028003100040000cd0000}Cứ thoải mái mơ ước lớn nhé—tôi vốn có quan hệ mật thiết trong ngành xây dựng và bất động sản, và{TAG:0e006e0000000000}\n{TAG:0e0028001200040000cd0000}À, mà tôi lại hào hứng nói trước quá rồi.{TAG:0e000a0002000000}\nChúng ta hãy cứ bắt đầu với một chiếc {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}lều{TAG:0e00000003000200ffff} đơn giản trước, được chứ?\n{TAG:0e0028002500040000cd0000}Hãy nhận chiếc {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}lều {TAG:0e00000003000200ffff}từ {TAG:0e000000030002000300}Timmy\n{TAG:0e00000003000200ffff}hoặc {TAG:0e000000030002000300}Tommy{TAG:0e00000003000200ffff} rồi chọn cho mình một mảnh đất để dựng nhé.',
        '103': '{TAG:0e0028002200040000cd0000}Xin chào, xin chào! Vậy cháu là cư dân mới của chúng ta, {TAG:0e006e0001000000} phải không?{TAG:0e00000004000000}{TAG:0e0028001600040000cd0000}Chào mừng cháu đến với {TAG:0e006e0008000000}!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Ta là {TAG:0e000000030002000300}Tom Nook{TAG:0e00000003000200ffff}, người quản lý hòn đảo này kiêm chủ tịch và CEO của Nook Inc.',
        '112_03': '{TAG:0e0028003800040000cd0000}Tuy nhiên{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028003700040000cd0000}Ngày mai chúng tôi sẽ tạm đóng cửa để thi công tòa nhà {TAG:0e000000030002000100}Dịch vụ Cư dân {TAG:0e00000003000200ffff}mới.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Cậu nên ghé qua ít nhất một lần hôm nay nhé. Hãy tận hưởng khi còn có thể!{TAG:0e0028000200040000cd0000}',
        '112_06': '{TAG:0e0028003800040000cd0000}Tuy nhiên{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028003700040000cd0000}Ngày mai tình cờ lại là đêm giao thừa đấy, nên{TAG:0e000a0002000000} nơi này sẽ đóng cửa cả ngày cho sự kiện Đếm ngược.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Vì mai đóng cửa, {TAG:0e000a0002000000}tôi rất khuyên cậu nên ghé qua ít nhất một lần hôm nay. Hãy tận hưởng nhé!{TAG:0e0028000200040000cd0000}',
        '112_07': '{TAG:0e0028003800040000cd0000}Xin cậu hãy hướng mắt{TAG:0e000a0002000000} về tòa nhà phía sau tôi{TAG:0e006e0000000000} Đó là tòa nhà {TAG:0e000000030002000100}Dịch vụ Cư dân{TAG:0e00000003000200ffff} của chúng ta.{TAG:0e00000004000000}{TAG:0e0028003700040000cd0000}Hôm nay nơi này tạm đóng cửa để chuẩn bị cho sự kiện Đếm ngược đêm giao thừa.{TAG:0e00000004000000}{TAG:0e0028001300040000cd0000}Tôi rất tiếc vì hôm nay chưa hỗ trợ được nhiều cho cậu, nhưng{TAG:0e000a0002000000} mong cậu thông cảm nhé.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Ngày mai chúng tôi sẽ mở cửa trở lại, nên{TAG:0e000a0002000000} hãy tận hưởng ngày cuối cùng của năm nhé. Và nhớ ghé thăm chúng tôi!',
        '1002': '{TAG:0e0028000200040000cd0000}Tôi biết rồi! {TAG:0e000a0001000000}Hay là chúng ta chuyển cả ngôi nhà của cậu sang luôn nhỉ?{TAG:0e000a00000002002800} {TAG:0e0028002500040000cd0000}Đúng vậy, đúng vậy! {TAG:0e000a0001000000}Trước tiên, tôi muốn gửi cậu thứ này.',
        '1003': '{TAG:0e0028000200040000cd0000}Tôi biết rồi! Sao chúng ta không chuyển cả ngôi nhà của cậu sang nhỉ? Đúng vậy, đúng vậy!{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Ngặt nỗi có một vật dụng rất quan trọng cậu sẽ cần cho việc này, {TAG:0e000a0001000000}mà túi đồ của cậu dường như đã chật kín rồi.{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Chà, quả là một bài toán hóc búa nhỉ?{TAG:0e0028000100040000cd0000}{TAG:0e00000004000000}Cậu cần một ngôi nhà để cất đồ vào thì tôi mới đưa được đồ giúp cậu dựng nhà{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028001e00040000cd0000}{TAG:0e000a0002000000}Ồ! {TAG:0e000a0001000000}Tôi nghĩ ra rồi!{TAG:0e000a0002000000} Tôi sẽ giữ tạm một món đồ giúp cậu {TAG:0e0028000200040000cd0000}và giao cho cậu những thứ cần thiết để chọn mảnh đất mới nhé!',
        '1006': '{TAG:0e0028002500040000cd0000}Để đổi lại, {TAG:0e000a0001000000}xin hãy nhận lấy {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}bộ dụng cụ chuyển nhà{TAG:0e00000003000200ffff} này!',
        '1007': '{TAG:0e0028002900040000cd0000}Cậu chỉ cần dùng {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}bộ dụng cụ chuyển nhà{TAG:0e00000003000200ffff} này để đánh dấu vị trí cậu muốn chúng tôi dựng nhà.{TAG:0e00000004000000}{TAG:0e0028003600040000cd0000}Trong lúc đó, sao cậu không nhân cơ hội này đi khám phá hòn đảo trước khi quyết định nơi an cư nhỉ?{TAG:0e00000004000000}Sau đó, {TAG:0e000a0001000000}khi đã chọn được mảnh đất ưng ý,{TAG:0e000a0001000000} hãy dùng {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}bộ dụng cụ chuyển nhà{TAG:0e00000003000200ffff},{TAG:0e000a0002000000} {TAG:0e0028003500040000cd0000}và chúng tôi sẽ dựng xong nhà cho cậu trong nháy mắt!',
        '1008': '{TAG:0e0028001a00040000cd0000}{TAG:0e00320003000000}{TAG:0e00320002000000}{TAG:0e007d00000002000000}?{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Tôi rất tiếc phải thông báo điều này,{TAG:0e000a0002000000} {TAG:0e0028002700040000cd0000}nhưng ở đây chúng tôi chưa hỗ trợ lưu trữ món đồ loại này.{TAG:0e00000004000000}{TAG:0e0028003700040000cd0000}Tôi có thể giữ giúp cậu món đồ khác không?{TAG:0e000a0002000000}\nCòn nếu không{TAG:0e006e0000000000}{TAG:0e0028002600040000cd0000}liệu cậu có đồng ý để tôi xử lý món {TAG:0e007d00000002000000} này không?',
        '1010': '{TAG:0e0028003900040000cd0000}Tôi hiểu rồi.{TAG:0e000a0002000000} Một lần nữa, rất xin lỗi cậu nhé.{TAG:0e000a0002000000} Tôi sẽ nhận lấy món {TAG:0e007d00000002000000}{TAG:0e006e0000000000}',
        '1021': 'Được rồi, {TAG:0e000a0001000000}đó là tất cả những gì chúng ta cần bàn về nơi ở của cậu.{TAG:0e000a0002000000} {TAG:0e0028000d00040000cd0000}Giờ thì,\ncòn việc gì nữa nhỉ{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028001b00040000cd0000}{TAG:0e000a0002000000}A! {TAG:0e000a0001000000}Tôi nhớ ra rồi!{TAG:0e000a0002000000} {TAG:0e0028002900040000cd0000}Đúng vậy, đúng vậy! {TAG:0e000a0001000000}Vẫn còn một vài việc vô cùng quan trọng mà chúng ta cần bàn tiếp đấy!{TAG:0e0028000000040000cd0000}',
    },
    'Tutorials_Prologue4_Orientation2_HA.msbt.json': {
        '004': "{TAG:0e0028002400040000cd0000}Cậu đã dựng lều xong rồi đấy à?{TAG:0e000a00000002002800} {TAG:0e0028002500040000cd0000}Tôi thì vẫn đang mải tìm một vị trí thật hoàn hảo đây.{TAG:0e00000004000000}{TAG:0e0028002200040000cd0000}Tôi tính sẽ tập cardio cường độ cao mỗi ngày, nên chỗ đó phải thoáng đãng và ngập tràn không khí trong lành.{TAG:0e00000004000000}{TAG:0e0028003100040000cd0000}Tôi thấy chỗ này có vẻ ổn áp đấy,{TAG:0e000a0002000000}\nnhưng chưa dám chắc{TAG:0e006e0000000000}{TAG:0e000a00000002002800} {TAG:0e0028002600040000cd0000}Cậu thấy sao hả,\n{TAG:0e000a0001000000}{TAG:0e006e0001000000}?",
        '008_03': "{TAG:0e0028000d00040000cd0000}Không biết {TAG:0e0073000100020000cd}\ndạo này thế nào rồi nhỉ?{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Chắc bạn ấy cũng đang gặp khó khăn giống tôi lúc nãy, {TAG:0e000a00000002002800}{TAG:0e0028002200040000cd0000}nên có khi cậu thử qua xem bạn ấy có cần giúp gì không nhé.",
        '022': '{TAG:0e0028002400040000cd0000}{TAG:0e000a0002000000}Ê này, {TAG:0e006e0001000000}!{TAG:0e000a00000002002800} {TAG:0e0028002600040000cd0000}Đã tìm được chỗ nào ngon lành cho tôi chưa đấy?',
    },
    'Tutorials_Prologue4_Orientation2_Rco.msbt.json': {
        '001': '{TAG:0e0028000200040000cd0000}{TAG:0e000000030002000300}Tommy {TAG:0e00000003000200ffff}hoặc {TAG:0e000000030002000300}Timmy {TAG:0e00000003000200ffff}sẽ rất vui lòng đưa cho cậu chiếc {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}lều{TAG:0e00000003000200ffff} đấy, nhé?',
        '002_01': '{TAG:0e0028000200040000cd0000}Tất cả chúng ta mới chỉ bắt đầu ở đây thôi, nên cậu cứ thoải mái dựng chiếc {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}lều {TAG:0e00000003000200ffff}ở bất kỳ vị trí nào cậu thích nhé.\n{TAG:0e0028001f00040000cd0000}Ồ! {TAG:0e000a0002000000}Ngoại trừ khu vực quảng trường này ra nhé, dĩ nhiên rồi. {TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000}Chúng ta cần một không gian chung như thế này mà, đúng không?',
        '002_02': '{TAG:0e0028002600040000cd0000}Cậu đang băn khoăn tìm một vị trí thật chuẩn xác ư? {TAG:0e000a0004000000}{TAG:0e0028002700040000cd0000}Đừng lo!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Hiện tại, cứ chọn nơi nào cậu cảm thấy ưng mắt nhất. {TAG:0e000a0002000000}Hãy tin vào trực giác của mình nhé!{TAG:0e000a0002000000} {TAG:0e0028003600040000cd0000}Cách đó luôn hiệu nghiệm với tôi đấy. {TAG:0e000a0002000000}Đúng vậy, đúng vậy!\n{TAG:0e0028003900040000cd0000}Và sau này, nếu cậu thấy không vừa ý, chúng ta hoàn toàn có thể bàn chuyện di dời sang chỗ khác mà, nhé?',
        '002_03': '{TAG:0e0028000b00040000cd0000}Tôi cũng mới đặt chân lên đảo này như cậu thôi, nên hiện tại chưa thể gợi ý điểm nào cụ thể được.\n{TAG:0e0028000d00040000cd0000}Và tôi còn một thỉnh cầu nhỏ nữa muốn nhờ cậu{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}Xin đừng nhặt bất cứ thứ gì trên mặt đất nhé. {TAG:0e000a0002000000}Và cũng đừng rung lắc cây cối đấy. {TAG:0e000a0002000000}Không được đâu, không được đâu!\n{TAG:0e0028000200040000cd0000}Chúng ta cần ký các bản cam kết quy chuẩn trước đã, nhé?',
        '004_02': '{TAG:0e000000030002000300}Timmy{TAG:0e00000003000200ffff}, {TAG:0e000000030002000300}{TAG:0e000a0001000000}Tommy{TAG:0e00000003000200ffff}{TAG:0e006e0000000000} Hai đứa có thể đi kiểm tra xem hai vị khách {TAG:0e0073000100020000cd} và {TAG:0e0073000100020001cd} của chúng ta thế nào rồi không?\\nKhi nào họ dựng lều xong, hãy dẫn họ quay lại đây nhé, đúng vậy, đúng vậy.',
        '101': '{TAG:0e0028001a00040000cd0000}Xin lỗi cậu nhé! {TAG:0e000a0002000000}Chúng tôi đang thiết lập cơ sở {TAG:0e000000030002000100}Dịch vụ Cư dân {TAG:0e00000003000200ffff}ở bên trong,\nnhưng hiện tại vẫn chưa mở cửa đón tiếp được.\n{TAG:0e0028003400040000cd0000}Xin hãy cho chúng tôi thêm một chút thời gian để chuẩn bị mọi thứ nhé.',
        '1002': '{TAG:0e0028000600040000cd0000}A, {TAG:0e006e0001000000}!{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Chắc cậu đã nghe {TAG:0e000000030002000300}Timmy\n{TAG:0e00000003000200ffff}hoặc {TAG:0e000000030002000300}Tommy{TAG:0e00000003000200ffff} nói về đồ đạc và nhà cửa của cậu rồi nhỉ?{TAG:0e00000004000000}{TAG:0e0028003800040000cd0000}Thật không may, chuyến bay chở đồ bị hoãn một chút, nên hôm nay chúng tôi chưa thể dựng nhà cho cậu được.{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}Tôi hứa ngày mai mọi thứ sẽ đến nơi đầy đủ!{TAG:0e000a0002000000} Nhưng đêm nay{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002300040000cd0000}rất mong cậu chịu khó nghỉ tạm một đêm trong lều như những người khác nhé.',
    },
    'Tutorials_Prologue4_Orientation3.msbt.json': {
        '001': '{TAG:0e0028002200040000cd0000}Chào mừng mọi người đã quay trở lại!{TAG:0e000a0002000000} Tôi hy vọng tất cả các cậu đều đã tìm được vị trí thật ưng ý để dựng tổ ấm mới của mình.\n{TAG:0e0028000200040000cd0000}Dĩ nhiên, các cậu cứ ngủ nghỉ ở đó một thời gian xem sao nhé?{TAG:0e000a0002000000} Để thực sự cảm nhận xem vị trí đó có hợp với mình không.',
        '002': '{TAG:0e0028003900040000cd0000}Và khi việc đó đã xong xuôi, chúng ta có thể chuyển sang một việc hệ trọng hơn{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Đó là tổ chức một bữa tiệc tân gia cho cả hòn đảo! {TAG:0e000a0002000000}Chúng ta sẽ mở tiệc ngay tại quảng trường này bên đống lửa trại rực rỡ nhé.',
        '005': '{TAG:0e0028000d00040000cd0000}Để xem nào{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e000000030002000300}{TAG:0e0028002500040000cd0000}Timmy{TAG:0e00000003000200ffff}, {TAG:0e0073000100020000cd}, {TAG:0e000000030002000300}Tommy{TAG:0e00000003000200ffff},\nvà {TAG:0e0073000100020001cd} có thể chuẩn bị mọi thứ ở quảng trường này.',
        '007': '{TAG:0e0028000000040000cd0000}Được rồi, mọi người.{TAG:0e000a0002000000} Bắt tay vào việc thôi nào!{TAG:0e00000004000000}{TAG:0e00320003000000}{TAG:0e006e0001000000}, cháu lại gặp ta một chút được không?',
        '011': '{TAG:0e0028000200040000cd0000}A, {TAG:0e006e0001000000}.{TAG:0e000a0002000000} Ta chỉ muốn bàn qua về những thứ chúng ta sẽ cần cho đống lửa trại.\n{TAG:0e0028000d00040000cd0000}Ta nghĩ khoảng {TAG:0e000000030002000100}10{TAG:0e00000003000200ffff} {TAG:0e000000030002000100}{TAG:0e00320000000400000403cd}cành cây khô{TAG:0e00000003000200ffff}\nlà đủ rồi đấy.{TAG:0e000a0002000000} Cháu có thể tìm thấy chúng rơi rải rác quanh đảo.\n{TAG:0e0028002500040000cd0000}Khi thấy cành cây nằm trên mặt đất, chỉ cần nhấn {TAG:0e000000030002000100}\ue0a3 {TAG:0e00000003000200ffff}để nhặt lên nhé!\n{TAG:0e0028000500040000cd0000}Trong lúc đó, ta sẽ đi khảo sát những thứ trông giống {TAG:0e006e000700020000cd} mọc trên cây. {TAG:0e000a0002000000}{TAG:0e0028003600040000cd0000}Ta đoán đó chính là {TAG:0e006e000700020001cd} thật đấy!',
        '012_04': '{TAG:0e0028002500040000cd0000}Nếu cháu quên mất mình đã gom được bao nhiêu {TAG:0e000000030002000100}cành cây{TAG:0e00000003000200ffff}, cháu có thể nhấn {TAG:0e000000030002000100}\ue0a2 {TAG:0e00000003000200ffff}để kiểm tra {TAG:0e000000030002000100}túi đồ{TAG:0e00000003000200ffff} nhé!',
        '013_01': 'Ồ—tuyệt lắm, tuyệt lắm, {TAG:0e006e0001000000}!{TAG:0e000a0002000000}\n{TAG:0e0028000200040000cd0000}Có vẻ cháu đã gom đủ số {TAG:0e000000030002000100}{TAG:0e00320000000400000403cd}cành cây khô{TAG:0e00000003000200ffff}{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028001a00040000cd0000} Hử?{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Cháu còn tìm được nhiều hơn cả số ta nhờ nữa cơ à!{TAG:0e000a0004000000}\nTa chỉ cần đúng {TAG:0e000000030002000100}10{TAG:0e00000003000200ffff} cành thôi, nhưng{TAG:0e000a0001000000} ta tin là cháu sẽ dùng số cành còn lại vào việc hữu ích khác.\n{TAG:0e0028000000040000cd0000}Giờ ta xin nhận phần chúng ta cần nhé!',
        '015': '{TAG:0e0028000500040000cd0000}Và nhắc đến chuyện sinh tồn trên hoang đảo, nhiệm vụ tiếp theo của chúng ta là tìm chút gì đó để lót dạ.\n{TAG:0e0028002500040000cd0000}Trong lúc cháu đi gom cành cây, ta đã kiểm tra loại quả mọc rất nhiều quanh đây.\n{TAG:0e0028000d00040000cd0000}Chúng nhìn giống {TAG:0e000000030002000100}{TAG:0e006e000700020001cd}{TAG:0e00000003000200ffff}, mùi thơm giống {TAG:0e000000030002000100}{TAG:0e006e000700020001cd}{TAG:0e00000003000200ffff}, và vị cũng chuẩn {TAG:0e000000030002000100}{TAG:0e006e000700020001cd}{TAG:0e00000003000200ffff}.\nThực tế thì{TAG:0e006e0000000000}{TAG:0e0028001e00040000cd0000}đó 100% không thể nghi ngờ, đích thị là {TAG:0e000000030002000100}{TAG:0e006e000700020001cd}{TAG:0e00000003000200ffff}!{TAG:0e000a00000002002800}\n{TAG:0e0028002600040000cd0000}Vậy nên, cháu hái giúp ta tầm {TAG:0e000000030002000100}6 {TAG:0e00000003000200ffff}quả được không?',
        '016': '{TAG:0e0028000200040000cd0000}Ta chắc là cháu chẳng cần hướng dẫn nhiều ở đây đâu,\nnhưng phòng trường hợp{TAG:0e006e0000000000}\n{TAG:0e0028002900040000cd0000}Nếu cháu thấy một cái cây có quả {TAG:0e000000030002000100}{TAG:0e006e000700020001cd}{TAG:0e00000003000200ffff},\ncháu có thể nhấn {TAG:0e000000030002000100}\ue0a0 {TAG:0e00000003000200ffff}để rung cây nhé. {TAG:0e000a0002000000}Sau đó\ncứ việc nhặt trái rụng dưới đất lên thôi!\n{TAG:0e0028002200040000cd0000}Ta tin chắc cháu sẽ sớm hái đủ {TAG:0e000000030002000100}{TAG:0e006e000700020001cd} {TAG:0e00000003000200ffff}cho cả đảo thôi.',
        '021_02': '{TAG:0e0028000200040000cd0000}Cháu làm tốt lắm, nhưng nhớ hái đủ tổng cộng {TAG:0e000000030002000100}6 {TAG:0e006e000700020001cd} {TAG:0e00000003000200ffff}nhé để chúng ta có đủ phần cho tất cả mọi người.',
        '042_03': '{TAG:0e000a000c000000}                  Chuẩn bị{TAG:0e006e0000000000}BẮT ĐẦU!',
        '043_02': '{TAG:0e0028000000040000cd0000}Bây giờ đến phần bỏ phiếu.{TAG:0e000a0002000000} Ta sẽ đọc từng cái tên theo thứ tự, {TAG:0e0028000200040000cd0000}và cháu hãy vỗ tay cho cái tên mà cháu thấy ưng ý nhất nhé.',
        '045_01_02': '{TAG:0e0014000300020006cd}Được rồi, {TAG:0e006e0001000000}{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Vì cháu đã chứng minh được sự sáng tạo qua việc đặt tên cho đảo {TAG:0e006e0009000000}{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}ta muốn nhờ cậy vào cháu cho những quyết định trọng đại tiếp theo của hòn đảo này.{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Đúng vậy, đúng vậy! Ta xin trân trọng tuyên bố cháu chính là {TAG:0e000000030002000100}Đại diện Cư dân\n{TAG:0e00000003000200ffff}của đảo {TAG:0e006e0009000000}!',
        '054': '{TAG:0e0028000200040000cd0000}Ngày mai chúng ta sẽ có một ngày vô cùng bận rộn và thú vị đấy, nên tối nay cháu nhớ nghỉ ngơi thật thoải mái nhé.\n{TAG:0e0028001200040000cd0000}Đúng vậy, đúng vậy, ta cũng dặn dò xong xuôi rồi.{TAG:0e000a00000002002800}\n{TAG:0e0028002200040000cd0000}Chúc cháu ngủ ngon, {TAG:0e006e0001000000}!',
        '061_02': '{TAG:0e0028000200040000cd0000}Để sử dụng đồ dùng mới nhận hoặc đặt một món đồ nội thất, cháu cứ đứng trước nó rồi nhấn {TAG:0e000000030002000100}\ue0a0{TAG:0e00000003000200ffff}. {TAG:0e0028000500040000cd0000}Đơn giản đúng không nào?',
        '111_10': '{TAG:0e0028001a00040000cd0000}Xin lỗi cháu nhé!{TAG:0e000a00000002002800} {TAG:0e0028000200040000cd0000}Ta muốn đảm bảo rằng khởi đầu của chúng ta thật suôn sẻ, nên cháu có phiền trò chuyện với ta trước một lát không?',
    }
}

def main():
    total_fixed = 0
    for fname, fixes in FIXES.items():
        trans_file = os.path.join(BASE_TRANS, fname)
        raw_file = os.path.join(BASE_RAW, fname)
        
        with open(raw_file, 'r', encoding='utf-8') as f:
            raw_data = json.load(f)
        raw_map = {e['label']: e.get('text', e.get('src', '')) for e in raw_data['entries']}
        
        with open(trans_file, 'r', encoding='utf-8') as f:
            trans_data = json.load(f)
            
        trans_entries = trans_data['entries']
        file_fixed = 0
        
        for entry in trans_entries:
            lbl = entry.get('label')
            if lbl in fixes:
                new_dst = fixes[lbl]
                raw_text = raw_map[lbl]
                
                raw_tags = TAG_RE.findall(raw_text)
                new_tags = TAG_RE.findall(new_dst)
                
                if raw_tags != new_tags:
                    print(f"ERROR: Tag mismatch on {fname}:{lbl}")
                    print(f"  RAW TAGS: {raw_tags}")
                    print(f"  NEW TAGS: {new_tags}")
                    sys.exit(1)
                    
                entry['dst'] = new_dst
                file_fixed += 1
                total_fixed += 1
                
        with open(trans_file, 'w', encoding='utf-8') as f:
            json.dump(trans_data, f, ensure_ascii=False, indent=2)
        print(f"Updated {file_fixed} entries in {fname}")
        
    print(f"Successfully fixed all {total_fixed} entries across {len(FIXES)} files!")

if __name__ == '__main__':
    main()
