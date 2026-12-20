"""One-line out-of-office auto-reply entry (final-round polish).

Variants drafted fresh in this session, and why two were rejected:
1. CHOSEN: "I'm out until Monday, so I've promoted our goldfish, Chairman
   Bubbles, to Acting Director: his silence on your request is a binding
   no, and tapping his tank counts as escalating to HR."
   A named stand-in granted absurd formal authority, with two concrete
   consequences (silence = binding refusal; tank-tapping = HR escalation).
   Instant visual, reads exactly like a real away message, tightest twist.
2. REJECTED: "Out of office until Friday: Brenda from Accounts now holds my
   signing authority, my parking spot, and legal custody of the good
   stapler -- all appeals will be heard never."
   Funny list, but a coworker running things was the weaker mechanism in an
   earlier round and the stapler custody is a slower, second-read laugh.
3. REJECTED: "I'm away this week; my desk plant Kevin has been sworn in as
   Deputy Manager, so CC him on everything and know that if he wilts,
   that's your performance review."
   The plant-deputy angle is well-worn and the wilting payoff lands softer
   than a binding refusal from a goldfish director.
"""

import os

LINE = (
    "I'm out until Monday, so I've promoted our goldfish, Chairman Bubbles, "
    "to Acting Director: his silence on your request is a binding no, and "
    "tapping his tank counts as escalating to HR."
)


def check(line):
    """Mirror the gate: one UTF-8 line, 1 to 200 characters, not blank."""
    assert "\n" not in line and line.strip(), "entry must be one non-blank line"
    assert 1 <= len(line) <= 200, f"entry is {len(line)} characters, cap is 200"
    return line


def main():
    line = check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
