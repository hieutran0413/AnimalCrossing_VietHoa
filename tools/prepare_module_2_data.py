import os, json, re

with open('/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/tools/giant_idiom_matches.json', 'r') as f:
    giant = json.load(f)

print("Files in thay_doi_tam_tri:")
for item in giant.get('thay_doi_tam_tri', []):
    print(f"('{item[0]}', '{item[1]}'),")
