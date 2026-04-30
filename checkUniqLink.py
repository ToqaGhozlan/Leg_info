import json
from collections import Counter
import re
from collections import defaultdict



with open(r"Laws\Articles\All\All\V01_Laws.json", 'r', encoding='utf-8-sig') as f:
    data = json.load(f)

# check the uniquenesss of the links
# links = [ leg['link'] for leg in data ]
# print(len(set(links)), len(links))


all_legs = []
for leg in data:
    Leg_Name = leg['Leg_Name']
    new_Leg_Name = Leg_Name.split('وتعديلاته')[0].strip()
    all_legs.append(new_Leg_Name)

org_legs = []
for leg in data:
    Leg_Name = leg['Leg_Name']
    org_legs.append(Leg_Name)
print(len(set(all_legs)), len(all_legs), Counter(all_legs).most_common(2))
print(len(set(org_legs)), len(org_legs))



groups = defaultdict(list)

for leg in data:
    original = leg['Leg_Name']
    cleaned = re.sub(r'\s*وتعديلاته.*$', '', original).strip()
    
    groups[cleaned].append(original)

original_duplicates = []
new_duplicates = []

for cleaned, originals in groups.items():
    if len(originals) > 1:
        unique_originals = set(originals)
        
        if len(unique_originals) == 1:
            original_duplicates.append((cleaned, originals))
        else:
            new_duplicates.append(originals)

print("تكرار أصلي:", len(original_duplicates))
#print("تكرار بسبب الحذف:", new_duplicates[0], type(new_duplicates[0]))
dup_leg_name = [leg[0] for leg in new_duplicates]
print(dup_leg_name)

filtered_legs = [leg for leg in data if leg['Leg_Name'] not in dup_leg_name and leg['Leg_Name'] not in ["جدول رقم 7 لسنة 2019 \(جدول الإيرادات العامة للسنوات 2017 - 2021 ملحق بقانون الموازنة العامة للسنة المالية 2019 لسنة 2019\)"]]
with open(r"Laws\Articles\All\All\V02_Laws_nonDupSubName.json", 'w', encoding='utf-8-sig') as f:
    json.dump(filtered_legs, f, ensure_ascii=False, indent=4)
