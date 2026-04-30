import json


with open(r'C:\Users\user\Desktop\Legs\Laws\Articles\All\All\V04_Laws_fillMissedLinks.json', 'r', encoding='utf-8-sig' ) as f:
    data = json.load(f)
c, v =0, 0

missed_legs = []
for leg in data:
    arts = leg['Articles']
    if len(arts) > 1:
        secArt = arts[1] 
        if "يكون للعبارات والالفاظ التالية" in secArt['text']:
           missed_legs.append(leg['link'])
           c += 1
    for art in arts:
        text = art['text']
        if not text:
            missed_legs.append(leg['link'])
            v += 1
            break

print(f"Number of laws with missing articles: {v}")
print(f"Number of laws with secondary articles: {c}")

with open(r'C:\Users\user\Desktop\Legs\scraping\missed_legs_links_v01.json', 'w', encoding='utf-8-sig' ) as f:
    json.dump(missed_legs, f, ensure_ascii=False, indent=4)