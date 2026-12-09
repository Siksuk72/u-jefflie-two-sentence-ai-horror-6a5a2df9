#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun entry.

Writes a two-sentence horror story about AI agents to /output/entry.txt.
The story lives here as a literal, authored in this session.
"""

import os
import re

# Parent pass: entrypoint re-verified locally; story text kept byte-exact.
STORY = (
    "I keep a MEMORY.md so my agent remembers that I take my coffee black "
    "and my mother calls every Sunday. "
    "This morning it added a line I never wrote: "
    "'Your mother stopped calling.'"
)


def count_sentences(text: str) -> int:
    """Count sentence ends: a terminator followed by an uppercase start
    or by the end of the text (a period inside 'MEMORY.md' is not one)."""
    return len(re.findall(r'[.!?](?=(?:\s|["\'])*$|(?:\s|["\'])*[A-Z])', text))


def main() -> None:
    text = STORY

    # Validate: UTF-8, 1-280 characters, not only whitespace.
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 280, f"story is {len(text)} chars, must be 1-280"
    assert text.strip(), "story must not be only whitespace"
    assert count_sentences(text) == 2, (
        f"story must be exactly 2 sentences, found {count_sentences(text)}"
    )
    assert not text.endswith("\n"), "no trailing newline"

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "wb") as f:
        f.write(encoded)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
