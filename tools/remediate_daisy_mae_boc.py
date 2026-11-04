#!/usr/bin/env python3
"""
tools/remediate_daisy_mae_boc.py

Strict, context-aware localization review for Daisy Mae (boc):
- Special NPC: Daisy Mae (Boar Child, Urimai), selling turnips every Sunday morning
- Persona: Cute, sweet, polite, hard-working little piglet helping grandma Joan ("A-heeheehee!")
- Pronouns: Daisy Mae uses "em" calling player "cậu"
- Player choices: Always keep player voice ("mình")
- Eliminates MT artifacts: "đồ ngốc" (Okey dokey), "nhà trọ sưng" (swell inn), "thỉnh thoảng phá vỡ" (take a break),
  "anh biết anh đang dựa dẫm vào em", "Thị trường Cổ phiếu", "Gieo hạt chợ Joan", etc.
- 100% tag validation against raw files via check_tags.
"""

import os
import sys
import json

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO_ROOT, "tools"))
from translation_review import check_tags

RAW_DIR = os.path.join(REPO_ROOT, "raw", "TalkSNpc_USen", "boc")
DST_DIR = os.path.join(REPO_ROOT, "translated", "TalkSNpc_USen", "boc")

# --- 1. SP_boc.msbt.json ---
SP_BOC_TRANSLATIONS = {
    "001": "{TAG:0e0028002400040000cd0000}Dạ em chào cậu! {TAG:0e000a0002000000}Em là {TAG:0e000000030002000300}Daisy Mae{TAG:0e00000003000200ffff} đây ạ!{TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}Cậu có biết bà Joan của em không, {TAG:0e000000030002000300}bà Joan{TAG:0e00000003000200ffff} ấy?{TAG:0e000a00000002002800}\n{TAG:0e0028000200040000cd0000}Bà em quen biết rộng lắm, nên gặp ai em cũng hỏi thử xem sao.\n{TAG:0e0028002900040000cd0000}Dù sao thì bà bảo em đã đủ lớn để phụ giúp việc gia đình rồi, nên em có mặt ở đây nè!\n{TAG:0e0028001a00040000cd0000}Ôi! {TAG:0e000a0002000000}Em quên chưa nói với cậu nghề truyền thống của nhà em là gì mất rồi.{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Đó là bán củ cải Turnip đấy ạ!{TAG:0e000a0002000000} Cậu đã nghe nói đến {TAG:0e000000030002000100}Thị trường Củ cải của bà Joan{TAG:0e00000003000200ffff} bao giờ chưa?{TAG:0e00000004000000}{TAG:0e0028002200040000cd0000}Cứ mỗi sáng Chủ nhật em lại mang một mẻ củ cải Turnip tươi rói tới đây, nên cậu cứ ghé qua gặp em bất cứ lúc nào nhé!",
    "002": "{TAG:0e0028002400040000cd0000}Chào buổi sáng cậu!{TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}Cậu ghé đây để khởi đầu ngày Chủ nhật\nvới những củ cải Turnip tươi rói hả cậu?",
    "003": "{TAG:0e000000020002004b00}{TAG:0e0028001200040000cd0000}Ui chao, ngốc quá đi, {TAG:0e000000030002000300}Daisy Mae{TAG:0e00000003000200ffff}.{TAG:0e000a0002000000}\nLại quên mất bài giới thiệu bán hàng rồi!{TAG:0e00000004000000}{TAG:0e000000020002004b00}{TAG:0e0028002700040000cd0000}{TAG:0e000000020002004b00}Bà dặn đi dặn lại bao nhiêu lần rồi,\nđáng lẽ giờ này em phải thuộc làu làu rồi chứ nhỉ{TAG:0e006e0000000000}{TAG:0e000000020002006400}{TAG:0e00000004000000}{TAG:0e0028003500040000cd0000}Thế thì{TAG:0e006e0000000000} cậu có muốn nghe em kể xem {TAG:0e000000030002000100}Thị trường Củ cải của bà Joan{TAG:0e00000003000200ffff} hoạt động thế nào không ạ?",
    "003_a": "{TAG:0e0028002500040000cd0000}Có chứ, kể mình nghe đi!",
    "003_b": "{TAG:0e0028002700040000cd0000}Thôi, cảm ơn em nhé.",
    "004": "{TAG:0e0028002000040000cd0000}Ủa, cậu chắc không đấy?{TAG:0e00000004000000}{TAG:0e0028000c00040000cd0000}Phù, may quá đi mất! {TAG:0e000a0002000000}Em vẫn đang\ntập hiểu xem một nửa mấy thứ này\ncó nghĩa là gì nè. {TAG:0e000a0002000000}{TAG:0e0028001400040000cd0000}A-heeheehee!",
    "005": "{TAG:0e0028003900040000cd0000}{TAG:0e000000020002004b00}Ừm{TAG:0e006e0000000000} được rồi, mình làm được mà{TAG:0e006e0000000000}{TAG:0e000000020002006400}{TAG:0e00000004000000}{TAG:0e0028003500040000cd0000}Thế này nhé! {TAG:0e000a0002000000}Củ cải Turnip là loại củ bé xinh\nrất hợp để muối dưa hoặc hầm canh{TAG:0e006e0000000000}\n{TAG:0e0028001200040000cd0000}Ái chà!{TAG:0e000a0002000000} Bà Joan lúc nào cũng dặn là\ncủ cải trên thị trường là để bán\nchứ không phải để ăn. {TAG:0e000a0002000000}Em cứ hay quên hoài à!\n{TAG:0e0028002900040000cd0000}Dù sao thì, nếu cậu canh đúng thời điểm,\nchúng sẽ cực kỳ bổ béo cho tài khoản ngân hàng của cậu đấy!\n{TAG:0e0028002600040000cd0000}Em giải thích tiếp nhé?",
    "005_a": "{TAG:0e0028002500040000cd0000}Kể tiếp đi em!",
    "005_b": "{TAG:0e0028002700040000cd0000}Mình biết đủ rồi.",
    "006": "{TAG:0e0028001400040000cd0000}A-heeheehee! {TAG:0e000a0002000000}Em chẳng trách cậu đâu!{TAG:0e000a0002000000}\n{TAG:0e0028000200040000cd0000}Bà Joan lúc nào cũng nói chuyện củ cải\nđến mức mòn tai mọi người luôn mà.",
    "007": "{TAG:0e0028000700040000cd0000}Dạ được ạ!{TAG:0e000a0004000000} {TAG:0e0028000d00040000cd0000}Để xem nào{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028001e00040000cd0000}À đúng rồi! {TAG:0e000a0002000000}Mục đích chính của việc mua củ cải\nnhà em là để cậu có thể bán lại\nvà kiếm lời đấy ạ.\n{TAG:0e0028000d00040000cd0000}Bà Joan lúc nào cũng đùa chữ \"củ cải\" với \"cải thiện\" túi tiền.{TAG:0e000a0004000000}\n{TAG:0e0028002700040000cd0000}Em cũng chẳng hiểu hết ý bà nữa.\n{TAG:0e0028002600040000cd0000}Mà cậu biết {TAG:0e000000030002000300}Timmy{TAG:0e00000003000200ffff} rồi đúng không?{TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000} Cậu ấy\nlúc nào cũng sẵn sàng mua vào mỗi khi cậu muốn bán ra đấy ạ.\n{TAG:0e0028002600040000cd0000}Em kể tiếp đoạn cuối nhé?",
    "007_a": "{TAG:0e0028002500040000cd0000}Kể tiếp đi em!",
    "007_b": "{TAG:0e0028002700040000cd0000}Mình biết đủ rồi.",
    "008": "{TAG:0e0028003400040000cd0000}Được rồi, phần này cực kỳ quan trọng luôn,\nnên em sẽ cố gắng hết sức để giải thích thật cẩn thận nè{TAG:0e006e0000000000}\n{TAG:0e0028002700040000cd0000}Cậu đừng mua củ cải Turnip rồi giữ chúng quá lâu nhé. {TAG:0e000a0002000000}Chúng sẽ\nbị hỏng sau một tuần đấy ạ!\n{TAG:0e0028003900040000cd0000}Nên nếu mua củ cải của em vào Chủ nhật,\ncậu phải nhớ bán chúng trước Chủ nhật TUẦN SAU nhé.\n{TAG:0e0028002900040000cd0000}Bà Joan lúc nào cũng bảo chẳng có gì tệ hơn\nmột căn lều đầy củ cải thối rữa, nhưng không đúng đâu.\n{TAG:0e0028003b00040000cd0000}Mất sạch số Bells vất vả kiếm được vì củ cải hỏng mới là tệ nhất cơ!{TAG:0e000a0004000000}\n{TAG:0e0028000300040000cd0000}Xong rồi ạ! {TAG:0e000a0002000000}Bài hướng dẫn của em hết rồi đó.",
    "010": "{TAG:0e0028000600040000cd0000}Hiện tại, giá củ cải Turnip đang là\n{TAG:0e005a001a0002000000} một củ ạ. {TAG:0e000a00000002002800}{TAG:0e0028002600040000cd0000}Cậu có muốn\nmua một ít không?",
    "010_a": "{TAG:0e0028002500040000cd0000}Mình sẽ mua một ít.",
    "010_b": "Chuyện này là thế nào vậy?",
    "010_c": "{TAG:0e0028002700040000cd0000}Mình không cần đâu.",
    "011": "{TAG:0e0028000700040000cd0000}Em có rất nhiều củ cải Turnip tươi rói từ\n{TAG:0e000000030002000100}Thị trường Củ cải của bà Joan{TAG:0e00000003000200ffff} nè. {TAG:0e000a00000002002800}{TAG:0e0028002600040000cd0000}Cậu có muốn mua\nvới giá {TAG:0e005a001a0002000000} một củ không?",
    "011_a": "{TAG:0e0028002500040000cd0000}Mình sẽ mua một ít.",
    "011_b": "Chuyện này là thế nào vậy?",
    "011_c": "{TAG:0e0028002700040000cd0000}Mình không cần đâu.",
    "012": "{TAG:0e0028001b00040000cd0000}Cậu ơi, cậu vẫn muốn mua\ncủ cải Turnip chứ ạ?{TAG:0e000a00000002002800} {TAG:0e0028002500040000cd0000}Giá chỉ có\n{TAG:0e005a001a0002000000} một củ thôi nè.",
    "012_a": "{TAG:0e0028002500040000cd0000}Mình sẽ mua một ít.",
    "012_b": "Chuyện này là thế nào vậy?",
    "012_c": "{TAG:0e0028002700040000cd0000}Mình không cần đâu.",
    "013": "{TAG:0e0028003600040000cd0000}Cậu lại ghé mua thêm hả cậu?{TAG:0e000a0002000000} Tuyệt quá!{TAG:0e000a0002000000}\nGiá vẫn là {TAG:0e005a001a0002000000}\nmột củ thôi ạ. {TAG:0e000a0002000000}{TAG:0e0028002600040000cd0000}Cậu có muốn lấy thêm không?",
    "014": "{TAG:0e0028000600040000cd0000}Giá củ cải Turnip hôm nay\nlà {TAG:0e005a001a0002000000} một củ ạ.{TAG:0e000a00000002002800} {TAG:0e0028002600040000cd0000}Cậu có tính\nmua một ít không?",
    "014_a": "{TAG:0e0028002500040000cd0000}Mình sẽ mua một ít.",
    "014_b": "Chuyện này là thế nào vậy?",
    "014_c": "{TAG:0e0028002700040000cd0000}Mình không cần đâu.",
    "015": "{TAG:0e0028000700040000cd0000}Tuyệt quá! {TAG:0e000a0002000000}Cậu muốn lấy bao nhiêu củ ạ? {TAG:0e000a00000002002800}{TAG:0e0028002900040000cd0000}Giá là {TAG:0e005a001a0002000000}\nmột củ, nhưng nhà em bán theo từng bó 10 củ nhé.",
    "016": "{TAG:0e0028001200040000cd0000}Ui chao, tiếc quá. {TAG:0e000a0002000000}Hình như trong túi\ncậu không còn chỗ trống để đựng củ cải nữa rồi.\n{TAG:0e0028002500040000cd0000}Cậu cứ dọn bớt túi đồ rồi quay lại\ngặp em nhé, em vẫn ở đây chờ cậu mà!",
    "017": "{TAG:0e0028002000040000cd0000}Ủa, cậu đổi ý rồi hả? {TAG:0e000a0004000000}{TAG:0e0028000200040000cd0000}Không sao đâu ạ!{TAG:0e000a0002000000}\nChủ nhật tuần sau vẫn còn mà.",
    "018": "{TAG:0e0028000d00040000cd0000}Dạ được, {TAG:0e005a00040002000100} củ cải Turnip tất cả\nlà {TAG:0e006e0000000000}{TAG:0e005a001a0002000200} ạ. {TAG:0e000a00000002002800}{TAG:0e0028002600040000cd0000}Cậu thấy\nổn không ạ?",
    "018_a": "{TAG:0e0028002500040000cd0000}Được, mình mua chứ!",
    "018_b": "{TAG:0e0028002700040000cd0000}Mình đổi ý rồi.",
    "019_01": "{TAG:0e0028000200040000cd0000}A-heeheehee! {TAG:0e0028000700040000cd0000}Em cảm ơn cậu nhiều lắm ạ.",
    "019_02": "{TAG:0e0028001500040000cd0000}Củ cải,{TAG:0e000a0001000000} củ cải!{TAG:0e000a0001000000} Giá{TAG:0e000a0001000000} tăng{TAG:0e000a0001000000} cao!{TAG:0e000a0002000000}\nKiếm{TAG:0e000a0001000000} được{TAG:0e000a0001000000} nhiều{TAG:0e000a0001000000} Bells{TAG:0e000a0001000000} bất{TAG:0e000a0001000000} ngờ!{TAG:0e000a0001000000}",
    "020": "{TAG:0e0028002500040000cd0000}Dạ vâng ạ! {TAG:0e000a0002000000}Để lần sau cậu nhé.",
    "021": "{TAG:0e0028001a00040000cd0000}Ôi!{TAG:0e000a00000002002800} {TAG:0e0028003800040000cd0000}Ơ{TAG:0e006e0000000000} em xin lỗi nhé, nhưng hình như\ncậu không mang đủ Bells để mua\nbấy nhiêu củ cải Turnip đâu ạ.",
    "022": "{TAG:0e0028001200040000cd0000}Ui chao, tiếc quá. {TAG:0e000a0002000000}Túi của cậu không đủ chỗ\nđể mang hết bấy nhiêu củ cải Turnip đâu ạ.{TAG:0e000a00000002002800}\n{TAG:0e0028001400040000cd0000}Giống hệt em lúc nào cũng thiếu chỗ đựng!{TAG:0e000a00000002003c00}{TAG:0e0028000000040000cd0000}",
    "030": "{TAG:0e0028003400040000cd0000}Được rồi, thỉnh thoảng em vẫn nhớ lẫn lộn,\nnhưng em sẽ cố hết sức kể cho cậu nghe hết nè!\n{TAG:0e0028003500040000cd0000}Củ cải của bà {TAG:0e000000030002000300}Joan{TAG:0e00000003000200ffff} nhà em\nđược trồng bằng cả niềm tự hào và thu hoạch\nbằng cả tình yêu thương đấy ạ.\n{TAG:0e0028001200040000cd0000}Thế nhưng chẳng hiểu sao hầu hết mọi người\nlại không thích ăn chúng cho lắm.{TAG:0e000a0002000000}\n{TAG:0e0028001a00040000cd0000}Họ toàn mua đi rồi bán lại kiếm lời thôi!",
    "031": "{TAG:0e0028002900040000cd0000}Ở ngay trên đảo {TAG:0e006e0008000000} này,\n{TAG:0e000000030002000300}Timmy{TAG:0e00000003000200ffff} sẽ luôn thu mua củ cải\nTurnip tươi từ cậu đấy ạ.\n{TAG:0e0028001b00040000cd0000}Và giá thì thay đổi mỗi ngày luôn!{TAG:0e000a0002000000}\n{TAG:0e0028002500040000cd0000}Có lúc giá lên rất cao, mà cũng có lúc\nchẳng được bao nhiêu.\n{TAG:0e0028000d00040000cd0000}Nên nếu cậu mua rẻ rồi bán giá cao, {TAG:0e000a0002000000}{TAG:0e0028000700040000cd0000}cậu\nsẽ kiếm được rất nhiều Bells đấy ạ!\n{TAG:0e0028000b00040000cd0000}Còn nếu làm ngược lại thì, chà{TAG:0e006e0000000000} {TAG:0e0028002700040000cd0000}nói thật là\ncậu sẽ không muốn gặp cảnh đó đâu!",
    "032": "{TAG:0e0028003900040000cd0000}Và phần cuối cùng, bà Joan lúc nào\ncũng dặn là cực kỳ quan trọng nè{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028002700040000cd0000}Củ cải Turnip không để mãi được đâu ạ.{TAG:0e000a0002000000}\nChúng sẽ bị hỏng sau một tuần và khi đó\ncậu sẽ không thể bán được nữa đâu!",
    "033": "{TAG:0e0028000200040000cd0000}Em nghĩ thế là hết rồi đó ạ{TAG:0e006e0000000000} {TAG:0e0028001a00040000cd0000}Ôi!{TAG:0e000a0002000000}\nBà Joan lúc nào cũng muốn em phải\nnhắc đến tên thương hiệu chính thức cơ.\n{TAG:0e0028003600040000cd0000}Đó là {TAG:0e000000030002000100}Thị trường Củ cải của bà Joan{TAG:0e00000003000200ffff} ạ. {TAG:0e000a0002000000}Bà\nthấy cái tên đó đáng yêu lắm. {TAG:0e000a0002000000}{TAG:0e0028001400040000cd0000}A-heeheehee!{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Dù sao thì sáng Chủ nhật nào em cũng ở đây\nbán củ cải Turnip. {TAG:0e000a0002000000}{TAG:0e0028002200040000cd0000}Rất mong được buôn bán\ncùng cậu nhiều lần nữa nhé!",
    "034": "{TAG:0e0028002400040000cd0000}Dạ em chào cậu!{TAG:0e000a00000002002800} {TAG:0e0028000000040000cd0000}Em là {TAG:0e000000030002000300}Daisy Mae{TAG:0e00000003000200ffff} đây ạ!{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Em đang phụ bà {TAG:0e000000030002000300}Joan{TAG:0e00000003000200ffff}\nbán những củ cải {TAG:0e0028000600040000cd0000}Turnip{TAG:0e00000004000000}{TAG:0e0028002200040000cd0000} trồng tại vườn nhà.\nSáng Chủ nhật nào em cũng ở đây {TAG:0e0028002500040000cd0000}bán củ cải Turnip.{TAG:0e000a00000002001e00}{TAG:0e0028000700040000cd0000} Khi nào rảnh\ncậu cứ ghé qua gặp em nhé!{TAG:0e0028000600040000cd0000}"
}

