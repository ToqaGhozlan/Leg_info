import json

with open(r"C:\Users\user\Desktop\Legs\Laws\tm_legs\ex_tmLegs\laws_v02.json", "r", encoding="utf-8-sig") as f:
    laws_v01 = json.load(f)

with open(r"C:\Users\user\Desktop\Legs\Laws\tm_legs\ex_tmLegs\laws_org_final.json", "r", encoding="utf-8-sig") as f:
    org_laws = json.load(f)

org_laws_names = [leg["Leg_Name"] for leg in org_laws]

new_data = []

for law in laws_v01:
    law_info_obj = law.get("law_info", {})
    law_name = law_info_obj.get("title", "")

    if law_name not in org_laws_names:
        continue

    tm = law.get("timeline_data", [])[:-1]

    law_info = org_laws[org_laws_names.index(law_name)]

    base_law = {
        "law_name": law_info["Leg_Name"],
        "link": law_info["link"],
        "year": law_info["Year"],
        "law_number": law_info["Leg_Number"],
        "Magazine_number": law_info["Magazine_Number"],
        "Magazine_page": law_info["Magazine_Page"],
        "BaseArticles": {
            "full_text_subjects": [
                {
                    "article_num": art["article_number"],
                    "title": art["title"],
                    "content": art["text"]
                }
                for art in law_info["Articles"]
            ]
        }
    }

    modifications = []

    for mod in tm:
        mod_name = mod.get("title", "")

        if mod_name not in org_laws_names:
            continue

        mod_law = org_laws[org_laws_names.index(mod_name)]

        modifications.append({
            "mod_name": mod_name,
            "mod_number": mod_law["Leg_Number"],
            "mod_year": mod_law["Year"],
            "mod_mg_number": mod_law["Magazine_Number"],
            "mod_mg_page": mod_law["Magazine_Page"],
            "mod_Articles": mod.get("full_text_subjects", []),
            "descArticles": [
                {
                    "article_number": art["article_number"],
                    "title": art["title"],
                    "enforcement_date": art["enforcement_date"],
                    "text": art["text"]
                }
                for art in mod_law["Articles"]
            ]
        })

    new_data.append({
        "base_law": base_law,
        "modifications": modifications
    })

# Save new_data to JSON file
output_path = r"C:\Users\user\Desktop\Legs\Laws\tm_legs\output_new_data_v02.json"

with open(output_path, "w", encoding="utf-8-sig") as f:
    json.dump(new_data, f, ensure_ascii=False, indent=4)

print("Saved successfully:", output_path)




import json

# load file
with open(r"C:\Users\user\Desktop\Legs\Laws\tm_legs\output_new_data_v02.json", "r", encoding="utf-8-sig") as f:
    data = json.load(f)

# laws with more than 1 modifications
for item in data:
    modifications = item.get("modifications", [])
    if len(modifications) > 1:
        law_name = item["base_law"]["law_name"]
        print(f"{law_name} --> {len(modifications)} تعديلات")