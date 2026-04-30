import json

with open(r"C:\Users\user\Desktop\Legs\Laws\Articles\All\All\V04_Laws_fillMissedLinks.json", 'r', encoding='utf-8-sig') as f:
    all_laws = json.load(f)
c, v = 0, 0
missed_legs_links = []
for law in all_laws:
    articles = law.get("Articles", [])
    link = law['link']
    for article in articles:
        if not article.get("text"):
            missed_legs_links.append(link)
            c +=1
            break
    if len(articles) > 1 and   "يكون للعبارات" in articles[1].get("text"):
        missed_legs_links.append(link)
        v +=1

print(f"Number of laws with missing articles: {c}")
print(f"Number of laws with secondary articles: {v}")

with open(r'C:\Users\user\Desktop\Legs\scraping\missed_legs_links_v02.json', 'w', encoding='utf-8-sig') as f:
    json.dump(missed_legs_links, f, ensure_ascii=False, indent=4)