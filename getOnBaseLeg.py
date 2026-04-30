import json
import re
import unicodedata

# دالة Normalization محسنة للنصوص العربية (خاصة بالقوانين)
def normalize_arabic(text):
    if not text:
        return ""
   
    # إزالة التشكيل
    text = "".join(
        c for c in unicodedata.normalize("NFKD", text)
        if unicodedata.category(c) != "Mn"
    )
   
    # إزالة التطويل (المد)
    text = re.sub(r"ـ+", "", text)
   
    # توحيد الحروف
    text = re.sub(r"[إأآ]", "ا", text)
    text = re.sub(r"ى", "ي", text)
    text = re.sub(r"ة", "ه", text)
   
    # إزالة الرموز (مع الإبقاء على الأرقام والأقواس والنقاط)
    text = re.sub(r"[^\w\s().]", " ", text)
   
    # توحيد المسافات
    text = re.sub(r"\s+", " ", text).strip()
   
    return text


# ====================== الكود الرئيسي ======================
with open(r"C:\Users\user\Desktop\Legs\Laws\Articles\All\Legs\Mod\modLeg.json", 'r', encoding='utf-8-sig') as file:
    mod_legArt = json.load(file)


# النمط الأول (القديم) - يبحث عن "يقرا ... المشار إليه"
pattern1 = r"و?\s*ي?\s*قر[اأإآ]\s*(.+?)\s*المشار\s*[اأإآ]?\s*ليه?"

# النمط الثاني (الجديد) - يبحث عن "يقرا مع النص الاصلي"
pattern2 = r"يقرا\s+مع\s+القانون\s+الاصلي\s*(.+?)(?=\s*(?:المشار|ويقرا|يقرا|،|$))"


for leg in mod_legArt:
    first_art = leg.get('Articles', [None])[0]
    if not first_art:
        leg["Base_Leg"] = ""
        continue
    
    # استخراج النص
    text = first_art.get("text", "") if isinstance(first_art, dict) else str(first_art)
    
    # تطبيق الـ Normalization
    normalized_text = normalize_arabic(text)
   
    # محاولة الباترن الأول أولاً
    match = re.search(pattern1, normalized_text, re.IGNORECASE | re.DOTALL)
    
    if not match:
        # إذا ما نجح الباترن الأول → جرب الباترن الثاني
        match = re.search(pattern2, normalized_text, re.IGNORECASE | re.DOTALL)
    
    if match:
        base_leg_raw = match.group(1).strip()
        # تنظيف النتيجة المستخرجة
        leg["Base_Leg"] = normalize_arabic(base_leg_raw)
    else:
        leg["Base_Leg"] = ""


# حفظ الملف
with open(r"Mod_Laws_with_Base.json",
          'w', encoding='utf-8-sig') as file:
    json.dump(mod_legArt, file, ensure_ascii=False, indent=4)

print("✅ تمت إضافة Base_Leg بنجاح مع الباترن الثاني (يقرا مع النص الاصلي)!")
print(f"تم معالجة {len(mod_legArt)} قانون")