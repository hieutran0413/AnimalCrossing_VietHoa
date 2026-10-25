import json
import re

with open('/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/tools/core_157_items.json', 'r', encoding='utf-8') as f:
    items = json.load(f)

with open('/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/tools/core_keys_to_process.json', 'r', encoding='utf-8') as f:
    keys = json.load(f)

# Let's inspect the remaining 5 missing keys in core_keys_to_process.json:
# 'TalkNNpc_USen/B3_Ko/OneRoom/KO_FacilityEvent_Hospital.msbt.json::051_02'
# 'TalkSNpc_USen/alw/SP_alw_Spot_WherearenGarden.msbt.json::111_01'
# 'TalkSNpc_USen/alw/SP_alw_Spot_WherearenGarden.msbt.json::111_02'
# 'TalkSNpc_USen/alw/SP_alw_Spot_WherearenGarden.msbt.json::119_02'
# 'TalkSNpc_USen/alw/SP_alw_02_Commune.msbt.json::006'

for k in ['TalkNNpc_USen/B3_Ko/OneRoom/KO_FacilityEvent_Hospital.msbt.json::051_02',
          'TalkSNpc_USen/alw/SP_alw_Spot_WherearenGarden.msbt.json::111_01',
          'TalkSNpc_USen/alw/SP_alw_Spot_WherearenGarden.msbt.json::111_02',
          'TalkSNpc_USen/alw/SP_alw_Spot_WherearenGarden.msbt.json::119_02',
          'TalkSNpc_USen/alw/SP_alw_02_Commune.msbt.json::006']:
    if k in items:
        print(f"=== {k} : {items[k]['category']} ===")
        print("DST:", repr(items[k]['dst']))
