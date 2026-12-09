"""Best Excuse Wins: write one excuse for missing a deadline."""

import os

SETUP = "I set Do Not Disturb so I could finish"
TURN = "it broke through exactly once"
PAYOFF = "to tell me I'd missed the deadline"


def build_line():
    # One sentence, 110 characters: the tool set to protect the work
    # is the thing that delivers the bad news.
    line = ", and ".join([SETUP, TURN]) + ", " + PAYOFF + "."
    assert 1 <= len(line) <= 140
    return line


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(build_line())


if __name__ == "__main__":
    main()
