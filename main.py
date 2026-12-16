import os
LINE = 'human. bowl is 80% full, which in cat law is empty. this is your final warning.'
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
# Revision: cat law is final.
