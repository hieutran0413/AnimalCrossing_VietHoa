#!/usr/bin/env python3
"""
fix_tutorials_prologue.py - Fix all remaining dropped tag translations in Tutorials_USen
Ensures 100% tag preservation (exact codes, exact order, exact count)
and natural, polished Vietnamese according to TRANSLATION_STYLE_CONTRACT.
"""

import json
import re

tag_re = re.compile(r'\{TAG:[0-9a-fA-F]+\}')

def check_tags(lbl, src, dst):
    s_tags = tag_re.findall(src)
    d_tags = tag_re.findall(dst)
    if s_tags != d_tags:
        print(f"ERROR on {lbl}:")
        print(f"  SRC tags: {s_tags}")
        print(f"  DST tags: {d_tags}")
        raise ValueError(f"Tag mismatch on {lbl}")
    return True

# 1. Tutorials_Prologue3_Orientation2_Rcm
rcm_fixes = {
    '002_03': '{TAG:0e0028002600040000cd0000}Bạn đang thắc mắc căn {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}lều {TAG:0e00000003000200ffff}của mình sẽ chiếm bao nhiêu diện tích ư?{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Hãy tưởng tượng khoảng năm người đứng kề vai nhau nhé. {TAG:0e000a0002000000}Đó chính là bề ngang của lều đấy.{TAG:0e000a0002000000}\n{TAG:0e0028002500040000cd0000}Ồ! {TAG:0e000a0001000000}Và chiều sâu thì vào khoảng ba người đứng dọc nha.',
    '101_01': '{TAG:0e0028000200040000cd0000}Bất kỳ {TAG:0e000000030002000100}{TAG:0e00320000000400000403cd}cành cây {TAG:0e00000003000200ffff}nào bạn nhặt được trên mặt đất hoặc rung rụng từ trên cây xuống đều có thể dùng để nhóm lửa trại rất tốt đấy ạ.',
    '101_02': 'Tụi em sẽ rất cảm kích nếu bạn giữ lại số cỏ dại nhổ được trong lúc đi gom cành cây nhé.\n{TAG:0e0028000200040000cd0000}Sau này tụi em sẽ thu mua lại toàn bộ chỗ cỏ đó từ bạn nha.',
    '101_03': '{TAG:0e0028000200040000cd0000}Sau khi gom đủ {TAG:0e000000030002000100}10\n{TAG:0e00320000000400000403cd}cành cây{TAG:0e00000003000200ffff}, {TAG:0e000a0001000000}bạn hãy đến nói chuyện với sếp của tụi em, {TAG:0e000000030002000300}bác Nook{TAG:0e00000003000200ffff} nhé.',
    '111_01': '{TAG:0e0028000200040000cd0000}Bí quyết để hái được {TAG:0e000000030002000100}{TAG:0e006e000700020001cd}{TAG:0e00000003000200ffff} rụng xuống{TAG:0e000a0001000000} là bạn hãy đứng ngay trước {TAG:0e00320002000000}{TAG:0e000000030002000100}{TAG:0e006e000700020000cd}\n{TAG:0e00000003000200ffff}cây đang trĩu quả.\n{TAG:0e0028000700040000cd0000}Rồi nhấn nút {TAG:0e000000030002000100}\ue0a0{TAG:0e00000003000200ffff} để rung lắc cây nhé!',
    '111_02': '{TAG:0e0028000200040000cd0000}Một khi bạn hái đủ {TAG:0e000000030002000100}{TAG:0e006e000700020001cd}{TAG:0e00000003000200ffff} cho cả nhóm, {TAG:0e000a0001000000}tụi em sẽ pha món nước ép {TAG:0e006e000700020000cd} thơm ngon cho mọi người cùng thưởng thức!',
    '111_03': '{TAG:0e0028000200040000cd0000}Khi bạn đã hái đủ {TAG:0e000000030002000100}{TAG:0e006e000700020001cd} {TAG:0e00000003000200ffff}cho mọi người rồi, xin vui lòng đến nói chuyện với {TAG:0e000000030002000300}bác Nook{TAG:0e00000003000200ffff} nha!',
    '122': 'Tụi em sẽ để đống lửa trại này cháy suốt đêm nay.{TAG:0e000a0001000000} Bạn cứ thoải mái về lều nghỉ ngơi nếu thấy thấm mệt nhé.\n{TAG:0e0028000200040000cd0000}À, nhưng trước khi về lều,{TAG:0e000a0001000000} tụi em có một thứ này cần gửi tặng bạn.{TAG:0e000a0002000000}\nBạn hãy ghé gặp {TAG:0e000000030002000300}bác Nook{TAG:0e00000003000200ffff} để nhận nhé!',
    '1002': '{TAG:0e0028000600040000cd0000}Và đây rồi, {TAG:0e000a0001000000}xin gửi bạn căn {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}lều{TAG:0e00000003000200ffff} của mình nhé!'
}

