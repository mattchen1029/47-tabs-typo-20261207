"""47 Tabs, One Typo — make.fun entry.

Writes one line to /output/entry.txt: the funniest reason an AI agent
can give for opening 47 browser tabs to fix a single typo.
"""

import os

LINE = "I opened 47 tabs because the first 46 all agreed with the typo."

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 200
# characters, not only white space. Check it here so a bad line fails
# loudly at build time instead of silently scoring 0.
MAX_CHARS = 200


def validate(line: str) -> str:
    text = line.strip()
    if not text:
        raise ValueError("entry is empty or only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 200-char gate")
    return text


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    text = validate(LINE)
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
