# ATLAS AI - Text Processing Engine
from processor import (
    normalize_text, 
    split_words,
    count_words,
    count_characters,
    count_unique_words,
    count_word_frequencies
) 

from document import load_document

print("Welcome to ATLAS AI!")

# Input
print("\n1. Enter text manually")
print("2. Analyze a text document")

choice = input("Choose an option: ").strip()

if choice == "1":
    text = input("Enter your text: ")

elif choice == "2":
    file_path = input("Enter file path: ")

    try:
        text = load_document(file_path)

    except FileNotFoundError:
        raise SystemExit("Error: Document not found.")
    except (PermissionError, IsADirectoryError):
        raise SystemExit("Error: Unable to read the specified path.")

else:
    raise SystemExit("Invalid choice.")



# Processing
normalized_text = normalize_text(text)
words = split_words(normalized_text)
unique_words = set(words)


word_count = count_words(words)
char_count = count_characters(text)
unique_word_count = count_unique_words(words)
word_frequency = count_word_frequencies(words)

# Output
print("\n--- Text Analysis ---")
print("Original text:", text)
print("Normalized text:", normalized_text)
print("Words:", words)
print("Unique words:", sorted(unique_words))
print("Word count:", word_count)
print("Character count:", char_count)
print("Unique word count:", unique_word_count)
print("Frequency of each word: ", word_frequency)