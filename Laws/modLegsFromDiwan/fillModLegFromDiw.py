import pandas as pd
import json

# File paths
file_path1 = r"C:\Users\user\Desktop\Legs\Laws\modLegsFromDiwan\aft_ch\part_1.xlsx"
file_path2 = r"C:\Users\user\Desktop\Legs\Laws\modLegsFromDiwan\aft_ch\part_2.xlsx"
file_path3 = r"C:\Users\user\Desktop\Legs\Laws\modLegsFromDiwan\aft_ch\part_3.xlsx"

# Read files
file_1 = pd.read_excel(file_path1)
file_2 = pd.read_excel(file_path2)
file_3 = pd.read_excel(file_path3)

# Read JSON
with open(r"C:\Users\user\Desktop\Legs\V03_delNonMod.json", "r", encoding="utf-8-sig") as file:
    laws = json.load(file)

# Build tuples
orgPerModLeg = (
    list(zip(file_1["base_law"], file_1["Leg_Name"])) +
    list(zip(file_2["base_law"], file_2["Leg_Name"])) +
    list(zip(file_3["base_law"], file_3["Leg_Name"]))
)

# Fill missing Base_Leg
for law in laws:
    leg_name = law.get("Leg_Name", "")
    base_leg = law.get("Base_Leg", "")

    if not base_leg:
        for base, mod in orgPerModLeg:
            if mod == leg_name:
                law["Base_Leg"] = base
                break

# Save file
with open(r"C:\Users\user\Desktop\Legs\V06_Mod_Laws_with_Base_Filled.json", "w", encoding="utf-8-sig") as f:
    json.dump(laws, f, ensure_ascii=False, indent=4)

print("Done")