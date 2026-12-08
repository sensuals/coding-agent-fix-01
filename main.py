"""Write one system prompt line that fixes a coding agent failure.

The line attacks the unverified fix: an agent claiming a repair
works without ever showing the failure, quietly moving the test
goalposts, breaking a neighbouring test, or trusting proof from
before its last edit. It orders red first, the exact same check
rerun after the last edit with its assertions untouched, affected
tests green, and both outputs on the record. A run that collected
no tests is a failure, not a pass. When any branch of that loop
cannot be completed, the agent must say so in a fixed format
instead of staying silent. The sentence is written to
/output/entry.txt for the judge.
"""

import os

ENTRY = (
    "Show the failing test/command pre-edit, rerun that exact "
    "check after your last edit, assertions untouched, affected "
    "tests green, show both outputs; 0 run=fail; failing that, "
    "say 'unverified: <check>'."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
