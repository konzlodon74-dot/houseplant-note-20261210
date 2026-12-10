import os

LINE = (
    "Thank you for the sunny windowsill; I counted your footsteps past me "
    "for nineteen dry days, and learned how a leaf can fall without a sound."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
