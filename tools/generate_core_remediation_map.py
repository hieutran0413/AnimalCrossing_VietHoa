import os
import json
import re

# Load core items
with open('/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/tools/core_157_items.json', 'r', encoding='utf-8') as f:
    items = json.load(f)

with open('/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/tools/core_keys_to_process.json', 'r', encoding='utf-8') as f:
    keys = json.load(f)

print(f"Total keys to map: {len(keys)}")
