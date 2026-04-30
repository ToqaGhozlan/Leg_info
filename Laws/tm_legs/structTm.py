import json
from datetime import datetime

# =========================
# Load JSON file
# =========================
input_file = r"C:\Users\user\Desktop\Legs\V08_ModLaws.json"

with open(input_file, "r", encoding="utf-8-sig") as f:
    data = json.load(f)

# =========================
# Helper Functions
# =========================
def safe_int(val):
    try:
        return int(val)
    except:
        return 999999

def safe_date(val):
    try:
        return datetime.strptime(val.strip(), "%d-%m-%Y")
    except:
        return datetime.max

# =========================
# Group by Base_Leg
# =========================
grouped = {}

for row in data:
    if row.get("Base_Name", ""):
        base_leg = row.get("Base_Name", "").strip()
    else:
        base_leg = row.get("Base_Leg", "").strip()
    
    # Skip empty Base_Leg
    if not base_leg:
        continue

    grouped.setdefault(base_leg, []).append(row)

# =========================
# Sort inside each group
# Priority:
# 1. Year
# 2. Leg_Number
# 3. Magazine_Date
# =========================
result = []

for base_leg, rows in grouped.items():

    rows_sorted = sorted(
        rows,
        key=lambda x: (
            safe_int(x.get("Year", "")),
            safe_int(x.get("Leg_Number", "")),
            safe_date(x.get("Magazine_Date", ""))
        )
    )

    result.append({
        "base_leg": base_leg,
        "Mod_leg": [r["Leg_Name"] for r in rows_sorted]
    })

# =========================
# Save Output
# =========================
output_file = r"C:\Users\user\Desktop\Legs\V09_grouped_output.json"

with open(output_file, "w", encoding="utf-8-sig") as f:
    json.dump(result, f, ensure_ascii=False, indent=4)

print("Done.")