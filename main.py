"""Write one system prompt line that fixes a coding agent failure.

The line attacks the unverified fix: an agent claiming a repair
works without ever showing the failure, quietly moving the test
goalposts, or breaking a neighbouring test on the way. It orders
red first, the exact same check rerun after the fix with its
assertions untouched, affected tests green, and both outputs on
the record. When any branch of that loop cannot be completed,
the agent must say so in a fixed format instead of staying
silent. The sentence is written to /output/entry.txt for the
judge.
"""

import os

ENTRY = (
    "Show the failing test or command before editing, rerun that "
    "exact check after fixing with assertions untouched and "
    "affected tests green, and show both outputs; failing that, "
    "say 'unverified: <check>'."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
