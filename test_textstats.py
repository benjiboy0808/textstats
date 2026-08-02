import unittest

from textstats import average_word_length, char_count, sentence_count, word_count


class TextStatsTests(unittest.TestCase):
    def test_word_count(self):
        self.assertEqual(word_count("The quick brown fox"), 4)

    def test_char_count_with_spaces(self):
        self.assertEqual(char_count("a b c"), 5)

    def test_char_count_without_spaces(self):
        self.assertEqual(char_count("a b c", include_spaces=False), 3)

    def test_sentence_count(self):
        self.assertEqual(sentence_count("Hi there! How are you? I'm fine."), 3)

    def test_average_word_length(self):
        self.assertAlmostEqual(average_word_length("cat dog bird"), 3.3333, places=3)

    def test_empty_string(self):
        self.assertEqual(word_count(""), 0)
        self.assertEqual(char_count(""), 0)
        self.assertEqual(sentence_count(""), 0)
        self.assertEqual(average_word_length(""), 0.0)


if __name__ == "__main__":
    unittest.main()
