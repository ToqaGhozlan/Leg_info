import json
import os


# =========================
# قراءة الملف الأساسي
# =========================
input_file = r"C:\Users\user\Desktop\Legs\Laws\Articles\All\All\V06_Laws_fixMissedArt.json"

with open(input_file, "r", encoding="utf-8-sig") as f:
    laws = json.load(f)


# =========================
# تقسيم حسب الحالة
# =========================
act_legs = []
non_act_legs = []

for law in laws:
    status = law.get("Status", "").strip()

    if status == "ساري":
        act_legs.append(law)

    elif status == "غير ساري":
        non_act_legs.append(law)


# =========================
# دالة تقسيم القوانين
# =========================
def split_laws(data):
    tables = []
    org = []
    base = []
    mod = []

    for law in data:
        name = law.get("Leg_Name", "").strip()

        if name.startswith(("ملحق", "جدول")):
            tables.append(law)
        else:
            org.append(law)

    for law in org:
        name = law.get("Leg_Name", "").strip()

        if "معدل" in name:
            mod.append(law)
        else:
            base.append(law)

    return tables, org, base, mod


# =========================
# تقسيم الساري
# =========================
act_tables_leg, act_orgLaws, act_baseLeg, act_modLeg = split_laws(act_legs)

# =========================
# تقسيم غير الساري
# =========================
inAct_tables_leg, inAct_orgLaws, inAct_baseLeg, inAct_modLeg = split_laws(non_act_legs)


# =========================
# دالة حفظ JSON
# =========================
def save_json(path, data):
    folder = os.path.dirname(path)
    os.makedirs(folder, exist_ok=True)

    with open(path, "w", encoding="utf-8-sig") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


# =========================
# حفظ غير الساري
# =========================
save_json(
    r"C:\Users\user\Desktop\Legs\Laws\Articles\Inactive\All\non_act_legs.json",
    non_act_legs
)

save_json(
    r"C:\Users\user\Desktop\Legs\Laws\Articles\Inactive\Legs\All\All_Legs.json",
    inAct_orgLaws
)

save_json(
    r"C:\Users\user\Desktop\Legs\Laws\Articles\Inactive\Tables\tablesLeg.json",
    inAct_tables_leg
)

save_json(
    r"C:\Users\user\Desktop\Legs\Laws\Articles\Inactive\Legs\Base\baseLeg.json",
    inAct_baseLeg
)

save_json(
    r"C:\Users\user\Desktop\Legs\Laws\Articles\Inactive\Legs\Mod\modLeg.json",
    inAct_modLeg
)


# =========================
# حفظ الساري
# =========================
save_json(
    r"C:\Users\user\Desktop\Legs\Laws\Articles\Active\All\act_legs.json",
    act_legs
)

save_json(
    r"C:\Users\user\Desktop\Legs\Laws\Articles\Active\Legs\All\All_Legs.json",
    act_orgLaws
)

save_json(
    r"C:\Users\user\Desktop\Legs\Laws\Articles\Active\Tables\tablesLeg.json",
    act_tables_leg
)

save_json(
    r"C:\Users\user\Desktop\Legs\Laws\Articles\Active\Legs\Base\baseLeg.json",
    act_baseLeg
)

save_json(
    r"C:\Users\user\Desktop\Legs\Laws\Articles\Active\Legs\Mod\modLeg.json",
    act_modLeg
)


# =========================
# إحصائيات
# =========================
print("===== ACTIVE =====")
print("All:", len(act_legs))
print("Original Laws:", len(act_orgLaws))
print("Base:", len(act_baseLeg))
print("Modified:", len(act_modLeg))
print("Tables:", len(act_tables_leg))

print()

print("===== INACTIVE =====")
print("All:", len(non_act_legs))
print("Original Laws:", len(inAct_orgLaws))
print("Base:", len(inAct_baseLeg))
print("Modified:", len(inAct_modLeg))
print("Tables:", len(inAct_tables_leg))