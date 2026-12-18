import os

LINE = (
    "Opening my fridge at midnight is getting ID'd by a bouncer who "
    "waves in a 9-day-old curry wearing sunglasses, then looks at me "
    "barefoot in my own kitchen and says neither I nor the fresh salad "
    "is on the list."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
