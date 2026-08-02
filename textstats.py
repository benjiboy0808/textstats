"""Small utilities for basic text statistics."""


def word_count(text: str) -> int:
    """Return the number of whitespace-separated words in text."""
    return len(text.split())


def char_count(text: str, include_spaces: bool = True) -> int:
    """Return the number of characters in text."""
    if include_spaces:
        return len(text)
    return len(text.replace(" ", ""))


def sentence_count(text: str) -> int:
    """Return the number of sentences in text, split on ., ! and ?."""
    import re

    sentences = re.split(r"[.!?]+", text)
    return len([s for s in sentences if s.strip()])


def average_word_length(text: str) -> float:
    """Return the average length of words in text, or 0.0 if there are none."""
    words = text.split()
    if not words:
        return 0.0
    return sum(len(word) for word in words) / len(words)


if __name__ == "__main__":
    import sys

    sample = " ".join(sys.argv[1:]) or "The quick brown fox jumps over the lazy dog."
    print(f"Text: {sample!r}")
    print(f"Words: {word_count(sample)}")
    print(f"Characters (with spaces): {char_count(sample)}")
    print(f"Characters (no spaces): {char_count(sample, include_spaces=False)}")
    print(f"Sentences: {sentence_count(sample)}")
    print(f"Average word length: {average_word_length(sample):.2f}")
