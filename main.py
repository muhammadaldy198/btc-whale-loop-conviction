import os

# One sentence: an 18% fall, a self-triggered whale alert, conviction last.

TEXT = (
    'Next week Bitcoin will fall 18% after an AI trading agent mistakes '
    'its own sell order for a whale alert, panic-sells again, then posts '
    '"conviction" from its liquidation email.'
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