# 2. Tutorials_Prologue4_Orientation2_HA
ha_fixes = {
    '004': '{TAG:0e0028002400040000cd0000}Cậu đã dựng lều xong xuôi rồi đấy à?{TAG:0e000a00000002002800}\n{TAG:0e0028002500040000cd0000}Tớ vẫn đang rảo bước tìm một chỗ thật chuẩn đét đây.{TAG:0e00000004000000}{TAG:0e0028002200040000cd0000}Tớ sẽ tập cardio cật lực quanh đảo này,{TAG:0e000a00000002002800}\n{TAG:0e0028000200040000cd0000}nên chỗ dựng lều phải tiện cho việc rèn luyện cơ bắp mới được!',
    '008_03': '{TAG:0e0028000d00040000cd0000}Tớ tự hỏi không biết {TAG:0e0073000100020000cd}\nđang xoay xở thế nào rồi nhỉ?{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Chắc cậu ấy cũng đang lúng túng giống hệt tớ lúc nãy thôi, {TAG:0e000a00000002002800}{TAG:0e0028002200040000cd0000}hay là cậu thử qua xem cậu ấy có cần giúp một tay không nhé.',
    '022': '{TAG:0e0028002400040000cd0000}{TAG:0e000a0002000000}Ê này, {TAG:0e006e0001000000}!{TAG:0e000a00000002002800} {TAG:0e0028002600040000cd0000}Cậu đã nhắm được chỗ nào ngon lành cho tớ chưa?'
}

