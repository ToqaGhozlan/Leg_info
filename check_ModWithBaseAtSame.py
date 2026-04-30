import json


with open(r"C:\Users\user\Desktop\Legs\V02_Mod_Laws_with_Base_Only.json", "r", encoding = "utf-8-sig") as file:
    modLaws = json.load(file)
c = 0
for leg in modLaws:
    leg_name = leg.get("Leg_Name", "")
    if "معدل"  in leg_name and "تعديلاته"  in leg_name:
       print(leg_name)
       c += 1

print(c)