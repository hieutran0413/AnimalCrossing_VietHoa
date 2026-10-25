#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os, json, re

TARGET_DIRS = [
    'translated/TalkSNpc_USen/rcm',
    'translated/TalkSNpc_USen/rct',
]
TARGET_FILES = [
    'translated/Tutorials_USen/Tutorials_Prologue1_Airport.msbt.json',
    'translated/Tutorials_USen/Tutorials_Prologue2_Arrival.msbt.json',
]

def clean_dialogue(text):
    # Idioms and MT blunders
    text = re.sub(r'chạy số\b', 'tính tiền', text, flags=re.I)
    text = re.sub(r'đang nói!\b', 'xin nghe ạ!', text)
    text = re.sub(r'làm cho nó hoạt động được hai chúng mình\b', 'thu xếp được cho cả hai chúng cháu', text, flags=re.I)
    text = re.sub(r'em sợ\b', 'cháu e là vậy ạ', text, flags=re.I)
    text = re.sub(r'đánh giá cao\b', 'rất cảm kích', text, flags=re.I)
    text = re.sub(r'Sẽ thế nào nếu em đề nghị mình\b', 'Cháu xin phép gửi cậu mức giá', text, flags=re.I)
    text = re.sub(r'mình đã có mang đến ngày hôm nay\b', 'cậu đã mang tới ngày hôm nay', text, flags=re.I)
    text = re.sub(r'thực sự yêu nhau\b', 'rất thích', text, flags=re.I)
    text = re.sub(r'để tăng cường mối quan hệ của tụi em\b', 'để gắn kết tình cảm anh em hơn', text, flags=re.I)
    text = re.sub(r'thấy đáng yêu nhất hoàng hôn\b', 'ngắm một cảnh hoàng hôn tuyệt đẹp', text, flags=re.I)
    text = re.sub(r'đang có rất nhiều chuyện niềm vui\b', 'đang có những giây phút rất vui vẻ', text, flags=re.I)
    text = re.sub(r'Tiêu một ít cũng vui mà thời gian bên nhau\b', 'Thật tuyệt khi được dành thời gian bên nhau', text, flags=re.I)
    text = re.sub(r'thích thú với mình\b', 'yêu thích món đồ này', text, flags=re.I)
    text = re.sub(r'Cho em xin ý kiến ​​của anh được không\b', 'Cháu có thể xin ý kiến của cậu được không ạ', text, flags=re.I)
    text = re.sub(r'Cho em xin ý kiến ​​của cậu được không\b', 'Cháu có thể xin ý kiến của cậu được không ạ', text, flags=re.I)

    # 1st person plural
    text = re.sub(r'\bTụi em\b', 'Tụi cháu', text)
    text = re.sub(r'\btụi em\b', 'tụi cháu', text)
    text = re.sub(r'\bChúng em\b', 'Chúng cháu', text)
    text = re.sub(r'\bchúng em\b', 'chúng cháu', text)
    text = re.sub(r'\bChúng mình\b', 'Chúng cháu', text)
    text = re.sub(r'\bchúng mình\b', 'chúng cháu', text)

    # Inverted pronouns
    text = re.sub(r'\bAnh có thể cho em\b', 'Cháu có thể trả cho cậu', text)
    text = re.sub(r'\banh có thể cho em\b', 'cháu có thể trả cho cậu', text)
    text = re.sub(r'\bAnh muốn kể mình\b', 'Cháu muốn nói với cậu', text)
    text = re.sub(r'\banh muốn kể mình\b', 'cháu muốn nói với cậu', text)
    text = re.sub(r'\bAnh trai em và em\b', 'Hai anh em cháu', text)
    text = re.sub(r'\banh trai em và em\b', 'hai anh em cháu', text)
    text = re.sub(r'\bAnh trai em\b', 'Anh trai cháu', text)
    text = re.sub(r'\banh trai em\b', 'anh trai cháu', text)
    text = re.sub(r'\bAnh trai của Em\b', 'Anh trai của cháu', text)
    text = re.sub(r'\banh trai của em\b', 'anh trai của cháu', text)
    text = re.sub(r'\banh trai của Em\b', 'anh trai của cháu', text)
    text = re.sub(r'\banh em chúng cháu\b', 'hai anh em cháu', text)

    # 1st person singular: Em / em -> Cháu / cháu
    # Contextual replacements
    text = re.sub(r'\bEm nên\b', 'Cháu nên', text)
    text = re.sub(r'\bem nên\b', 'cháu nên', text)
    text = re.sub(r'\bEm bận\b', 'Cháu bận', text)
    text = re.sub(r'\bem bận\b', 'cháu bận', text)
    text = re.sub(r'\bVì em\?!\b', 'Cho cháu ư?!', text)
    text = re.sub(r'\bvì em\?!\b', 'cho cháu ư?!', text)
    text = re.sub(r'\bVì em\b', 'Cho cháu', text)
    text = re.sub(r'\bvì em\b', 'cho cháu', text)
    text = re.sub(r'\bEm sống với\b', 'Cháu sống với', text)
    text = re.sub(r'\bem sống với\b', 'cháu sống với', text)
    text = re.sub(r'\bEm ở lại\b', 'Cháu ở lại', text)
    text = re.sub(r'\bem ở lại\b', 'cháu ở lại', text)
    text = re.sub(r'\bEm rời khỏi\b', 'Cháu rời khỏi', text)
    text = re.sub(r'\bem rời khỏi\b', 'cháu rời khỏi', text)
    text = re.sub(r'\bEm không thể làm thế\b', 'Cháu không thể làm thế', text)
    text = re.sub(r'\bem không thể làm thế\b', 'cháu không thể làm thế', text)
    text = re.sub(r'\bEm không thể\b', 'Cháu không thể', text)
    text = re.sub(r'\bem không thể\b', 'cháu không thể', text)
    text = re.sub(r'\bEm có thể\b', 'Cháu có thể', text)
    text = re.sub(r'\bem có thể\b', 'cháu có thể', text)
    text = re.sub(r'\bEm sẽ\b', 'Cháu sẽ', text)
    text = re.sub(r'\bem sẽ\b', 'cháu sẽ', text)
    text = re.sub(r'\bEm đã\b', 'Cháu đã', text)
    text = re.sub(r'\bem đã\b', 'cháu đã', text)
    text = re.sub(r'\bEm đang\b', 'Cháu đang', text)
    text = re.sub(r'\bem đang\b', 'cháu đang', text)
    text = re.sub(r'\bEm muốn\b', 'Cháu muốn', text)
    text = re.sub(r'\bem muốn\b', 'cháu muốn', text)
    text = re.sub(r'\bEm phải\b', 'Cháu phải', text)
    text = re.sub(r'\bem phải\b', 'cháu phải', text)
    text = re.sub(r'\bEm biết\b', 'Cháu biết', text)
    text = re.sub(r'\bem biết\b', 'cháu biết', text)
    text = re.sub(r'\bEm thấy\b', 'Cháu thấy', text)
    text = re.sub(r'\bem thấy\b', 'cháu thấy', text)
    text = re.sub(r'\bEm nhận ra\b', 'Cháu nhận ra', text)
    text = re.sub(r'\bem nhận ra\b', 'cháu nhận ra', text)

    # 2nd person (player as 'mình') -> 'cậu'
    text = re.sub(r'\bHẹn gặp lại mình\b', 'Hẹn gặp lại cậu', text)
    text = re.sub(r'\bhẹn gặp lại mình\b', 'hẹn gặp lại cậu', text)
    text = re.sub(r'\bgặp lại mình\b', 'gặp lại cậu', text)
    text = re.sub(r'\bmời mình\b', 'mời cậu', text)
    text = re.sub(r'\bnhắc mình\b', 'nhắc cậu', text)
    text = re.sub(r'\bhỏi mình\b', 'hỏi cậu', text)
    text = re.sub(r'\bbảo mình\b', 'bảo cậu', text)
    text = re.sub(r'\bmình tận hưởng\b', 'cậu tận hưởng', text)
    text = re.sub(r'\bmình thích thú\b', 'cậu thích thú', text)
    text = re.sub(r'\bmình đang mời\b', 'cậu đang mời', text)
    text = re.sub(r'\bmình có thể\b', 'cậu có thể', text)
    text = re.sub(r'\bmình không cần\b', 'cậu không cần', text)
    text = re.sub(r'\bmình cứ\b', 'cậu cứ', text)
    text = re.sub(r'\bcho mình\b', 'cho cậu', text)
    text = re.sub(r'\bcủa mình\b', 'của cậu', text)
    text = re.sub(r'\bvới mình\b', 'với cậu', text)
    text = re.sub(r'\bđến mình\b', 'đến cậu', text)
    text = re.sub(r'\bở mình\b', 'ở cậu', text)
    text = re.sub(r'\bvề mình\b', 'về cậu', text)

    return text

def run():
    files = []
    for d in TARGET_DIRS:
        for root, _, fs in os.walk(d):
            for f in fs:
                if f.endswith('.msbt.json'):
                    files.append(os.path.join(root, f))
    files.extend(TARGET_FILES)

    modified_count = 0
    string_count = 0
    for fpath in files:
        if not os.path.exists(fpath): continue
        with open(fpath, 'r', encoding='utf-8') as fp:
            data = json.load(fp)
        dirty = False
        for e in data.get('entries', []):
            dst = e.get('dst', '')
            cleaned = clean_dialogue(dst)
            if cleaned != dst:
                e['dst'] = cleaned
                dirty = True
                string_count += 1
        if dirty:
            with open(fpath, 'w', encoding='utf-8') as fp:
                json.dump(data, fp, ensure_ascii=False, indent=2)
            modified_count += 1

    print(f"Pass 2 Timmy & Tommy: Modified {modified_count} files, updated {string_count} strings.")

if __name__ == '__main__':
    run()
