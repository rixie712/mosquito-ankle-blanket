import os

LINE = "One mosquito found the single ankle outside my blanket and booked it as a buffet with valet parking."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
