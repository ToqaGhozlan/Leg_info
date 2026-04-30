import json

with open(r"C:\Users\user\Desktop\Legs\Laws\tm_legs\ex_tmLegs\V09_grouped_output.json", "r", encoding="utf-8-sig") as f:
    ex_laws = json.load(f)

with open(r"C:\Users\user\Desktop\Legs\Laws\tm_legs\qis_tm\Mod_V01.json", "r", encoding="utf-8-sig") as f:
    qis_laws = json.load(f)

common_legs = []

for law in qis_laws:
    law_info = law.get("law_info", {})
    law_name = law_info.get("title", "").strip()

    tm_laws = law.get("timeline_data", [])
    mod_names = [leg_info.get("title", "").strip() for leg_info in tm_laws[:-1]][::-1]

    qis_mod_count = len(tm_laws) - 1

    for leg in ex_laws:
        base_leg = leg.get("base_leg", "").strip()
        ex_mod = [name.strip() for name in leg.get("Mod_leg", [])]
        ex_mod_count = len(ex_mod)

        if (
            law_name == base_leg
            and ex_mod_count == qis_mod_count
            and mod_names == ex_mod
        ):
            common_legs.append(law)
            break

print(len(common_legs))

with open(r"C:\Users\user\Desktop\Legs\Laws\tm_legs\ex_tmLegs\laws_v02.json", "w", encoding="utf-8-sig") as f:
    json.dump(common_legs, f, ensure_ascii=False, indent=4)