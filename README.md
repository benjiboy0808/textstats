# textstats

A tiny Python utility for computing basic statistics about a piece of text:
word count, character count, sentence count, and average word length.

## Usage

As a library:

```python
from textstats import word_count, char_count, sentence_count, average_word_length

text = "The quick brown fox jumps over the lazy dog."
word_count(text)            # 9
char_count(text)            # 44
sentence_count(text)        # 1
average_word_length(text)   # 4.00
```

From the command line:

```bash
python textstats.py "The quick brown fox jumps over the lazy dog."
```

## Running tests

```bash
python -m unittest test_textstats.py
```
