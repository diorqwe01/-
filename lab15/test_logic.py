import unittest

from logic import (
    count_words,
    count_characters,
    word_frequency,
    analyze_text
)


class TestTextAnalyzer(unittest.TestCase):

    # Тест 1. Проверка количества слов
    def test_count_words(self):
        self.assertEqual(
            count_words("Привет мир Python"), 3
        )

    # Тест 2. Проверка количества символов
    def test_count_characters(self):
        self.assertEqual(
            count_characters("Привет мир"), 9
        )

    # Тест 3. Проверка частоты слов
    def test_word_frequency(self):
        result = word_frequency("Привет мир привет")

        self.assertEqual(result["привет"], 2)
        self.assertEqual(result["мир"], 1)

    # Тест 4. Проверка пустого текста
    def test_empty_text(self):
        with self.assertRaises(ValueError):
            analyze_text("")

    # Тест 5. Проверка текста из пробелов
    def test_spaces_only(self):
        with self.assertRaises(ValueError):
            analyze_text("   ")

    # Тест 6. Проверка некорректного типа данных
    def test_invalid_type(self):
        with self.assertRaises(TypeError):
            analyze_text(123)

    # Тест 7. Проверка одного слова
    def test_one_word(self):
        result = analyze_text("Python")

        self.assertEqual(result["words"], 1)
        self.assertEqual(result["characters"], 6)


if __name__ == "__main__":
    unittest.main()
