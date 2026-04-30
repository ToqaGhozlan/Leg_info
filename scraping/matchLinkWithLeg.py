import json

with open(r"Laws\Articles\All\All\V03_Laws_AddMissedLegNum.json", 'r', encoding='utf-8-sig') as f:
    data = json.load(f)

with open(r"Laws\Links\All\All_Laws_Links.json", 'r', encoding='utf-8-sig') as f:
    laws_links = json.load(f)

legPerLink = {}
for leg in laws_links:
    title = leg['title']
    link = leg['link']
    article_count = leg["article_count"]  
    key = (title, article_count)   
    if key in legPerLink:
        legPerLink[key].append(link)
    else:
        legPerLink[key] = [link]

for key in legPerLink:
    if len(legPerLink[key]) == 1:
        legPerLink[key] = legPerLink[key][0]

for leg in data:
    leg_name = leg['Leg_Name']
    article_count = len(leg['Articles'])
    
    key = (leg_name, str(article_count))  
    leg['link'] = legPerLink.get(key, None)
    if leg_name == "قانون رقم 22 لسنة 1997 (قانون الشركات لسنة 1997) وتعديلاته": 
        print(article_count )

with open(r"Laws\Articles\All\All\V03_Laws_with_Links.json", 'w', encoding='utf-8-sig') as f:
    json.dump(data, f, ensure_ascii=False, indent=4)