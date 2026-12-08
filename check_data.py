import json
from collections import Counter

with open("data/jobs.json") as f:
    jobs = json.load(f)

print("Total jobs:", len(jobs))

print("\n--- Distinct experience values ---")
for value, count in sorted(Counter(j["experience"] for j in jobs).items()):
    print(f"{count:4}  {value!r}")

print("\n--- Distinct city values ---")
for value, count in sorted(Counter(j["city"] for j in jobs).items()):
    print(f"{count:4}  {value!r}")

print("\n--- Jobs with missing or odd fields ---")
fields = ["id", "title", "company", "city", "experience", "posted_on", "url"]
for j in jobs:
    missing = [k for k in fields if not j.get(k)]
    if missing:
        print(j.get("id"), "missing:", missing)

print("\n--- posted_on formats that look unusual ---")
for j in jobs:
    d = j.get("posted_on") or ""
    if len(d) != 10 or d[4] != "-" or d[7] != "-":
        print(j.get("id"), repr(d))