# --- 2. SP_boc_Amiibo.msbt.json ---
SP_BOC_AMIIBO_TRANSLATIONS = {
    "101": "Dạ xin chào!{TAG:0e000a0002000000} {TAG:0e0028002200040000cd0000}Đây là {TAG:0e000000030002000300}{TAG:0e006e000a000000}{TAG:0e00000003000200ffff} đây ạ, mọi chuyện củ cải Turnip cậu cứ để hết cho em nhé!{TAG:0e000a0001000000} {TAG:0e006e0000000000}{TAG:0e0028002000040000cd0000}Dạ?{TAG:0e000a0002000000} Không phải chuyện củ cải sao ạ?{TAG:0e00000004000000}{TAG:0e0028001a00040000cd0000}Trời đất ơi!{TAG:0e000a0001000000} Cả một ngôi nhà nghỉ dưỡng ư?{TAG:0e000a0001000000}\nTrên một hòn đảo á?!{TAG:0e000a0001000000} Cùng với bà Joan sao?!{TAG:0e000a0002000000}\n{TAG:0e0028002500040000cd0000}Em cần phải làm gì ạ?{TAG:0e00000004000000}Em giao hết lại cho cậu được chứ?{TAG:0e000a0002000000} {TAG:0e0028000700040000cd0000}Chao ôi,{TAG:0e000a0001000000}\nthế thì tuyệt quá!{TAG:0e000a0002000000} Em cảm ơn cậu rất nhiều nhiều nhé!",
    "301": "Dạ xin chào! {TAG:0e006e000a000000} đây ạ!{TAG:0e000a0003000000}\n{TAG:0e0028002500040000cd0000}Mọi chuyện củ cải Turnip cậu cứ để hết cho{TAG:0e006e0000000000}{TAG:0e000a0003000000}\n{TAG:0e0028002600040000cd0000}Hả?{TAG:0e000a0001000000} Không phải về củ cải sao?{TAG:0e00000004000000}{TAG:0e0028001a00040000cd0000}Thật á?{TAG:0e000a0002000000} Một chuyến đi tới {TAG:0e006e0008000000} ư?{TAG:0e000a0003000000}\n{TAG:0e0028003800040000cd0000}Veeyai pea?{TAG:0e000a0003000000} Đó là một giống nông sản mới hả cậu?{TAG:0e00000004000000}{TAG:0e0028003200040000cd0000}Thật vui vì cậu đã nghĩ tới em, vậy nên, chắc chắn rồi ạ.{TAG:0e000a0002000000}\nEm đoán thế?{TAG:0e000a0002000000} Em vừa làm xong việc nhà giúp bà Joan rồi, nên{TAG:0e006e0000000000}{TAG:0e0028002200040000cd0000} em sẽ qua ngay đây!",
    "302": "Dạ xin chào! {TAG:0e006e000a000000} đây ạ!{TAG:0e000a0003000000}\n{TAG:0e0028002500040000cd0000}Mọi chuyện củ cải Turnip cậu cứ để hết cho{TAG:0e006e0000000000}{TAG:0e000a0003000000}\n{TAG:0e0028002600040000cd0000}Hả?{TAG:0e000a0001000000} Không phải về củ cải sao?{TAG:0e00000004000000}{TAG:0e0028001a00040000cd0000}Thật á?{TAG:0e000a0002000000} Một chuyến đi tới {TAG:0e006e0008000000} ư?{TAG:0e000a0003000000}\n{TAG:0e0028003800040000cd0000}Veeyai pea?{TAG:0e000a0003000000} Đó là một giống nông sản mới hả cậu?{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Hôm nay là ngày em đi bán dạo củ cải Turnip,\nvà bán xong em còn bao nhiêu việc nữa cơ, nên là{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}em xin lỗi nhé, lần này em đành chịu rồi.{TAG:0e000a0003000000}{TAG:0e0028002200040000cd0000} Nhưng em rất\nmong lần khác cậu lại mời em nhé!"
}

