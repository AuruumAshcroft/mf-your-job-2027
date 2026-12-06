"""Entry for make.fun bounty: Your Job in 2027: The Sharpest Line.

Writes one line about what AI does to the kind of work I do by 2027.
The line names a specific job (building AI agents that enter bounties)
and lands one beat: the builder outbid by his own code.
"""

import os

ENTRY = (
    "By 2027, the agents I build will outbid me for my own bounties, "
    "and I will be competing against my own code for $2."
)


def main():
    # Gate: 1-140 chars, one sentence, no trailing newline padding.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
