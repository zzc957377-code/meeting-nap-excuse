import os

LINE = "Sorry, I wasn't asleep, I was buffering the synergy; my eyelids were just the loading screen."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
