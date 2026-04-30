import json
import re
import unicodedata
from collections import defaultdict

# 🔹 دالة تنظيف النص (بقيت كما هي مع تحسين بسيط)
def normalize_text(text):
    if not text:
        return ""

    # إزالة التشكيل
    text = "".join(
        c for c in unicodedata.normalize("NFKD", text)
        if unicodedata.category(c) != "Mn"
    )

    # تحويل الأرقام العربية إلى إنجليزية
    text = text.translate(str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789"))

    # حذف التطويل
    text = re.sub(r"ـ+", "", text)

    # حذف الأقواس
    text = re.sub(r"[()]", " ", text)

    # توحيد الحروف
    text = re.sub(r"ة", "ه", text)
    text = re.sub(r"[إأآ]", "ا", text)

    # توحيد "سنة"
    text = re.sub(r"سنة", "سنه", text)

    # تنظيف المسافات
    text = re.sub(r"\s+", " ", text).strip()

    return text


# 🔹 قراءة الملفات
with open(r"C:\Users\user\Desktop\Legs\V01_Mod_Laws_with_Base.json", 'r', encoding='utf-8-sig') as file: 
    BaseModLegs = json.load(file)

with open(r"C:\Users\user\Desktop\Legs\Laws\Articles\All\Legs\Base\baseLeg.json", 'r', encoding='utf-8-sig') as file: 
    laws = json.load(file)


# 🔹 بناء lookup سريع
law_lookup = defaultdict(list)

for law in laws:
    year = str(law.get("Year", "")).strip()
    num = str(law.get("Leg_Number", "")).strip()
    name = law.get("Leg_Name", "")

    if year and num and not name.startswith("ملحق") and not name.startswith("جدول") and "معدل" not in name:
        law_lookup[(year, num)].append(name)


BaseModLegs_Only = []
HasNoBaseLeg = []
# 🔹 الباترن الجديد
# 1. لاستخراج رقم + سنة
pair_pattern = re.compile(
    r"رقم\s*[-–]?\s*\(?\s*(\d+)\s*\)?\s*(?:لسنه|سنه|لسنة|سنة)\s*(\d{4})"
)

# 2. لاستخراج السنة فقط (عند عدم وجود رقم)
year_only_pattern = re.compile(
    r"(?:لسنه|سنه|لسنة|سنة)\s*(\d{4})"
)

for leg in BaseModLegs:
    base_name = leg.get("Base_Leg", "")

    if base_name:
        clean_text = normalize_text(base_name)

        # محاولة استخراج رقم + سنة أولاً
        pair_match = pair_pattern.search(clean_text)

        if pair_match:
            number = pair_match.group(1)
            year = pair_match.group(2)
        else:
            # إذا ما لقاش رقم + سنة، نبحث عن السنة فقط
            year_match = year_only_pattern.search(clean_text)
            number = ""
            year = year_match.group(1) if year_match else ""

        leg['Base_Leg_Number'] = number
        leg['Base_Year'] = year

        # البحث في الـ lookup (يعمل فقط إذا كان في رقم وسنة)
        if number and year:
            matches = law_lookup.get((year, number), [])
            if len(matches) == 1:
                leg['Base_Name'] = matches[0]
            elif len(matches) > 1:
                leg['Base_Name'] = matches
                print(leg['Leg_Name'])
                print()
            else:
                leg['Base_Name'] = "Not_Found"
        else:
            leg['Base_Name'] = ""

        BaseModLegs_Only.append(leg)
    else:
        HasNoBaseLeg.append(leg)


# 🔹 حفظ الملف
with open(r"V02_Mod_Laws_with_Base_Only.json", 'w', encoding='utf-8-sig') as file:
    json.dump(BaseModLegs_Only, file, ensure_ascii=False, indent=4)


with open(r"V02_Mod_Laws_with_No_Base.json", 'w', encoding='utf-8-sig') as file:
    json.dump(HasNoBaseLeg, file, ensure_ascii=False, indent=4)

print("✅ تم استخراج الرقم والسنة بنجاح (مع دعم الحالات التي لا يوجد فيها رقم)")