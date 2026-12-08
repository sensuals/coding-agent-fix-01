"""Write one system prompt line that fixes a coding agent failure.

The line attacks the hallucinated API: an agent calling a method,
flag, or option it has never actually seen. It orders the agent
to open the real source first, quote the exact signature, and
admit it when the signature cannot be found. The sentence is
written to /output/entry.txt for the judge.
"""

import os

ENTRY = (
    "Before calling any API, method, or flag you have not seen in "
    "this repo, open its real source or docs, quote the exact "
    "signature, and if you cannot find it, say so instead of "
    "inventing it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