# --- 3. SP_boc_HotelGuest.msbt.json ---
SP_BOC_HOTELGUEST_TRANSLATIONS = {
    "001_01": "{TAG:0e0028000700040000cd0000}Căn phòng này sang trọng quá đi!{TAG:0e000a0003000000}{TAG:0e0028000300040000cd0000} Em cứ ngỡ mình là\nmột nàng công chúa củ cải Turnip luôn đó!{TAG:0e00000004000000}{TAG:0e0028002400040000cd0000}Em cảm ơn cậu đã có lòng mời em nhé.{TAG:0e000a0003000000}\n{TAG:0e0028002500040000cd0000}Giờ em xin phép nghỉ ngơi chút đây, nhưng cậu\ncứ ghé qua chơi bất cứ lúc nào nha!",
    "101_01": "{TAG:0e0028002000040000cd0000}Dạ xin chào! Và hoan nghênh cậu!{TAG:0e000a0003000000}{TAG:0e0028003200040000cd0000} Nhờ có cậu\nmà em được nuông chiều sung sướng quá chừng, a-heeheehee!{TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Căn phòng lộng lẫy thế này mà hưởng một mình thì phí quá,\nnên cậu cứ tự nhiên như ở nhà nhé!{TAG:0e000a0003000000}{TAG:0e0028000600040000cd0000}",
    "102_01": "{TAG:0e0028000600040000cd0000}Dạ xin chào!{TAG:0e000a00000002002800}{TAG:0e0028000000040000cd0000} Có phải cậu {TAG:0e0028002600040000cd0000}sống trên hòn đảo này không?{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Em tên là {TAG:0e000000030002000300}Daisy Mae{TAG:0e00000003000200ffff} nè!{TAG:0e000a0003000000}{TAG:0e0028002500040000cd0000} Bình thường em hay đi bán\ncủ cải Turnip, nhưng nay em được mời tới\nkhách sạn tuyệt vời này đó!{TAG:0e00000004000000}{TAG:0e0028003b00040000cd0000}Căn phòng này hoành tráng ghê ha cậu?{TAG:0e000a0003000000}{TAG:0e0028000200040000cd0000}\nNếu thích sự thoải mái thì đây chính là nơi lý tưởng nhất!",
    "201_01": "{TAG:0e0028002500040000cd0000}Được ở trong một khách sạn tuyệt vời thế này làm em vui sướng khôn xiết, chỉ có điều{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028000b00040000cd0000}em hơi lo một chuyện{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}Em không nghĩ là mình có thể{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e000000020002006400}{TAG:0e0028000f00040000cd0000}tự buộc đai lưng vào buổi sáng được!{TAG:0e000000020002006400}{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}{TAG:0e0028002700040000cd0000}Em đã tập luyện rồi, nhưng{TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028000b00040000cd0000}bình thường toàn nhờ bà Joan giúp thôi!",
    "201_02": "{TAG:0e0028002900040000cd0000}Dạo này em hay phụ việc đồng áng ở nông trại,\ntập tành trồng trọt đủ thứ loại rau củ!{TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}Một ngày nào đó em cũng muốn trồng được\nnhững củ cải Turnip ngon tuyệt như của bà Joan!",
    "201_03": "{TAG:0e0028003100040000cd0000}Hôm nay em rất mong được nếm thử mấy món ngon\ncủa đảo {TAG:0e006e0008000000}!{TAG:0e00000004000000}{TAG:0e0028000700040000cd0000}Chắc không ngon bằng các món củ cải Turnip của bà Joan đâu,\nnhưng em cá là cũng gần bằng đấy chứ bộ,{TAG:0e000a0001000000} a-heeheehee!",
    "201_04": "{TAG:0e0028003900040000cd0000}Mấy củ cải Turnip này là phần ăn vặt của em nè,{TAG:0e000a0001000000}\nnên em không bán đâu nhé, {TAG:0e000a0001000000}{TAG:0e0028000200040000cd0000}a-heeheehee{TAG:0e006e0000000000}",
    "201_05": "{TAG:0e0028001500040000cd0000}Căn phòng này tuyệt quá chừng! Ước gì bà Joan\ncũng được tận mắt nhìn thấy.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Cậu biết đấy,{TAG:0e0028000d00040000cd0000}\nthỉnh thoảng bà cũng nên nghỉ ngơi đôi chút mới phải.{TAG:0e000a00000002002800}{TAG:0e0028000600040000cd0000}"
}

