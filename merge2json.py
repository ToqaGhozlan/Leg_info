import json

with open(r"C:\Users\user\Desktop\Legs\V07_Mod_Laws_with_Base_LastFilled.json", 'r', encoding='utf-8-sig') as file:
    modLaws_p1 = json.load(file)

with open(r"C:\Users\user\Desktop\Legs\V02_Mod_Laws_with_Base_Only.json", 'r', encoding='utf-8-sig') as file:
    modLaws_p2 = json.load(file)

merged_ModLaws = modLaws_p1 + modLaws_p2
with open(r"V08_ModLaws.json", 'w', encoding='utf-8-sig') as file:
    json.dump(merged_ModLaws, file, ensure_ascii=False, indent=4)