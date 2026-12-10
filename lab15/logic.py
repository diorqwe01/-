import re
from collections import Counter


def count_words(text):
    """Подсчитывает количество слов."""
    words = re.findall(r'\b\w+\b', text.lower())
    return len(words)


def count_characters(text):
    """Подсчитывает количество символов без пробелов."""
    return len(re.sub(r'\s', '', text))


def word_frequency(text):
    """Подсчитывает частоту каждого слова."""
    words = re.findall(r'\b\w+\b', text.lower())
    return dict(Counter(words))


def analyze_text(text):
    """Выполняет полный анализ текста."""

    if not isinstance(text, str):
        raise TypeError("Необходимо ввести текст.")

    if not text.strip():
        raise ValueError("Текст не должен быть пустым.")

    return {
        "words": count_words(text),
        "characters": count_characters(text),
        "frequency": word_frequency(text)
    }
