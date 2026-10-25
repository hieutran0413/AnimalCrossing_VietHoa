import json
import re

# 1. OT_Greet_Field1::001
fp1 = 'translated/TalkNNpc_USen/G3_Ot/Greet/OT_Greet_Field1.msbt.json'
with open(fp1, 'r', encoding='utf-8') as f:
    d1 = json.load(f)
for e in d1['entries']:
    if e['label'] == '001':
        cur = e['dst']
        new_dst = re.sub(r'So happy to see you\s*bright and early,', 'Thật vui khi thấy cưng dậy sớm thế này,', cur)
        assert re.findall(r'\{TAG:[^}]+\}', cur) == re.findall(r'\{TAG:[^}]+\}', new_dst)
        e['dst'] = new_dst
        break
with open(fp1, 'w', encoding='utf-8') as f:
    json.dump(d1, f, ensure_ascii=False, indent=2)

# 2. HA_Quest_VisitN_Trade::203
fp2 = 'translated/TalkNNpc_USen/B2_Ha/Quest/HA_Quest_VisitN_Trade.msbt.json'
with open(fp2, 'r', encoding='utf-8') as f:
    d2 = json.load(f)
for e in d2['entries']:
    if e['label'] == '203':
        cur = e['dst']
        new_dst = cur
        new_dst = re.sub(r'Take good care of your\s*', 'Nhớ giữ gìn cẩn thận món ', new_dst)
        new_dst = re.sub(r'Oh, and if you find any sweat stains,\s*uh', 'À, nếu cậu có thấy vết mồ hôi nào dính trên đó thì... ờ', new_dst)
        new_dst = re.sub(r'they didn\'t come from me\.', 'không phải của tớ đâu nha.', new_dst)
        assert re.findall(r'\{TAG:[^}]+\}', cur) == re.findall(r'\{TAG:[^}]+\}', new_dst)
        e['dst'] = new_dst
        break
with open(fp2, 'w', encoding='utf-8') as f:
    json.dump(d2, f, ensure_ascii=False, indent=2)

print("Applied final fixes cleanly.")
