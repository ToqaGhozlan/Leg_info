import json


with open(r"C:\Users\user\Desktop\Legs\Laws\Articles\All\All\V06_Laws_fixMissedArt.json", "r", encoding = "utf-8-sig") as laws :
    laws = json.load(laws)

tables_leg, orgLaws,  = [], []
baseLeg, modLeg = [], []
for law in laws:
    name = law.get("Leg_Name", "")
    if  name.startswith("ملحق") or name.startswith("جدول") or name.startswith("جدول") :
        tables_leg.append(law)
    else:
        orgLaws.append(law)

for law in orgLaws:
    name = law.get("Leg_Name", "")
    if  'معدل' in name :
        modLeg.append(law)
    else:
        baseLeg.append(law)

with open(r"Laws\Articles\All\Legs\All\All_Legs.json", 'w', encoding='utf-8-sig') as f:  
    json.dump(orgLaws, f, ensure_ascii=False, indent=4)

with open(r"Laws\Articles\All\Tables\tablesLeg.json", 'w', encoding='utf-8-sig') as f:  
    json.dump(tables_leg, f, ensure_ascii=False, indent=4)

with open(r"Laws\Articles\All\Legs\Base\baseLeg.json", 'w', encoding='utf-8-sig') as f:  
    json.dump(baseLeg, f, ensure_ascii=False, indent=4)

with open(r"Laws\Articles\All\Legs\Mod\modLeg.json", 'w', encoding='utf-8-sig') as f:  
    json.dump(modLeg, f, ensure_ascii=False, indent=4)
print(len(modLeg), len(baseLeg), len(tables_leg), len(orgLaws))