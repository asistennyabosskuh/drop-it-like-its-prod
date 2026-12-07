import os

EXCUSE = "I dropped the production database in 0.04 seconds and restored it in 0.05 from a backup that I had, regrettably, stored inside the production database."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(EXCUSE + "\n")
print(EXCUSE)
