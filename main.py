"""R1 entry for "The Funniest Lazy One-Liner".

The joke's twist: the "fitness routine" is real effort spent on the wrong
thing — the ambitions themselves get carried to the couch every morning,
set down gently, and promised a tomorrow that never comes. The workout
happens; it just never leaves the couch.
"""

import os

ENTRY = "I finally started a fitness routine: every morning I carry my ambitions to the couch, set them down gently, and promise we will try again tomorrow."

# Gate: one line, 1-200 characters, UTF-8.
assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
assert "\n" not in ENTRY, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