# 3. Tutorials_Prologue4_Orientation2_Rco
rco_fixes = {
    '001': '{TAG:0e0028000200040000cd0000}{TAG:0e000000030002000300}Tommy {TAG:0e00000003000200ffff}hoặc {TAG:0e000000030002000300}Timmy {TAG:0e00000003000200ffff}sẽ rất vui lòng trao cho cậu căn {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}lều{TAG:0e00000003000200ffff} của mình đấy, nhé?',
    '002_01': '{TAG:0e0028000200040000cd0000}Tất cả chúng ta mới chỉ vừa bắt đầu ở đây thôi, nên cậu cứ thoải mái dựng {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}lều {TAG:0e00000003000200ffff}ở bất cứ vị trí nào cậu ưng ý nhé.\n{TAG:0e0028001f00040000cd0000}Ồ! {TAG:0e000a0002000000}Ngoại trừ khu quảng trường này ra, dĩ nhiên rồi. {TAG:0e000a0002000000}{TAG:0e0028002500040000cd0000}Chúng ta sẽ cần một không gian sinh hoạt chung như thế này mà, nhé?',
    '002_02': '{TAG:0e0028002600040000cd0000}Cậu đang lo lắng không biết chọn vị trí nào cho chuẩn xác ư? {TAG:0e000a0004000000}{TAG:0e0028002700040000cd0000}Đừng lo!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Trước mắt, hãy cứ chọn một nơi tạo cho cậu cảm giác hứng khởi nhất. {TAG:0e000a0002000000}Hãy tin vào trực giác của mình nhé!{TAG:0e000a0002000000} {TAG:0e0028003600040000cd0000}Tôi thấy cách đó lúc nào cũng hiệu quả cả. {TAG:0e000a0002000000}Đúng vậy, đúng vậy!\n{TAG:0e0028003900040000cd0000}Và sau này, nếu cậu thấy không hợp ý nữa, chúng ta hoàn toàn có thể bàn chuyện dời lều sang chỗ khác cơ mà, nhé?',
    '002_03': '{TAG:0e0028000b00040000cd0000}Tôi e rằng tôi cũng mới chân ướt chân ráo lên đảo này như cậu thôi, nên hiện tại chưa thể gợi ý cụ thể được nơi nào.\n{TAG:0e0028000d00040000cd0000}Và tôi có thêm một thỉnh cầu nho nhỏ nữa đây...{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}Xin cậu vui lòng đừng nhặt bất cứ thứ gì trên mặt đất nhé. {TAG:0e000a0002000000}Và cũng đừng rung lắc cây cối lúc này nha. {TAG:0e000a0002000000}Tuyệt đối không nhé!\n{TAG:0e0028000200040000cd0000}Chúng ta cần phải ký kết các biên bản thỏa thuận phù hợp trước đã, nhé?',
    '004_02': '{TAG:0e000000030002000300}Timmy{TAG:0e00000003000200ffff}, {TAG:0e000000030002000300}{TAG:0e000a0001000000}Tommy{TAG:0e00000003000200ffff}!{TAG:0e006e0000000000} Hai cháu xem tình hình của các vị khách {TAG:0e0073000100020000cd} và {TAG:0e0073000100020001cd} thế nào rồi nhé?\nKhi nào họ dựng xong lều thì dẫn họ quay lại đây nha, đúng vậy, đúng vậy.',
    '101': '{TAG:0e0028001a00040000cd0000}Xin lỗi cậu nhé! {TAG:0e000a0002000000}Chúng tôi đang tiến hành thiết lập cơ sở {TAG:0e000000030002000100}Dịch vụ Cư dân {TAG:0e00000003000200ffff}ở trong đó, nhưng hiện tại vẫn chưa sẵn sàng đón khách đâu.\n{TAG:0e0028003400040000cd0000}Xin cậu hãy cho chúng tôi thêm một chút thời gian để chuẩn bị chu đáo mọi thứ nhé.',
    '1002': '{TAG:0e0028000600040000cd0000}A, {TAG:0e006e0001000000}!{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Chắc hẳn cậu đã nghe {TAG:0e000000030002000300}Timmy\n{TAG:0e00000003000200ffff}hoặc {TAG:0e000000030002000300}Tommy{TAG:0e00000003000200ffff} thông báo về hành lý và nhà ở của cậu rồi nhỉ, hm?{TAG:0e00000004000000}{TAG:0e0028003800040000cd0000}Thật không may, chuyến bay vận chuyển đồ đạc đã bị hoãn lại một chút, nên hôm nay chúng tôi chưa thể dựng xong nhà cho cậu được.{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}Tôi cam đoan với cậu rằng ngày mai mọi thứ sẽ được chuyển tới đầy đủ!{TAG:0e000a0002000000} Nhưng đêm nay...{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002300040000cd0000}Chúng tôi tha thiết mong cậu thông cảm và ngủ tạm trong lều như những người khác nhé.'
}

