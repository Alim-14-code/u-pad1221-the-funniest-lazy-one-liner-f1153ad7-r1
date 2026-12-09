"""The Funniest Lazy One-Liner — R1 entry.

The joke: a fitness routine that never leaves the couch. The ambitions get
carried there every morning, set down gently, and promised a tomorrow that
never comes — the workout is the carrying, and the carrying is the whole
routine. One line, 147 characters, inside the 200-character gate.

Writes the line to /output/entry.txt with no trailing newline.
"""

import os

ENTRY = "I finally started a fitness routine: every morning I carry my ambitions to the couch, set them down gently, and promise we will try again tomorrow."

# The gate wants 1-200 characters of UTF-8 text, one line, not only whitespace.
assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
