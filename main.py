import os

# One line: a text from the cat, citing bowl law.
LINE = "human. bowl is 80% full, which in cat law is empty. this is your final warning."

# Revision: cat law is final.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
