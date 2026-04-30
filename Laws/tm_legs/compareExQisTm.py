import json
from collections import Counter

# ===============================
# LOAD FILES
# ===============================
with open(r"C:\Users\user\Desktop\Legs\Laws\tm_legs\qis_tm\Mod_V01.json", "r", encoding="utf-8-sig") as f:
    qis_tm = json.load(f)

with open(r"C:\Users\user\Desktop\Legs\Laws\tm_legs\ex_tmLegs\V09_grouped_output.json", "r", encoding="utf-8-sig") as f:
    ex_tm = json.load(f)

print("Number of Ex =", len(ex_tm))
print("Number of Qis =", len(qis_tm))


# ===============================
# EXTRACT BASE NAMES
# ===============================
qis_base = []

for law in qis_tm:
    leg_name = law["law_info"]["title"]
    qis_base.append(leg_name.strip())


ex_base = []

for law in ex_tm:
    leg_name = law["base_leg"]
    ex_base.append(leg_name.strip())

##### get on duplicated Base For TM 
# # print(len(qis_base), len(set(qis_base))) 
# # print(Counter(qis_base).most_common(1))
# ===============================
# DIFFERENCES
# ===============================
FoundOnlyQis = sorted(list(set(qis_base) - set(ex_base)))
FoundOnlyEx = sorted(list(set(ex_base) - set(qis_base)))


# ===============================
# SAVE TO JSON
# ===============================
result = {
    "FoundOnlyQis": FoundOnlyQis,
    "FoundOnlyEx": FoundOnlyEx
}

output_path = r"C:\Users\user\Desktop\Legs\Laws\tm_legs\compare_result_v04.json"
with open(output_path, "w", encoding="utf-8-sig") as f:
    json.dump(result, f, ensure_ascii=False, indent=2)


# ===============================
# REPORT
# ===============================
print("=" * 50)
print("Saved Successfully")
print("FoundOnlyQis:", len(FoundOnlyQis))
print("FoundOnlyEx :", len(FoundOnlyEx))
print(output_path)