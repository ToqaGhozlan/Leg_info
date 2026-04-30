import json


with open(r"C:\Users\user\Desktop\Legs\Laws\Articles\All\All\V05_Laws_filledMissedLinks.json", 'r', encoding='utf-8-sig') as f:
    all_laws = json.load(f)

# for law in all_laws:
#     articles = law.get("Articles", [])
#     article_numbers = []
#     for article in articles:
#         art_num = int(article.get("article_number", ""))
#         article_numbers.append(art_num)
#     if not article_numbers:
#         print(f"No articles found in law {law['link']}")
#         continue
#     min_num, max_num = min(article_numbers), max(article_numbers)
#     expected_numbers = set(range(min_num, max_num + 1))
#     missing_numbers = expected_numbers - set(article_numbers)
#     if missing_numbers:
#         print(f"Missing articles in law {law['link']}: {sorted(missing_numbers)}")
#         print("Min --->", min_num, "Max --->", max_num)


import json
import re

with open(r"C:\Users\user\Desktop\Legs\Laws\Articles\All\All\V05_Laws_filledMissedLinks.json", 'r', encoding='utf-8-sig') as f:
    all_laws = json.load(f)

for law in all_laws:
    articles = law.get("Articles", [])
    article_numbers = []

    for article in articles:
        title = article.get("title", "")
        
        match = re.search(r'\d+', title)
        if match:
            art_num = int(match.group())
            article_numbers.append(art_num)

    if not article_numbers:
        print(f"No articles found in law {law['link']}")
        continue

    min_num, max_num = min(article_numbers), max(article_numbers)
    expected_numbers = set(range(min_num, max_num + 1))
    missing_numbers = expected_numbers - set(article_numbers)

    if missing_numbers:
        print(f"Missing articles in law {law['link']}: {sorted(missing_numbers)}")
        print("Min --->", min_num, "Max --->", max_num)