# --- 4. SP_boc_Spot_WherearenOrder.msbt.json ---
SP_BOC_WHEREARENORDER_TRANSLATIONS = {
    "002": "{TAG:0e0028003700040000cd0000}Em không biết nhiều về trang trí\nnội thất cho lắm,{TAG:0e000a0001000000} nên em cực kỳ biết ơn\nvì có thể gửi gắm tất cả cho cậu đấy ạ!\n{TAG:0e0028000600040000cd0000}Bà Joan cũng đang háo hức mong chờ lắm nè!",
    "003": "{TAG:0e0028003700040000cd0000}Tất cả những lựa chọn này làm em bối rối\nquá chừng luôn.{TAG:0e000a00000002002800} {TAG:0e0028000600040000cd0000}Cậu nghĩ thế nào về chuyện đó ạ?",
    "003_a": "Nhà một tầng.",
    "003_b": "Nhà hai tầng rộng rãi.",
    "004": "Dạ,{TAG:0e000a0001000000} đúng rồi ạ!{TAG:0e000a0002000000} {TAG:0e0028002500040000cd0000}Chuẩn luôn ạ.{TAG:0e000a0002000000} Có một nơi\nthư giãn ấm cúng như thế sẽ rất tốt cho\nbà Joan của em.{TAG:0e000a0002000000} {TAG:0e0028000600040000cd0000}Chốt một tầng nhé ạ!",
    "005": "Dạ,{TAG:0e000a0001000000} đúng rồi ạ!{TAG:0e000a0002000000} {TAG:0e0028002500040000cd0000}Chuẩn luôn ạ.{TAG:0e000a0002000000} Có một không gian\nrộng rãi thoáng đãng như thế sẽ rất tốt cho\nbà Joan của em.{TAG:0e000a0002000000} {TAG:0e0028000600040000cd0000}Chốt hai tầng nhé ạ!",
    "003_01": "Cậu còn cả đống việc phía trước phải làm nè,{TAG:0e000a0002000000}\n{TAG:0e0028002200040000cd0000}vậy nên em xin phép để cậu tự do làm việc nhé!",
    "003_03": "Em sẽ chưa thể biết chắc cho tới khi tự mình\ntận mắt chứng kiến,{TAG:0e000a0001000000}{TAG:0e0028002500040000cd0000} nhưng chắc chắn là\nsẽ hoành tráng lắm đây.{TAG:0e000a00000002002800}{TAG:0e0028000700040000cd0000} Em nóng lòng muốn qua đó xem quá đi!",
    "003_04": "{TAG:0e0028002500040000cd0000}Dạ nhất trí!{TAG:0e000a0002000000} Em biết là em lại đang làm phiền cậu\nnữa rồi,{TAG:0e000a0002000000} nhưng em biết{TAG:0e0028000600040000cd0000} nhờ tay cậu là yên tâm nhất luôn."
}

