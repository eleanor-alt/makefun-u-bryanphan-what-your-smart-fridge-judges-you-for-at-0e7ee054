"""Write the smart fridge's 2 AM group-chat line to /output/entry.txt."""

import os
import re
import sys

LINE = (
    "Opening four at 2 AM and I can confirm: still in your underwear "
    "eating shredded cheese from the bag like the leftovers moved."
)


def validate(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(text)}")
    terminators = re.findall(r"[.!?]", text)
    if len(terminators) != 1 or text[-1] not in ".!?":
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    validate(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} chars to {out_path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
