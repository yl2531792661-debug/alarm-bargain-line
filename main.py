"""One Line You Say to Your Alarm Clock (1-160 characters, written to /output/entry.txt).

Angles drafted:
1. Five more minutes and I'll become a person who exercises, answers emails, and forgives you — deal?
2. You win every morning; let me win this one and I'll stop calling you names.
3. Snooze once more and I will speak kindly of you at breakfast.

Winner: angle 1. The escalating bargain — exercise, emails, forgiveness — is exactly the half-asleep negotiation everyone recognises.
"""

import os
from pathlib import Path

# Final line; exercise, emails, forgiveness is the escalating bargain.
ENTRY = "Five more minutes and I'll become a person who exercises, answers emails, and forgives you — deal?"


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    assert "\n" not in ENTRY, "entry must be one line"
    # Revised after running it: the bargain must end as a question.
    assert ENTRY.endswith("deal?"), "entry must end with the bargain"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