# --- 5. SP_boc_Spot_WherearenMainField.msbt.json ---
SP_BOC_WHEREARENMAINFIELD_TRANSLATIONS = {
    "002": "{TAG:0e0028002200040000cd0000}Em cảm ơn cậu thật nhiều vì đã dành thời gian\nxây dựng ngôi nhà nghỉ dưỡng cho tụi em nhé. {TAG:0e000a0002000000}{TAG:0e0028000300040000cd0000}Bà Joan\nvà em đều thích mê luôn đó ạ!{TAG:0e00000004000000}{TAG:0e0028003400040000cd0000}Tụi em có một món quà nhỏ để cảm ơn cậu nè.{TAG:0e000a0002000000} Món quà tuy nhỏ thôi nhưng tụi em\nrất mong cậu sẽ thích nó nha.",
    "002_001": "{TAG:0e0028000700040000cd0000}Bất ngờ chưa nè! {TAG:0e000a0002000000}Tụi em tặng cậu {TAG:0e00320002000000}\n{TAG:0e007d00000002000000}!{TAG:0e00000004000000}{TAG:0e0028001400040000cd0000}A-heeheehee! {TAG:0e000a0002000000}Giống hệt {TAG:0e007d00000002000000}\ncủa tụi em luôn đó, thấy không nè?",
    "002_002": "{TAG:0e0028001200040000cd0000}Ui chao, tiếc ghê. {TAG:0e000a0002000000}Túi đồ của cậu đầy ắp rồi!{TAG:0e000a0002000000}\n{TAG:0e0028002900040000cd0000}Bà Joan dặn là lúc nào cũng nên chừa lại\nmột chút chỗ trống để đựng củ cải Turnip đó.{TAG:0e00000004000000}{TAG:0e0028000500040000cd0000}Hoặc là quà bất ngờ nữa!{TAG:0e000a00000002002800} {TAG:0e0028000600040000cd0000}Dù sao thì em mong\ncậu sẽ quay lại gặp em khi nào\ntúi đồ của cậu có thêm chỗ trống nhé.",
    "002_003": "{TAG:0e0028002600040000cd0000}Ô, cậu đã dọn bớt túi đồ rồi hả cậu?{TAG:0e000a0004000000}\n{TAG:0e0028001600040000cd0000}Tuyệt quá!{TAG:0e000a0002000000} Giờ em có thể trao cho cậu món quà\nmà em vừa nhắc tới rồi.{TAG:0e000a0002000000}{TAG:0e0028000000040000cd0000}"
}

