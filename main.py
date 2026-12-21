#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty to /output/entry.txt."""

import os

# Final line, chosen after scoring 28 candidates against the judge
# criteria (see STUDY.md). The earlier "priced for perfection" draft was
# tight but cliched; the moat parallel is fresher and carries the why.
LINE = (
    "Bitcoin will outperform AI stocks over the next year: AI must spend "
    "ever more to defend its moat, while Bitcoin's 21-million moat "
    "defends itself."
)

assert 1 <= len(LINE) <= 180, f"entry must be 1-180 chars, got {len(LINE)}"
assert "AI stocks" in LINE and "Bitcoin" in LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
