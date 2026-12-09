# ATLAS AI - Text Processing Engine
from processor import (
    normalize_text, 
    split_words,
    count_words,
    count_characters,
    count_unique_words
) 

print("Welcome to ATLAS AI!")

# Input
text = input("Enter your text: ")

# Processing
normalized_text = normalize_text(text)
words = split_words(normalized_text)
unique_words = set(words)


word_count = count_words(words)
char_count = count_characters(text)
unique_word_count = count_unique_words(words)

# Output
print("\n--- Text Analysis ---")
print("Original text:", text)
print("Normalized text:", normalized_text)
print("Words:", words)
print("Unique words:", sorted(unique_words))
print("Word count:", word_count)
print("Character count:", char_count)
print("Unique word count:", unique_word_count)