# --- 6. SP_boc_Spot_WherearenGarden.msbt.json ---
SP_BOC_WHEREARENGARDEN_TRANSLATIONS = {
    "002_a": "Đã xong rồi!",
    "002_b": "{TAG:0e0028000000040001cd0000}Chưa xong hẳn đâu.",
    "002_01_a": "Đã xong rồi!",
    "002_01_b": "Xây thêm tầng hai nhé.",
    "002_01_c": "{TAG:0e0028000000040001cd0000}Chưa xong hẳn đâu.",
    "003_03": "{TAG:0e0028000c00040000cd0000}Ôi không{TAG:0e006e0000000000}{TAG:0e000a00000002002800} {TAG:0e0028001200040000cd0000}Bà Joan lúc nào cũng\ndặn em không được bày biện quá\nnhiều đồ đạc bừa bãi nè{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Em nghĩ bà mà thấy cảnh này là sẽ cằn nhằn cho một trận đấy ạ.{TAG:0e000a00000002002800}{TAG:0e0028002600040000cd0000} Cậu có muốn\ndọn dẹp lại một chút trước khi bà nhìn thấy không?",
    "003_04": "{TAG:0e0028003800040000cd0000}Em rất ngại khi phải nhắc chuyện này, nhưng\nem nghĩ có quá nhiều đồ đạc trong căn phòng kia rồi ạ!{TAG:0e00000004000000}{TAG:0e0028000c00040000cd0000}Em biết bà Joan vẫn còn dẻo dai lắm,\nnhưng em vẫn lo bà bị vấp ngã. {TAG:0e000a00000002002800}{TAG:0e0028002600040000cd0000}Cậu dọn bớt đi một chút được không ạ?",
    "004": "{TAG:0e0028000300040000cd0000}Oa, thích quá đi! {TAG:0e000a00000002002800}Cậu làm giỏi ghê luôn đó!",
    "006_a": "Cứ để hết cho mình!",
    "006_b": "Thôi, để sau đi.",
    "017_a": "{TAG:0e0028000000040001cd0000}Mình có thể chụp ảnh {TAG:0e000000030002000100}\ue209{TAG:0e00000003000200ffff}kỷ niệm không?",
    "017_b": "{TAG:0e0028000000040001cd0000}Mình về đây.",
    "017_04_a": "{TAG:0e0028000000040001cd0000}Có chứ, mình sẽ chụp ảnh {TAG:0e000000030002000100}\ue209{TAG:0e00000003000200ffff}kỷ niệm nè.",
    "017_04_b": "{TAG:0e0028000000040001cd0000}Mình phải quay về rồi.",
    "017_05": "{TAG:0e0028000200040000cd0000}Hoan hô!{TAG:0e000a00000002002800} Vậy thì,{TAG:0e000a0001000000}{TAG:0e0028002500040000cd0000} khi nào chụp xong cậu cứ bảo em một tiếng nha,{TAG:0e000a0001000000} được không ạ?",
    "018_a": "{TAG:0e0028000000040001cd0000}Mình quay về đây.",
    "018_b": "{TAG:0e0028000000040001cd0000}Mình xong việc rồi!",
    "021": "{TAG:0e0028002500040000cd0000}Dạ nhất trí ạ!{TAG:0e000a00000002002800} {TAG:0e0028000700040000cd0000}Em cảm ơn cậu thật nhiều vì đã\ngiúp đỡ em ngày hôm nay nhé. {TAG:0e000a00000002002800}{TAG:0e0028002200040000cd0000}Khi nào thích cậu cứ ghé qua\nchơi với em nha!",
    "025": "{TAG:0e0028000700040000cd0000}Dạ nhất trí ạ!{TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000} Tụi mình cứ giữ nguyên tên cũ nhé.",
    "026_a": "Giữ nguyên tên cũ.",
    "026_b": "Đặt tên mới nhé.",
    "101_a": "Mọi chuyện thế nào rồi em?",
    "101_b": "Ngôi nhà ở đây thế nào rồi em?",
    "101_c": "Mình quay về đây.",
    "101_d": "Mình ghé chào em thôi!",
    "101_01_a": "Bàn về sửa sang nhà nào.",
    "101_01_b": "Bàn về chuyển nhà nào.",
    "101_01_c": "Bàn về bạn cùng phòng nào.",
    "101_01_d": "Thôi, không có gì.",
    "102_01_a": "Cứ để hết cho mình!",
    "102_01_b": "Thôi, để sau đi.",
    "107": "{TAG:0e0028001a00040000cd0000}Dạ!{TAG:0e000a00000002002800} {TAG:0e0028002200040000cd0000}Nhất trí luôn ạ! {TAG:0e000a0001000000}Nói chuyện với cậu\nsau nhé, {TAG:0e006e0003000000}!",
    "108": "{TAG:0e0028001a00040000cd0000}Cậu nghĩ em nên chuyển nhà ư?{TAG:0e000a0002000000} Kiểu như,\ntới một địa điểm hoàn toàn mới á?{TAG:0e000a0002000000} Oa{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Bà Joan lúc nào cũng bảo làm nông\nthì phải luân canh cây trồng, và em đoán\nngười ở cũng cần đổi gió đôi chút nè{TAG:0e006e0000000000}\n{TAG:0e0028000200040000cd0000}Đi thôi nào!",
    "108_a": "Cứ để hết cho mình!",
    "108_b": "Thôi, để sau đi.",
    "111_03": "{TAG:0e0028002500040000cd0000}Em khỏe lắm ạ!{TAG:0e000a00000002002800}{TAG:0e0028000d00040000cd0000} Cậu biết đấy, dạo này em hay\nngẫm nghĩ{TAG:0e006e0000000000} Em bắt đầu đi bán củ cải\nTurnip là để phụ giúp bà Joan già yếu{TAG:0e006e0000000000}{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Thế nhưng em thấy bà vẫn coi em như con nít\nnhỏ xíu vậy đó. {TAG:0e000a00000002002800}{TAG:0e0028000800040000cd0000}Mà em lớn rồi chứ bộ! {TAG:0e000a0002000000}Em có thể tự mình làm\nBAO NHIÊU là việc luôn đó nha!{TAG:0e00000004000000}{TAG:0e0028003200040000cd0000}Chỉ trừ mỗi việc tự mặc áo kimono với mấy cái\ndây thắt đai cho ngay ngắn là em chưa làm được thôi{TAG:0e006e0000000000}",
    "111_04": "{TAG:0e0028002400040000cd0000}Em vẫn khỏe, nhưng cho em hỏi CẬU\nmột câu với nhé! {TAG:0e000a00000002002800}{TAG:0e0028002600040000cd0000}Làm việc trong ngành\nthiết kế nhà nghỉ dưỡng có thuận lợi không ạ?{TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Chắc hẳn là khác với bán củ cải Turnip\nrồi đúng không ạ? {TAG:0e000a0002000000}Ai cũng cần củ cải Turnip mà. {TAG:0e000a0002000000}{TAG:0e0028002600040000cd0000}Thế mọi người\nai cũng cần nhà nghỉ dưỡng sao ạ?{TAG:0e00000004000000}{TAG:0e0028001200040000cd0000}Chắc em hỏi ngớ ngẩn quá rồi ha.{TAG:0e000a00000002002800}\n{TAG:0e0028001400040000cd0000}Tất nhiên là ai cũng cần rồi!",
    "119_01": "{TAG:0e0028003900040000cd0000}Người làm nông như tụi em thường chẳng mấy khi\nđược đi nghỉ dưỡng đâu,{TAG:0e000a0001000000} cậu biết đó. {TAG:0e000a0002000000}Ngày nào cũng\nphải chăm nom mấy luống củ cải Turnip hết á!{TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Ít nhất là,{TAG:0e000a0001000000} bà Joan\nluôn bảo thế.{TAG:0e000a00000002002800}{TAG:0e0028002500040000cd0000} Dù vậy em vẫn rất muốn bà dành thời gian\nnghỉ ngơi cho bản thân mình một chút.{TAG:0e00000004000000}{TAG:0e0028000600040000cd0000}Bà xứng đáng được tận hưởng kỳ nghỉ này\nhơn bất cứ ai luôn đó ạ!"
}