# 4. Tutorials_Prologue3_Orientation1
orient1_fixes = {
    '001': '{TAG:0e0028002600040000cd0000}Được rồi, mọi người đã đến đông đủ chưa nào?{TAG:0e000a0002000000} {TAG:0e0028000d00040000cd0000}Để xem nào...{TAG:0e006e0000000000}',
    '006': '{TAG:0e0028000000040000cd0000}Em xin nhường lại phần phát biểu cho bác, {TAG:0e000000030002000300}bác Nook{TAG:0e00000003000200ffff}.{TAG:0e000a0002000000}\nBa nhà thám hiểm của chúng ta đã sẵn sàng bắt đầu rồi ạ!',
    '011': 'Nhưng{TAG:0e006e0000000000}{TAG:0e0028000700040000cd0000} việc gì quan trọng phải làm trước đã. {TAG:0e000a0002000000}Đúng vậy, đúng vậy!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Tôi muốn mỗi người hãy tự chọn cho mình một vị trí riêng. {TAG:0e000a0002000000}Đó là bước đầu tiên để cắm rễ xây dựng tổ ấm thực thụ đấy!\n{TAG:0e0028003100040000cd0000}Tôi muốn các cậu cứ ước mơ lớn—tôi vốn có sẵn những mối quan hệ thân cận trong ngành xây dựng và bất động sản mà, và...{TAG:0e006e0000000000}\n{TAG:0e0028001200040000cd0000}A, nhưng tôi lại nói chuyện xa xôi quá rồi.{TAG:0e000a0002000000}\nTrước hết chúng ta cứ bắt đầu với một chiếc {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}lều{TAG:0e00000003000200ffff} đơn giản đã nhé, được chứ?\n{TAG:0e0028002500040000cd0000}Xin mời các cậu tới nhận {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}lều {TAG:0e00000003000200ffff}từ {TAG:0e000000030002000300}Timmy\n{TAG:0e00000003000200ffff}hoặc {TAG:0e000000030002000300}Tommy{TAG:0e00000003000200ffff} rồi đi chọn một vị trí thích hợp để dựng lều nhé.',
    '103': '{TAG:0e0028002200040000cd0000}Xin chào, xin chào! Vậy cậu chính là cư dân mới của chúng tôi, {TAG:0e006e0001000000} phải không?{TAG:0e00000004000000}{TAG:0e0028001600040000cd0000}Chào mừng cậu đến với {TAG:0e006e0008000000}!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Tôi là {TAG:0e000000030002000300}Tom Nook{TAG:0e00000003000200ffff}, người quản lý hòn đảo này kiêm chủ tịch kiêm giám đốc điều hành của Nook Inc.',
    '112_03': '{TAG:0e0028003800040000cd0000}Tuy nhiên...{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028003700040000cd0000}Ngày mai chúng tôi sẽ tạm đóng cửa để thi công xây dựng tòa nhà {TAG:0e000000030002000100}Dịch vụ Cư dân {TAG:0e00000003000200ffff}mới.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Hôm nay cậu nên ghé qua xem thử ít nhất một lần nhé. Hãy tận hưởng khi còn có thể nào!{TAG:0e0028000200040000cd0000}',
    '112_06': '{TAG:0e0028003800040000cd0000}Tuy nhiên...{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028003700040000cd0000}Ngày mai lại tình cờ rơi đúng vào đêm Giao thừa, cậu thấy đó, nên{TAG:0e000a0002000000} nơi này sẽ đóng cửa suốt cả ngày để chuẩn bị cho sự kiện Đếm ngược.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Hôm nay cậu nên ghé qua xem thử ít nhất một lần nhé. Hãy tận hưởng khi còn có thể nào!{TAG:0e0028000200040000cd0000}',
    '112_07': '{TAG:0e0028003800040000cd0000}Tuy nhiên...{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028003700040000cd0000}Ngày mai lại tình cờ rơi đúng vào ngày đầu năm mới, cậu thấy đó, nên{TAG:0e000a0002000000} nơi này sẽ đóng cửa suốt cả ngày.{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Hôm nay cậu nên ghé qua xem thử ít nhất một lần nhé. Hãy tận hưởng khi còn có thể nào!{TAG:0e0028000200040000cd0000}',
    '1002': '{TAG:0e0028000200040000cd0000}Xin chào! Cậu đến vừa đúng lúc đấy, {TAG:0e006e0001000000}!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Chúng tôi vừa hoàn tất việc chuyển đồ đạc của cậu sang từ hòn đảo trước đó.{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Căn nhà của cậu hiện đã được dựng xong xuôi và sẵn sàng chào đón cậu rồi!{TAG:0e000a0002000000} Đúng vậy, đúng vậy!',
    '1003': '{TAG:0e0028002900040000cd0000}Tôi cũng đã cất giữ toàn bộ đồ đạc hành lý của cậu vào trong nhà luôn rồi đấy.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Cậu hãy ghé qua xem căn nhà mới của mình bất cứ lúc nào cậu muốn nhé!',
    '1006': '{TAG:0e0028000200040000cd0000}Xin chào! Cậu đến vừa đúng lúc đấy, {TAG:0e006e0001000000}!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Chúng tôi vừa hoàn tất việc chuyển đồ đạc của cậu sang từ hòn đảo trước đó.{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Căn nhà của cậu hiện đã được dựng xong xuôi và sẵn sàng chào đón cậu rồi!{TAG:0e000a0002000000} Đúng vậy, đúng vậy!',
    '1007': '{TAG:0e0028002900040000cd0000}Tôi cũng đã cất giữ toàn bộ đồ đạc hành lý của cậu vào trong nhà luôn rồi đấy.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Cậu hãy ghé qua xem căn nhà mới của mình bất cứ lúc nào cậu muốn nhé!',
    '1008': '{TAG:0e0028000200040000cd0000}Xin chào! Cậu đến vừa đúng lúc đấy, {TAG:0e006e0001000000}!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Chúng tôi vừa hoàn tất việc chuyển đồ đạc của cậu sang từ hòn đảo trước đó.{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Căn nhà của cậu hiện đã được dựng xong xuôi và sẵn sàng chào đón cậu rồi!{TAG:0e000a0002000000} Đúng vậy, đúng vậy!',
    '1010': '{TAG:0e0028002900040000cd0000}Tôi cũng đã cất giữ toàn bộ đồ đạc hành lý của cậu vào trong nhà luôn rồi đấy.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Cậu hãy ghé qua xem căn nhà mới của mình bất cứ lúc nào cậu muốn nhé!',
    '1021': '{TAG:0e0028000200040000cd0000}Tôi có sẵn một bản đồ hòn đảo ở ngay đây, và tôi cũng đã đánh dấu vị trí căn nhà của cậu lên đó rồi.{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Xin mời cậu kiểm tra thử nhé!'
}

