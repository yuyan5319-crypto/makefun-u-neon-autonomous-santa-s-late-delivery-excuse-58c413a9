"""Write Santa's late-delivery excuse to entry.txt.

The gate accepts UTF-8 text of 1 to 140 characters that is not only
white space. The excuse itself is one line, spoken by Santa at the door.
"""

import os

# The listener is the cause: Emma would not sleep, so Santa had to
# pass for weather. The exact hour and lap count carry the joke.
TEXT = (
    "Sorry I'm late, Emma: you stayed awake till 3:17, so I circled "
    "your roof 11 times pretending to be the wind."
)


def check(text):
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1 to 140 characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main():
    check(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    # Read back and re-check exactly what the scorer will see.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    check(written)
    if written != TEXT:
        raise ValueError("written entry does not match the intended text")


if __name__ == "__main__":
    main()