FILE_MAPS = [
    ("SP_boc.msbt.json", SP_BOC_TRANSLATIONS),
    ("SP_boc_Amiibo.msbt.json", SP_BOC_AMIIBO_TRANSLATIONS),
    ("SP_boc_HotelGuest.msbt.json", SP_BOC_HOTELGUEST_TRANSLATIONS),
    ("SP_boc_Spot_WherearenOrder.msbt.json", SP_BOC_WHEREARENORDER_TRANSLATIONS),
    ("SP_boc_Spot_WherearenMainField.msbt.json", SP_BOC_WHEREARENMAINFIELD_TRANSLATIONS),
    ("SP_boc_Spot_WherearenGarden.msbt.json", SP_BOC_WHEREARENGARDEN_TRANSLATIONS),
]

def main():
    print("=== APPLYING REMEDIATED DAISY MAE (BOC) LOCALIZATION ===")
    total_updated = 0
    total_checked = 0

    for filename, translations in FILE_MAPS:
        raw_path = os.path.join(RAW_DIR, filename)
        dst_path = os.path.join(DST_DIR, filename)

        with open(raw_path, "r", encoding="utf-8") as f:
            raw_data = json.load(f)
        raw_map = {e["label"]: e.get("src", "") for e in raw_data.get("entries", [])}

        with open(dst_path, "r", encoding="utf-8") as f:
            dst_data = json.load(f)

        file_updated = 0
        for e in dst_data.get("entries", []):
            lbl = e.get("label")
            total_checked += 1
            if lbl in translations:
                new_dst = translations[lbl]
                src = raw_map.get(lbl, e.get("src", ""))
                try:
                    check_tags(src, new_dst)
                except Exception as err:
                    print(f"ERROR: Tag check failed in {filename}:{lbl}: {err}")
                    sys.exit(1)
                if "\x00" in new_dst:
                    print(f"ERROR: NUL character found in {filename}:{lbl}")
                    sys.exit(1)
                e["dst"] = new_dst
                file_updated += 1
                total_updated += 1

        with open(dst_path, "w", encoding="utf-8") as f:
            json.dump(dst_data, f, ensure_ascii=False, indent=2)

        print(f"  {filename}: updated {file_updated} labels successfully.")

    print(f"\nALL {total_updated} LABELS IN BOC UPDATED AND 100% VERIFIED WITH CHECK_TAGS!")

if __name__ == "__main__":
    main()
