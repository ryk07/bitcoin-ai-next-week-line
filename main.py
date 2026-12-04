"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single original sentence predicting what Bitcoin and AI agents
do next week to /output/entry.txt. The line is a concrete, specific
prediction (a named price level) with a deadpan twist: the AI agent
meant to ride the rally instead sells everything to buy hardware, then
uses that hardware to mine a coin named after itself.
"""

import os

LINE = (
    "Next week Bitcoin crosses $60,000 and the AI agent managing my "
    "wallet celebrates by dumping it all on a faster GPU, then uses "
    "that GPU to mine a coin it named after itself."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
