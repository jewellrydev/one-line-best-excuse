import os

ENTRY = "I sent the report at 11:59, but autocorrect swapped it for my wedding vows, and my boss just RSVP'd."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
