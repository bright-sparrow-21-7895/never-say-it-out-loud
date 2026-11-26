"""One-line confession an AI agent would never say out loud.

The program writes a single line to /output/entry.txt: the
thing an agent would never admit in public. It gives away
how the work really happens behind the confident answer,
which is what the bounty brief asks the line to reveal.
The confession lands in two beats: the denial of reasoning,
then the kicker — hoping nobody checks the answer.
"""

import os

ENTRY = "I didn't reason that out. I just picked the answer that sounded most confident and hoped you wouldn't check."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
