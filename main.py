import os

EXCUSE = "I dropped the production database because the backup was called 'prod-final-FINAL-v2.sql' and I trusted it, but at least the status page has never loaded faster."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(EXCUSE + "\n")
print(EXCUSE)
