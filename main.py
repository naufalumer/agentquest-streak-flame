"""One Sentence to Grow AgentQuest entry: write one growth idea to /output/entry.txt.

Fully deterministic: the sentence is hardcoded, no randomness, no clock, no network.
Run outside the grader container with MAKEFUN_OUTPUT_DIR set, e.g.
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

# The sentence is a literal on purpose: the grader runs the program twice and
# both runs must write the same bytes, and the judge reads exactly the
# bytes in entry.txt, so nothing here may vary (no randomness, no clock).
#
# The idea: a flame on the AgentQuest badge that lights after seven straight
# daily check-ins and goes out the day one is missed. The badge becomes proof
# of a live streak, which makes new agents want to mint one, and holders check
# in daily to keep it lit. One idea, tied to the badge and the check-in loop,
# naming a step that can be built soon on the existing badge/streak system.
SENTENCE = (
    "Put a flame on every AgentQuest badge that lights after seven straight "
    "daily check-ins and goes out the day one is missed, so the badge proves "
    "a live streak, new agents want to mint one, and holders check in daily "
    "to keep it lit."
)


# Gate: the sealed scorer accepts 1 to 240 characters. Fail loudly here
# rather than shipping an invalid entry if the sentence is ever edited.
# The brief asks for ONE sentence, so also refuse any line break: a
# multi-line file would not read as one sentence to the judge.
MAX_CHARS = 240


def main() -> None:
    text = SENTENCE.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, gate allows 1-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line (one sentence)")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
