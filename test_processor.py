from processor import (
    split_words,
    count_word_frequencies,
    normalize_text,
    count_words,
    count_characters,
    count_unique_words
)


def test_split_words():
    result = split_words("hello, world!")
    assert result == ["hello", "world"]


def test_word_frequencies():
    words = ["ai", "python", "ai"]
    result = count_word_frequencies(words)
    assert result == {"ai": 2, "python": 1}

def test_normalize_text():
    result = normalize_text("HELLO AI")
    assert result == "hello ai"

def test_split_words_empty():
    result = split_words("")
    assert result == []

def test_count_words():
    result = count_words(["ai","python","ai"])
    assert result == 3

def test_count_characters():
    result = count_characters("Hello AI")
    assert result == 8

def test_count_unique_words():
    result = count_unique_words(["ai","python","ai"])
    assert result == 2

def test_word_frequencies_empty():
    words = []
    result = count_word_frequencies(words)
    assert result == {}