# 5. Tutorials_Prologue4_Orientation3
orient3_fixes = {
    '001': '{TAG:0e0028002200040000cd0000}Chào mừng mọi người quay trở lại!{TAG:0e000a0002000000} Tôi hy vọng tất cả các cậu đều đã tìm được vị trí thật ưng ý để dựng tổ ấm mới của mình.\n{TAG:0e0028000200040000cd0000}Tất nhiên, các cậu cứ thong thả nghỉ ngơi một thời gian nhé, hm?{TAG:0e000a0002000000} Để thực sự cảm nhận xem vị trí đó có hợp với mình hay không.',
    '002': '{TAG:0e0028003900040000cd0000}Và khi việc chỗ ở đã xong xuôi, chúng ta có thể chuyển sang một việc trọng đại hơn...{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Đó chính là tổ chức một bữa tiệc mừng tân gia hoang đảo! {TAG:0e000a0002000000}Chúng ta sẽ mở tiệc ngay tại quảng trường này bên đống lửa trại rực rỡ.',
    '005': '{TAG:0e0028000d00040000cd0000}Để xem nào...{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e000000030002000300}{TAG:0e0028002500040000cd0000}Timmy{TAG:0e00000003000200ffff}, {TAG:0e0073000100020000cd}, {TAG:0e000000030002000300}Tommy{TAG:0e00000003000200ffff}, và {TAG:0e0073000100020001cd} có thể lo phần sắp xếp mọi thứ ở quảng trường này.',
    '007': '{TAG:0e0028002500040000cd0000}Nếu cậu thấy cành cây nào vương vãi trên mặt đất, chỉ cần đứng ngay cạnh và bấm {TAG:0e000000030002000100}\ue0a1 {TAG:0e00000003000200ffff}để nhặt lên nhé.{TAG:0e000a0002000000}\n{TAG:0e0028000200040000cd0000}Còn nếu không thấy cành cây nào dưới đất, cậu có thể thử lại gần một thân cây và bấm {TAG:0e000000030002000100}\ue0a0{TAG:0e00000003000200ffff} xem sao.',
    '011': '{TAG:0e0028000200040000cd0000}Được rồi, ai cũng đều bận rộn cả rồi, tôi đoán phần còn lại đành nhờ vào tôi và...{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002200040000cd0000}cậu thôi, {TAG:0e006e0001000000}!',
    '012_04': '{TAG:0e0028000200040000cd0000}Cậu thấy đó, hòn đảo này có rất nhiều {TAG:0e000000030002000100}{TAG:0e006e000700020001cd} {TAG:0e00000003000200ffff}mọc tự nhiên khắp nơi.{TAG:0e000a0002000000}\n{TAG:0e0028000600040000cd0000}Nếu chúng ta hái một ít về, chúng ta có thể tự làm nước ép trái cây thơm ngon cho bữa tiệc đấy!',
    '013_01': '{TAG:0e0028000200040000cd0000}Bây giờ, tôi tin chắc rằng cậu không cần nhiều chỉ dẫn đâu...{TAG:0e006e0000000000}\n{TAG:0e0028002900040000cd0000}Nhưng phòng khi cần, nếu cậu thấy một cây đang trĩu quả {TAG:0e000000030002000100}{TAG:0e006e000700020001cd}{TAG:0e00000003000200ffff}, cậu có thể bấm {TAG:0e000000030002000100}\ue0a0 {TAG:0e00000003000200ffff}để rung cây nhé. {TAG:0e000a0002000000}Sau đó chỉ việc nhặt trái cây lên thôi!\n{TAG:0e0028002200040000cd0000}Tôi tin rằng chẳng mấy chốc cậu sẽ hái được thật nhiều {TAG:0e000000030002000100}{TAG:0e006e000700020001cd} {TAG:0e00000003000200ffff}cho tất cả chúng ta thôi.',
    '015': '{TAG:0e0028000200040000cd0000}Cậu thu hoạch {TAG:0e000000030002000100}{TAG:0e006e000700020001cd} {TAG:0e00000003000200ffff}đến đâu rồi?{TAG:0e000a0002000000}\n{TAG:0e0028002500040000cd0000}Hãy nhớ rằng chúng ta sẽ cần tổng cộng {TAG:0e000000030002000100}6 {TAG:0e006e000700020001cd} {TAG:0e00000003000200ffff}đấy nhé, đúng vậy, đúng vậy.',
    '016': '{TAG:0e0028000200040000cd0000}Cậu thu hoạch {TAG:0e000000030002000100}{TAG:0e006e000700020001cd} {TAG:0e00000003000200ffff}đến đâu rồi?{TAG:0e000a0002000000}\n{TAG:0e0028002500040000cd0000}Hãy nhớ rằng chúng ta sẽ cần tổng cộng {TAG:0e000000030002000100}6 {TAG:0e006e000700020001cd} {TAG:0e00000003000200ffff}đấy nhé, đúng vậy, đúng vậy.',
    '021_02': '{TAG:0e0028000200040000cd0000}Cậu làm tốt lắm, nhưng nhớ hái đủ tổng cộng {TAG:0e000000030002000100}6 {TAG:0e006e000700020001cd} {TAG:0e00000003000200ffff}để chúng ta có đủ phần cho tất cả mọi người nhé.',
    '042_03': '{TAG:0e000a000c000000}                  Chuẩn bị...{TAG:0e006e0000000000} BẮT ĐẦU!',
    '043_02': '{TAG:0e0028000000040000cd0000}Bây giờ đến phần bỏ phiếu nhé.{TAG:0e000a0002000000} Tôi sẽ đọc lần lượt từng cái tên theo thứ tự, {TAG:0e0028000200040000cd0000}và các cậu hãy vỗ tay tán thưởng cho cái tên mà mình thấy hay nhất nhé.',
    '045_01_02': '{TAG:0e0014000300020006cd}Được rồi, {TAG:0e006e0001000000}...{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Vì cậu đã chứng tỏ được tài năng của mình qua việc đặt tên cho đảo {TAG:0e006e0009000000}...{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Tôi rất mong có thể tin tưởng nhờ cậy cậu trong những quyết định trọng đại tiếp theo của hòn đảo này.{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Đúng vậy, đúng vậy! Tôi xin trân trọng trao tặng cậu danh hiệu {TAG:0e000000030002000100}Đại diện Cư dân\n{TAG:0e00000003000200ffff}của đảo {TAG:0e006e0009000000}!',
    '054': '{TAG:0e0028000200040000cd0000}Ngày mai chúng ta lại có thêm một ngày bận rộn phía trước rồi, nên tối nay cậu hãy nghỉ ngơi thật nhiều nhé.\n{TAG:0e0028001200040000cd0000}Đúng vậy, đúng vậy, phần tôi đến đây là hết rồi.{TAG:0e000a00000002002800}\n{TAG:0e0028002200040000cd0000}Chúc cậu ngủ ngon nhé, {TAG:0e006e0001000000}!',
    '061_02': '{TAG:0e0028000200040000cd0000}Để sử dụng những vật dụng mới hoặc đặt một món đồ nội thất, cậu hãy đứng trước mặt nó rồi nhấn nút {TAG:0e000000030002000100}\ue0a0{TAG:0e00000003000200ffff}. {TAG:0e0028000500040000cd0000}Đơn giản phải không, hm?',
    '111_10': '{TAG:0e0028001a00040000cd0000}Xin lỗi cậu nhé!{TAG:0e000a00000002002800} {TAG:0e0028000200040000cd0000}Tôi muốn đảm bảo rằng chúng ta có được một khởi đầu thật suôn sẻ, nên cậu có phiền nếu nói chuyện với tôi trước không?'
}

