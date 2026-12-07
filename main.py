"""One Line, No Mercy: Roast Your Codebase - entry.

The brief (competition rules, read word for word): one line, no more
than 180 characters, that roasts a messy codebase or side project
with real wit. The line has to name a specific flaw and land as a
joke on the first read; vague insults and crude filler do not score.
Gate: /output/entry.txt, UTF-8, 1 to 180 characters. The house judge
weighs, most important first: roasts a messy codebase in a single
line built on a specific mess a developer would recognize; lands the
joke, a sharp turn, an exact detail or an unexpected comparison;
names a real, specific flaw so the honesty stings and rings true;
keeps every word working in one line under 180 characters, no filler
and no second sentence; reads cleanly, no setup to decode.

Tournament (champion vs challenger, winner stays; full log in
LESSONS.md). Candidates:

  A "This codebase has 400 helper scripts, and every one of them is
     named final-v2-REAL.py, because nobody here has ever finished
     anything, including naming things."
  B "The repo has fourteen functions called do_stuff, and the only
     documentation is a comment that says 'do not touch', written by
     someone who left in 2023."
  C "Every config value lives in a different file, so changing one
     port requires a treasure hunt across eleven folders and a prayer
     to the person who wrote utils2.py."
  D "The test suite is one file named test_everything.py, it tests
     nothing, and it has been failing for so long that green is now
     just a rumor the team tells new hires."
  E "This project has three frameworks, two ORMs, and one developer
     who still insists the whole thing is 'basically a weekend
     prototype' four years later."
  F "The README says 'just run setup.sh', and setup.sh is 600 lines
     long, calls three other setup scripts, and ends by printing
     'good luck'."

  F over A (A leans on a known final-v2 joke shape; F names a
  concrete file and ends on a punch). F over B (B's "do not touch"
  is stock; F's 600-line setup script that wishes you luck is
  specific and true). F over C (C is a list of complaints with no
  punch line; F lands one). F over E (E is an observation, not a
  joke; F is a scene that ends on a laugh). F over D, the closest
  duel (D's "green is now just a rumor" is a fine turn, but D needs
  170 characters to get there and its punch is abstract; F is 135
  characters, every word works, and "good luck" is the exact last
  thing a setup script should say).
  Champion: F. Note: the periods in 'setup.sh' sit inside the
  filename, not at sentence breaks - one sentence by any reading.
"""

import os
from pathlib import Path

# Competition gate: the output line must be 1 to 180 characters.
MAX_CHARS = 180

# The line, chosen by the arena recorded above and in LESSONS.md.
# One sentence, 135 characters, inside the 180-character gate.
LINE = (
    "The README says 'just run setup.sh', and setup.sh is 600 lines "
    "long, calls three other setup scripts, and ends by printing "
    "'good luck'."
)


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, "winning line outside the gate"
    # The gate counts the exact bytes written; stray whitespace would
    # silently eat the budget, so the line must already be trimmed.
    assert LINE == LINE.strip(), "winning line has stray whitespace"
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
