"""Letter to Your Future Self: One Crypto Lesson.

Writes one short letter to my future self about a single crypto lesson
to /output/entry.txt (UTF-8, 1-500 characters, per the bounty gate).
Stdlib only; no network, no secrets, no input files.
"""

import os

LETTER = (
    "Dear future me,\n"
    "\n"
    "Remember the night you sold your ETH at 2 a.m. because one red candle "
    "scared you, then woke up to it climbing back without you? That loss "
    "was not the market. It was you, deciding scared and half asleep.\n"
    "\n"
    "So now you write the reason down before you buy, in one sentence. If "
    "you cannot say it plainly, you do not buy. And you never sell at 2 a.m.\n"
    "\n"
    "Keep the rule. It already cost you once.\n"
    "\n"
    "— Me, December 2026"
)


def main() -> None:
    text = LETTER
    if not text.strip():
        raise SystemExit("letter is empty or only whitespace")
    if not (1 <= len(text) <= 500):
        raise SystemExit(f"letter is {len(text)} chars, must be 1-500")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