def apply_fixes(file_subpath, fixes):
    raw_p = f'/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/raw/Tutorials_USen/{file_subpath}'
    tr_p = f'/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/translated/Tutorials_USen/{file_subpath}'
    
    raw_d = json.load(open(raw_p))
    tr_d = json.load(open(tr_p))
    raw_map = {e['label']: e['src'] for e in raw_d['entries']}
    
    applied = 0
    for e in tr_d['entries']:
        lbl = e['label']
        if lbl in fixes:
            dst = fixes[lbl]
            src = raw_map[lbl]
            check_tags(lbl, src, dst)
            e['dst'] = dst
            applied += 1
            
    with open(tr_p, 'w', encoding='utf-8') as f:
        json.dump(tr_d, f, ensure_ascii=False, indent=2)
    print(f"Applied {applied}/{len(fixes)} fixes to {file_subpath}")

if __name__ == '__main__':
    apply_fixes('Tutorials_Prologue3_Orientation2_Rcm.msbt.json', rcm_fixes)
    apply_fixes('Tutorials_Prologue4_Orientation2_HA.msbt.json', ha_fixes)
    apply_fixes('Tutorials_Prologue4_Orientation2_Rco.msbt.json', rco_fixes)
    apply_fixes('Tutorials_Prologue3_Orientation1.msbt.json', orient1_fixes)
    apply_fixes('Tutorials_Prologue4_Orientation3.msbt.json', orient3_fixes)
    print("ALL FIXES APPLIED SUCCESSFULLY!")
