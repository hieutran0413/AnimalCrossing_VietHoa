#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
clean_timmy_tommy_master.py
Thoroughly standardizes Timmy & Tommy dialogue across:
- translated/TalkSNpc_USen/rcm/
- translated/TalkSNpc_USen/rct/
- translated/Tutorials_USen/Tutorials_Prologue1_Airport.msbt.json
- translated/Tutorials_USen/Tutorials_Prologue2_Arrival.msbt.json
Converts romantic 'em - mình' into authentic, polite raccoon apprentice twin dialogue:
- Self: 'cháu' / 'tụi cháu' / 'chúng cháu'
- Customer / Player: 'cậu' (or 'quý khách' in shop greetings)
- Fixes inverted pronouns and machine translation blunders.
"""

import os
import json
import re

TARGET_DIRS = [
    'translated/TalkSNpc_USen/rcm',
    'translated/TalkSNpc_USen/rct',
]
TARGET_FILES = [
    'translated/Tutorials_USen/Tutorials_Prologue1_Airport.msbt.json',
    'translated/Tutorials_USen/Tutorials_Prologue2_Arrival.msbt.json',
]

def clean_dialogue(text):
    original = text
    
    # Specific inverted MT phrases
    text = re.sub(r'Anh có thể cho em\b', 'Cháu có thể trả cho cậu', text)
    text = re.sub(r'anh có thể cho em\b', 'cháu có thể trả cho cậu', text)
    text = re.sub(r'Anh đi đây về phía trước\b', 'Để cháu', text)
    text = re.sub(r'anh đi đây về phía trước\b', 'để cháu', text)
    text = re.sub(r'Anh muốn kể mình nói gì đó\b', 'Cháu muốn nói với cậu điều này', text)
    text = re.sub(r'đã cho em một sức mạnh hiểu rõ hơn\b', 'đã giúp cháu hiểu rõ hơn', text)
    text = re.sub(r'thực sự yêu nhau\b', 'rất thích', text)
    text = re.sub(r'hòn đảo công bằng của tụi em\b', 'hòn đảo tươi đẹp của chúng cháu', text)
    text = re.sub(r'hòn đảo công bằng\b', 'hòn đảo tươi đẹp', text)
    text = re.sub(r'chính sách thay thế mua Turnip\b', 'quy định không thu mua củ cải Turnip', text)
    text = re.sub(r'Lời giải thích đó tiếp tục một chút\b', 'Lời giải thích vừa rồi hơi dài dòng một chút', text, flags=re.I)
    text = re.sub(r'Danh Sách Mình Thân\b', 'Danh Sách Bạn Thân', text)
    text = re.sub(r'Danh sách Mình thân\b', 'Danh sách Bạn thân', text)
    text = re.sub(r'Danh sách mình thân\b', 'Danh sách bạn thân', text)
    text = re.sub(r'chia tay với nó\b', 'bán lại món này', text)
    text = re.sub(r'tiếp tục một chút\b', 'hơi dài dòng một chút', text)
    text = re.sub(r'không có câu hỏi nào được hỏi\b', 'không hề thắc mắc gì thêm', text)

    # Convert 1st person plural: tụi em, chúng em -> tụi cháu, chúng cháu
    text = re.sub(r'\bTụi em\b', 'Tụi cháu', text)
    text = re.sub(r'\btụi em\b', 'tụi cháu', text)
    text = re.sub(r'\bChúng em\b', 'Chúng cháu', text)
    text = re.sub(r'\bchúng em\b', 'chúng cháu', text)
    text = re.sub(r'\banh em chúng mình\b', 'hai anh em cháu', text, flags=re.I)
    text = re.sub(r'\banh em chúng em\b', 'hai anh em cháu', text, flags=re.I)
    text = re.sub(r'\banh trai em\b', 'anh trai cháu', text, flags=re.I)
    text = re.sub(r'\bEm và anh trai\b', 'Cháu và anh trai', text)
    text = re.sub(r'\bem và anh trai\b', 'cháu và anh trai', text)
    text = re.sub(r'\bEm và Tommy\b', 'Cháu và Tommy', text)
    text = re.sub(r'\bem và Tommy\b', 'cháu và Tommy', text)
    text = re.sub(r'\bMe and Tommy\b', 'Cháu và Tommy', text)

    # Convert 1st person singular: em -> cháu (when self)
    # E.g. "Em có thể giúp gì cho mình" -> "Cháu có thể giúp gì cho cậu"
    # E.g. "Em xin lỗi" -> "Cháu xin lỗi"
    # E.g. "Cho em xin" -> "Cho cháu xin"
    # E.g. "Em hy vọng" -> "Cháu hy vọng"
    # E.g. "Em tin rằng" -> "Cháu tin rằng"
    # E.g. "Em chắc chắn" -> "Cháu chắc chắn"
    # E.g. "Đừng bận tâm đến em" -> "Đừng bận tâm đến cháu"
    text = re.sub(r'\bEm có thể giúp gì cho mình\b', 'Cháu có thể giúp gì cho cậu', text, flags=re.I)
    text = re.sub(r'\bHôm nay em có thể giúp gì cho mình\b', 'Hôm nay cháu có thể giúp gì cho cậu', text, flags=re.I)
    text = re.sub(r'\bEm có thể làm gì khác\b', 'Cháu có thể giúp gì khác', text, flags=re.I)
    text = re.sub(r'\bEm là Timmy\b', 'Cháu là Timmy', text)
    text = re.sub(r'\bem là Timmy\b', 'cháu là Timmy', text)
    text = re.sub(r'\bEm là Tommy\b', 'Cháu là Tommy', text)
    text = re.sub(r'\bem là Tommy\b', 'cháu là Tommy', text)
    text = re.sub(r'\bCòn em là\b', 'Còn cháu là', text)
    text = re.sub(r'\bcòn em là\b', 'còn cháu là', text)
    text = re.sub(r'\bEm xin phép\b', 'Cháu xin phép', text)
    text = re.sub(r'\bem xin phép\b', 'cháu xin phép', text)
    text = re.sub(r'\bEm xin lỗi\b', 'Cháu xin lỗi', text)
    text = re.sub(r'\bem xin lỗi\b', 'cháu xin lỗi', text)
    text = re.sub(r'\bCho em xin\b', 'Cho cháu xin', text)
    text = re.sub(r'\bcho em xin\b', 'cho cháu xin', text)
    text = re.sub(r'\bEm hy vọng\b', 'Cháu hy vọng', text)
    text = re.sub(r'\bem hy vọng\b', 'cháu hy vọng', text)
    text = re.sub(r'\bEm tin rằng\b', 'Cháu tin rằng', text)
    text = re.sub(r'\bem tin rằng\b', 'cháu tin rằng', text)
    text = re.sub(r'\bEm chắc chắn\b', 'Cháu chắc chắn', text)
    text = re.sub(r'\bem chắc chắn\b', 'cháu chắc chắn', text)
    text = re.sub(r'\bEm nóng lòng\b', 'Cháu nóng lòng', text)
    text = re.sub(r'\bem nóng lòng\b', 'cháu nóng lòng', text)
    text = re.sub(r'\bNếu là em thì em\b', 'Nếu là cháu thì cháu', text)
    text = re.sub(r'\bnếu là em thì em\b', 'nếu là cháu thì cháu', text)
    text = re.sub(r'\bGiờ em sẽ mở\b', 'Giờ cháu sẽ mở', text)
    text = re.sub(r'\bÝ em là\b', 'Ý cháu là', text)
    text = re.sub(r'\bý em là\b', 'ý cháu là', text)
    text = re.sub(r'\bĐể em xem nào\b', 'Để cháu xem nào', text)
    text = re.sub(r'\bđể em xem nào\b', 'để cháu xem nào', text)
    text = re.sub(r'\bĐừng bận tâm đến em\b', 'Đừng bận tâm đến cháu', text)
    text = re.sub(r'\bđừng bận tâm đến em\b', 'đừng bận tâm đến cháu', text)
    text = re.sub(r'\btrước khi em quên\b', 'trước khi cháu quên', text)
    text = re.sub(r'\btrước khi em quên mất\b', 'trước khi cháu quên mất', text)
    text = re.sub(r'\bđã nói với em\b', 'đã nói với cháu', text)
    text = re.sub(r'\bchào em\b', 'chào cháu', text)
    text = re.sub(r'\bVui quá Em đã đến đây\b', 'Thật vui vì cháu đã đến đây', text)
    text = re.sub(r'\bcho em\b', 'cho cháu', text)
    text = re.sub(r'\bvới em\b', 'với cháu', text)
    text = re.sub(r'\bđến em\b', 'đến cháu', text)
    text = re.sub(r'\bcủa em\b', 'của cháu', text)
    text = re.sub(r'\bở em\b', 'ở cháu', text)
    text = re.sub(r'\bvề em\b', 'về cháu', text)

    # Convert 2nd person (player as 'mình') -> 'cậu'
    text = re.sub(r'\bChào mừng mình\b', 'Chào mừng cậu', text)
    text = re.sub(r'\bchào mừng mình\b', 'chào mừng cậu', text)
    text = re.sub(r'\bchúc mừng mình\b', 'chúc mừng cậu', text)
    text = re.sub(r'\bđón tiếp mình\b', 'đón tiếp cậu', text)
    text = re.sub(r'\bchờ mình\b', 'chờ cậu', text)
    text = re.sub(r'\bcho mình\b', 'cho cậu', text)
    text = re.sub(r'\bvới mình\b', 'với cậu', text)
    text = re.sub(r'\bcủa mình\b', 'của cậu', text)
    text = re.sub(r'\bvề mình\b', 'về cậu', text)
    text = re.sub(r'\bđến mình\b', 'đến cậu', text)
    text = re.sub(r'\bgiúp mình\b', 'giúp cậu', text)
    text = re.sub(r'\bhỗ trợ mình\b', 'hỗ trợ cậu', text)
    text = re.sub(r'\bhướng dẫn mình\b', 'hướng dẫn cậu', text)
    text = re.sub(r'\bdành cho mình\b', 'dành cho cậu', text)
    text = re.sub(r'\bđược đón tiếp mình\b', 'được đón tiếp cậu', text)
    text = re.sub(r'\bthông tin của mình\b', 'thông tin của cậu', text)
    text = re.sub(r'\bđơn đăng ký của mình\b', 'đơn đăng ký của cậu', text)
    text = re.sub(r'\bảnh chân dung của mình\b', 'ảnh chân dung của cậu', text)
    text = re.sub(r'\bhồ sơ cư dân của mình\b', 'hồ sơ cư dân của cậu', text)
    text = re.sub(r'\btổ ấm mới của mình\b', 'tổ ấm mới của cậu', text)
    text = re.sub(r'\bchuyến bay của mình\b', 'chuyến bay của cậu', text)
    text = re.sub(r'\bhòn đảo mới của mình\b', 'hòn đảo mới của cậu', text)
    text = re.sub(r'\bngôi nhà cũ của mình\b', 'ngôi nhà cũ của cậu', text)
    text = re.sub(r'\bmình muốn bán gì\b', 'cậu muốn bán gì', text, flags=re.I)
    text = re.sub(r'\bmình có thể tham gia\b', 'cậu có thể tham gia', text, flags=re.I)
    text = re.sub(r'\bmình thấy đó\b', 'cậu thấy đó', text, flags=re.I)
    text = re.sub(r'\bmình không cần lo\b', 'cậu không cần lo', text, flags=re.I)
    text = re.sub(r'\bmình bỏ lỡ nó\b', 'cậu bỏ lỡ nó', text, flags=re.I)
    text = re.sub(r'\bmình thích món này\b', 'cậu thích món này', text, flags=re.I)
    text = re.sub(r'\bmình đã sẵn sàng\b', 'cậu đã sẵn sàng', text, flags=re.I)
    text = re.sub(r'\bmình đã mua hàng\b', 'cậu đã mua hàng', text, flags=re.I)
    text = re.sub(r'\bmình vừa bán cho\b', 'cậu vừa bán cho', text, flags=re.I)
    text = re.sub(r'\bmình rút điện thoại ra\b', 'cậu rút điện thoại ra', text, flags=re.I)
    text = re.sub(r'\bmình có thực sự chắc chắn\b', 'cậu có thực sự chắc chắn', text, flags=re.I)
    text = re.sub(r'\bmình muốn mua\b', 'cậu muốn mua', text, flags=re.I)
    text = re.sub(r'\bmình muốn\b', 'cậu muốn', text, flags=re.I)
    text = re.sub(r'\bcho hôm nay mình à\b', 'cho cậu hôm nay không ạ', text, flags=re.I)
    text = re.sub(r'\bhôm nay mình à\b', 'hôm nay cậu nhé', text, flags=re.I)

    # Fix remaining isolated 'em' as self
    text = re.sub(r'\bEm biết rằng\b', 'Cháu biết rằng', text)
    text = re.sub(r'\bem biết rằng\b', 'cháu biết rằng', text)
    text = re.sub(r'\bEm có một\b', 'Cháu có một', text)
    text = re.sub(r'\bem có một\b', 'cháu có một', text)
    text = re.sub(r'\bEm sẽ rất tiếc\b', 'Cháu sẽ rất tiếc', text)
    text = re.sub(r'\bem sẽ rất tiếc\b', 'cháu sẽ rất tiếc', text)
    text = re.sub(r'\bEm nghĩ rằng\b', 'Cháu nghĩ rằng', text)
    text = re.sub(r'\bem nghĩ rằng\b', 'cháu nghĩ rằng', text)
    text = re.sub(r'\bEm thấy rằng\b', 'Cháu thấy rằng', text)
    text = re.sub(r'\bem thấy rằng\b', 'cháu thấy rằng', text)

    return text

def run():
    files_to_process = []
    for d in TARGET_DIRS:
        for root, _, files in os.walk(d):
            for f in files:
                if f.endswith('.msbt.json'):
                    files_to_process.append(os.path.join(root, f))
    files_to_process.extend(TARGET_FILES)

    modified_count = 0
    string_change_count = 0

    for fpath in files_to_process:
        if not os.path.exists(fpath):
            continue
        with open(fpath, 'r', encoding='utf-8') as fp:
            data = json.load(fp)
        
        dirty = False
        for e in data.get('entries', []):
            dst = e.get('dst', '')
            cleaned = clean_dialogue(dst)
            if cleaned != dst:
                e['dst'] = cleaned
                dirty = True
                string_change_count += 1
        
        if dirty:
            with open(fpath, 'w', encoding='utf-8') as fp:
                json.dump(data, fp, ensure_ascii=False, indent=2)
            modified_count += 1

    print(f"Timmy & Tommy Cleaner: Modified {modified_count} files, updated {string_change_count} strings.")

if __name__ == '__main__':
    run()
