"""Call the Bitcoin number — writes the entry to /output/entry.txt.

One definite Bitcoin price call for 00:00 UTC on 8 December 2026, plus one
sentence of reasoning. No data feed, no trading — just the claim and the
reason behind it.
"""

import os

ENTRY_TEXT = (
    "$45,200 at 00:00 UTC on 8 December 2026. Buyers defend the $40,842 "
    "double bottom after the 15% flush, and weekend short-covering lifts "
    "Bitcoin back toward the 4 December close of $45,500 as forced selling "
    "exhausts and leverage resets."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
