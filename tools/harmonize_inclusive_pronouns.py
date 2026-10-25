import json
import glob
import re
import os

all_files = glob.glob('translated/**/*.json', recursive=True)

chi_rules = [
    # Talking about family
    (r'bố mẹ chị\s*và\s*chúng chị', 'bố mẹ chị và cả nhà'),
    (r'thăm bố mẹ\s*và\s*chúng chị', 'thăm bố mẹ và cả nhà'),
    (r'cả hai chúng chị', 'cả hai chị em mình'),
    (r'hai chúng chị', 'hai chị em mình'),
    (r'Tình bạn của chúng chị', 'Tình bạn của chị em mình'),
    (r'tình bạn của chúng chị', 'tình bạn của chị em mình'),
    (r'Tình cậu của chúng chị', 'Tình bạn của chị em mình'),
    (r'tình cậu của chúng chị', 'tình bạn của chị em mình'),
    (r'sở thích của chúng chị', 'sở thích của chị em mình'),
    (r'cuộc sống của chúng chị', 'cuộc sống của chị em mình'),
    (r'hòn đảo của chúng chị', 'hòn đảo của chúng ta'),
    (r'đảo của chúng chị', 'đảo của tụi mình'),
    (r'chúng chị là hàng xóm', 'chị em mình là hàng xóm'),
    (r'Chúng chị là hàng xóm', 'Chị em mình là hàng xóm'),
    (r'Chúng chị lại gặp nhau', 'Chị em mình lại gặp nhau'),
    (r'chúng chị lại gặp nhau', 'chị em mình lại gặp nhau'),
    (r'Chúng chị gặp nhau', 'Chị em mình gặp nhau'),
    (r'chúng chị gặp nhau', 'chị em mình gặp nhau'),
    (r'Chúng chị tiếp tục gặp nhau', 'Chị em mình cứ hữu duyên gặp nhau hoài'),
    # General sisterly inclusive
    (r'\bChúng chị\b', 'Chị em mình'),
    (r'\bchúng chị\b', 'chị em mình'),
]

bac_rules = [
    (r'bác và lũ cháu', 'bác và đám bạn già'),
    (r'Chúng bác đã làm cho cháu một chiếc piñata', 'Mọi người đã làm cho cháu một chiếc piñata'),
    (r'chúng bác đã làm cho cháu một chiếc piñata', 'mọi người đã làm cho cháu một chiếc piñata'),
    (r'Chúng bác làm chiếc piñata này', 'Mọi người làm chiếc piñata này'),
    (r'chúng bác làm chiếc piñata này', 'mọi người làm chiếc piñata này'),
    (r'Chúng bác mở cửa hàng ngày', 'Tiệm mở cửa hàng ngày'),
    (r'chúng bác mở cửa hàng ngày', 'tiệm mở cửa hàng ngày'),
    (r'Chúng bác có một bảo tàng', 'Đảo mình có một bảo tàng'),
    (r'chúng bác có một bảo tàng', 'đảo mình có một bảo tàng'),
    (r'khách của chúng bác', 'khách của nhà bác'),
    (r'vị khách đầu tiên của chúng bác', 'vị khách đầu tiên của nhà bác'),
    (r'phòng nghỉ của chúng bác', 'phòng nghỉ của nhà bác'),
    (r'khách sạn của chúng bác', 'khách sạn của nhà bác'),
    (r'chúng bác đã mở khách sạn', 'nhà bác đã mở khách sạn'),
    (r'Chúng bác có một vị khách', 'Nhà bác có một vị khách'),
    (r'chúng bác có một vị khách', 'nhà bác có một vị khách'),
    (r'Tốt nhất chúng bác nên', 'Tốt nhất bác cháu mình nên'),
    (r'tốt nhất chúng bác nên', 'tốt nhất bác cháu mình nên'),
    (r'chúng bác hãy', 'bác cháu mình hãy'),
    (r'Chúng bác hãy', 'Bác cháu mình hãy'),
    (r'Nhờ có các cháu mà chúng bác', 'Nhờ có cháu mà nhà bác'),
    (r'Nhờ có cháu mà chúng bác', 'Nhờ có cháu mà nhà bác'),
    (r'\bChúng bác\b', 'Bác cháu mình'),
    (r'\bchúng bác\b', 'bác cháu mình'),
]

total_chi_fixed = 0
total_bac_fixed = 0
files_modified = set()

for fp in all_files:
    # Only touch files in translated/
    with open(fp, 'r', encoding='utf-8') as f:
        d = json.load(f)
    
    changed = False
    for e in d.get('entries', []):
        cur_dst = e.get('dst', '')
        if not cur_dst:
            continue
        
        new_dst = cur_dst
        if 'chúng chị' in new_dst.lower():
            for pat, repl in chi_rules:
                new_dst = re.sub(pat, repl, new_dst)
            if new_dst != cur_dst:
                old_tags = re.findall(r'\{TAG:[^}]+\}', cur_dst)
                new_tags = re.findall(r'\{TAG:[^}]+\}', new_dst)
                assert old_tags == new_tags, f"Tag mismatch in {fp}::{e.get('label')}"
                e['dst'] = new_dst
                changed = True
                total_chi_fixed += 1
                cur_dst = new_dst

        if 'chúng bác' in new_dst.lower():
            for pat, repl in bac_rules:
                new_dst = re.sub(pat, repl, new_dst)
            if new_dst != cur_dst:
                old_tags = re.findall(r'\{TAG:[^}]+\}', cur_dst)
                new_tags = re.findall(r'\{TAG:[^}]+\}', new_dst)
                assert old_tags == new_tags, f"Tag mismatch in {fp}::{e.get('label')}"
                e['dst'] = new_dst
                changed = True
                total_bac_fixed += 1
                cur_dst = new_dst

    if changed:
        with open(fp, 'w', encoding='utf-8') as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
        files_modified.add(fp)

print(f"Harmonized 'chúng chị': {total_chi_fixed}")
print(f"Harmonized 'chúng bác': {total_bac_fixed}")
print(f"Total files updated: {len(files_modified)}")
