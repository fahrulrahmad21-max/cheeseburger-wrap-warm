LINE = "Toast a soft bun; sear a thin salted beef patty, melt American cheese on it, add pickles, diced onion, ketchup and mustard, wrap warm."

import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
