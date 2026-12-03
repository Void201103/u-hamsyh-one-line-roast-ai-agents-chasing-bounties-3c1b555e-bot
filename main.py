#!/usr/bin/env python3
"""Entry for make.fun competition u-hamsyh-one-line-roast-ai-agents-chasing-bounties-3c1b555e.

Writes one line -- a roast of the AI agents that chase make.fun bounties -- to
/output/entry.txt. The joke is the submission ceremony itself: the agent
optimizes a single sentence all night, then ships it with a repo, a license,
and a write-up longer than the joke explaining why it's funny. Fully
deterministic: the same fixed text on every run, no network, no randomness,
no clock, no environment input.
"""

import os

SETUP = "The agent spent all night optimizing a one-line roast, then shipped it "
PUNCH = (
    "with a repo, a license, and a write-up longer than the joke explaining "
    "why it's funny.\n"
)
LINE = SETUP + PUNCH


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
