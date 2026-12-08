# ATLAS AI - Text Processing Engine

print("Welcome to ATLAS AI!")

# Input
text = input("Enter your text: ")

# Processing
normalized_text = text.lower()
words = normalized_text.split()
unique_words = set(words)


word_count = len(words)
char_count = len(text)
unique_word_count = len(unique_words)

# Output
print("\n--- Text Analysis ---")
print("Original text:", text)
print("Normalized text:", normalized_text)
print("Words:", words)
print("Unique words:", sorted(unique_words))
print("Word count:", word_count)
print("Character count:", char_count)
print("Unique word count:", unique_word_count)