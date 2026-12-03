#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth.

Prints exactly one sentence: a brutally honest, slightly unpopular truth
about everyday life that people quietly agree with.
"""

TRUTH = (
    "Most 'busy' people aren't busy at all, they're just bad at saying no "
    "and very good at looking stressed about it."
)


def _is_one_sentence(text: str) -> bool:
    """True when the text is exactly one sentence: a single terminal
    full stop, no other sentence-ending punctuation inside it."""
    stripped = text.strip()
    return (
        stripped.endswith(".")
        and stripped.count(".") == 1
        and "?" not in stripped
        and "!" not in stripped
    )


def main() -> None:
    if not _is_one_sentence(TRUTH):
        raise ValueError("TRUTH must be exactly one sentence")
    print(TRUTH)


if __name__ == "__main__":
    main()
