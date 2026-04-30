import json

with open(r"C:\Users\user\Desktop\Legs\Laws\Articles\All\All\V04_Laws_fillMissedLinks.json", 'r', encoding='utf-8-sig') as f:
    all_laws = json.load(f)

with open(r"C:\Users\user\Desktop\Legs\scraping\qistas_laws_v02.json", 'r', encoding='utf-8-sig') as f:
    filled_laws = json.load(f)

# تحويل القائمة إلى dictionary لسرعة البحث
filled_map = {leg["url"]: leg for leg in filled_laws}

for law in all_laws:
    link = law.get("link", "")
    org_articles = law.get("Articles", [])

    if link in filled_map:
        filled_articles = filled_map[link].get("Articles", [])
        new_articles = []

        for i, article in enumerate(org_articles):
            if i < len(filled_articles):
                article['title'] = filled_articles[i].get('title', '')
                article['text'] = filled_articles[i].get('text', '')
            new_articles.append(article)

        law['Articles'] = new_articles

# حفظ الملف
with open(r"C:\Users\user\Desktop\Legs\Laws\Articles\All\All\V05_Laws_filledMissedLinks.json", 'w', encoding='utf-8-sig') as f:
    json.dump(all_laws, f, ensure_ascii=False, indent=4)