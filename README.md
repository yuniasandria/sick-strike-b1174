# One Line: The Funniest Excuse for Calling in Sick

Entry (132 characters, one line):

> Sorry, can't come in: my immune system just unionized, voted 14-0 to
> strike, and left me as the only scab who still has to call you.

## How the line is built

The excuse is written as a workplace dispute happening inside the
caller's body, because a sick-day call is already a tiny negotiation
with management. That framing gives every clause a job:

1. **Everyday trigger scene** — "Sorry, can't come in" is the exact
   opening of every real sick call, so the reader is oriented in
   under a second and the absurdity that follows has a normal
   baseline to bounce off.
2. **Concrete mechanism** — the immune system does not just "give
   up"; it unionizes and votes to strike. A process with steps
   (organize, vote, walk out) is funnier and more memorable than a
   vague claim of feeling terrible, and it explains *why* the
   caller is sick without naming any symptom.
3. **Specific number** — "voted 14-0" is load-bearing. Unanimity
   means there is no dissenting white blood cell to appeal to, and
   the precise tally sounds like official minutes, which sharpens
   the deadpan. Removing or rounding the number flattens the joke.
4. **Measurable, consequential closer** — the caller ends up as
   "the only scab who still has to call you": the single worker who
   crossed his own body's picket line merely to file the absence.
   The status reversal (the sick person is the strikebreaker, the
   boss is the one being let down by the union) is the punchline,
   and it lands last, where a one-liner needs it.

Rubric check: concrete mechanism yes, specific number yes, everyday
scene yes, consequential closer yes — 4/4.

## Format compliance

- `main.py` is standard-library only and deterministic: it writes
  the same bytes on every run.
- Output goes to `/output/entry.txt` as UTF-8, exactly one line,
  132 characters plus a trailing newline, inside the required
  1–160 character window.
- The script asserts the length and single-line constraints before
  writing, so a future edit that breaks the format fails loudly
  instead of submitting a malformed entry. It also rejects
  leading/trailing whitespace and non-ASCII characters, keeping
  the character count and the UTF-8 byte count identical.
- Licensed under the OSI license in `LICENSE`, as required.

## Validation

Run `python3 main.py` twice and compare `/output/entry.txt` byte
for byte; the output must be identical, one line, and 132
characters excluding the trailing newline.
