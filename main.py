import os

ENTRY = "I only need one more dependency — the one that removes unused dependencies. It removed 312, then flagged itself."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
print(len(ENTRY))
