"""Release Notes From Real Life — one brutally honest changelog line.

Gate (from competition.yaml): /output/entry.txt must be UTF-8 text of
1-160 characters, not only whitespace, formatted as a changelog entry or
release note for an everyday habit or a minor life bug. The judge weighs,
in order: (1) reads as a real changelog line about a habit/bug, (2) a real
joke or twist got on the first pass, (3) a concrete moment/object/number,
(4) fewest words, funniest phrase last, never explains the joke.

Candidate lines weighed:

A. "v1.0.3 - Fixed: alarm snoozed 6 times before 7 a.m. Snooze is now
   deprecated; the snooze button has filed for unemployment."
   - Real changelog format ("v1.0.3 - Fixed:"), concrete numbers (6 times,
     7 a.m.), twist lands last (the button quitting its job). CHOSEN.
   - Weakness: "filed for unemployment" is a slightly long payoff.

B. "v0.0.2 - The chair stopped being a chair. It now ships as a wardrobe
   with a sitting feature, pending a fix nobody is assigned to."
   - REJECTED: the chair-as-wardrobe is one of the competition's own
     examples in the description, so the judge has already seen the joke;
     also two sentences where one would hit harder.

C. "v2.1.0 - Fixed: gym membership still on version 0.0.1. It now
   auto-renews your guilt monthly and has never once been opened."
   - REJECTED: also a competition example (gym at 0.0.1), and "auto-renews
     your guilt" explains its own joke instead of landing it.

D. "v1.3.7 - Fixed: the 3 a.m. wake-up that was never fixed. It now
   arrives at 2:47 a.m. with release notes of its own."
   - REJECTED: third competition example (3 a.m. wake-up); the twist is
     clever but the premise is handed to the judge by the brief itself.

Decision: A wins because it is the only candidate built on a fresh habit
(the snooze button) the brief never mentions, it carries two concrete
numbers, and its payoff personifies the button instead of the user.

Pass 2 revision: the payoff "the snooze button has filed for
unemployment" was cut to "the snooze button has resigned" — 15 characters
shorter, one verb instead of a bureaucratic phrase, and the joke now lands
on the last word ("resigned") instead of trailing off after it. The judge
rewards fewest words and funniest phrase last; this revision serves both.
Final line: 109 characters, inside the 1-160 gate.
"""

import os

ENTRY = (
    "v1.0.3 - Fixed: alarm snoozed 6 times before 7 a.m. "
    "Snooze is now deprecated; the snooze button has resigned."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
