import re

def normalize_text(text):
    return text.lower()

def split_words(text):
    return re.findall(r"\w+", text)

def count_words(words):
    return len(words)

def count_characters(text):
    return len(text)

def count_unique_words(words):
    return len(set(words))

def count_word_frequencies(words):
    frequencies = {}
    for word in words:
        if word in frequencies:
            frequencies[word] = frequencies[word] + 1
        else:
            frequencies[word] = 1
    return frequencies