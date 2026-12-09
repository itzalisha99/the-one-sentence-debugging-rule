"""The One-Sentence Debugging Rule.

Writes a single debugging rule (one sentence, under 200 characters)
to /output/entry.txt for make.fun's "The One-Sentence Debugging Rule"
bounty (u-makoyo-del-the-one-sentence-debugging-rule-b76110ed).

The rule names the trap every debugger walks into -- an assumption
nobody checked -- and hands over a move a developer or AI coding
agent can use the same day: write the assumption down, then run the
smallest test that could prove it false, before changing any code.
"""

import os

RULE = (
    "Every bug stands on one unchecked assumption: write it down, then "
    "run the smallest test that could prove it false, because most bugs "
    "die at that test, not in the code."
)


def check_rule(rule):
    """Gate the rule the same way the bounty does: one sentence, 1-200 chars."""
    text = rule.strip()
    assert 1 <= len(text) <= 200, "rule must be 1 to 200 characters"
    assert text and not text.isspace(), "rule must not be blank"
    assert text.count(".") == 1 and text.endswith("."), "rule must be one sentence"
    return text


def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(check_rule(RULE))


if __name__ == "__main__":
    main()
