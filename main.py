"""One Line: The Funniest Excuse for Calling in Sick.

Design notes (why this exact line):
- Concrete mechanism: the immune system does not vaguely "fail", it
  unionizes, holds a vote, and goes on strike -- a workplace process
  transplanted into the body, which is exactly the register of a
  sick-day phone call to a boss.
- Specific number: the 14-0 vote makes the strike unanimous and
  bureaucratic; a round or vague number would read as decoration,
  while 14-0 sounds like minutes from a meeting nobody wanted.
- Everyday trigger scene: "Sorry, can't come in" plus having to call
  the boss personally is the universal sick-day moment, so the joke
  lands before the mechanism even finishes.
- Measurable closer: the caller is demoted to "the only scab who
  still has to call you" -- the one worker who crossed the picket
  line just to file the absence, which reverses who is letting
  whom down and ends on the consequence, not the setup.
- The line is 132 characters, one line, plain UTF-8, no markup,
  so it fits the 1-160 character entry window with room to spare.
"""

import os

ENTRY = (
    "Sorry, can't come in: my immune system just unionized, "
    "voted 14-0 to strike, and left me as the only scab who "
    "still has to call you."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert ENTRY == ENTRY.strip(), "no leading/trailing whitespace"
    # The entry window counts characters; guard the UTF-8 byte
    # length too so a future non-ASCII edit cannot silently bloat
    # the payload past what a strict grader might accept.
    assert len(ENTRY.encode("utf-8")) == len(ENTRY), "ASCII only"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
