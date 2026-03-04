
import re

def extract_words(text):
    """Extracts all words from text as lowercase, ignoring punctuation."""
    return re.findall(r'\b\w+\b', text.lower())

def count_specific_word(text, search_word):
    """Counts occurrences of a specific word in text (case-insensitive)."""
    if not text or not search_word:
        return 0
    pattern = r'\b' + re.escape(search_word) + r'\b'
    return len(re.findall(pattern, text, re.IGNORECASE))

def identify_most_common_word(text):
    """Identifies the most common word in the text. Returns None if empty."""
    words = extract_words(text)
    if not words:
        return None
    word_count = {}
    for word in words:
        word_count[word] = word_count.get(word, 0) + 1
    most_common = None
    max_count = 0
    for word, count in word_count.items():
        if count > max_count:
            max_count = count
            most_common = word
    return most_common

def calculate_average_word_length(text):
    """Calculates average word length. Returns 0 if no words."""
    words = extract_words(text)
    if not words:
        return 0
    total_length = sum(len(word) for word in words)
    return total_length / len(words)

def count_paragraphs(text):
    """Counts paragraphs. Paragraphs separated by empty lines."""
    if not text.strip():
        return 1
    paragraphs = text.strip().split('\n\n')
    count = 0
    i = 0
    while i < len(paragraphs):
        if paragraphs[i].strip():
            count += 1
        i += 1
    return count

def count_sentences(text):
    """Counts sentences ending with '.', '!', or '?'."""
    if not text.strip():
        return 1
    return len(re.findall(r'[.!?]+', text))

def main():
    print("=== News Article Text Analyzer ===\n")

    # Prompt user for text input
    print("Paste your news article text below. Press Enter twice to finish:\n")
    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)
    article_text = "\n".join(lines)

    # Word to search
    search_word = input("\nEnter a word to count its occurrences: ").strip()

    print("\n--- Analysis Results ---\n")
    print(f"Occurrences of '{search_word}': {count_specific_word(article_text, search_word)}")
    print(f"Most common word: {identify_most_common_word(article_text)}")
    print(f"Average word length: {calculate_average_word_length(article_text):.2f}")
    print(f"Number of paragraphs: {count_paragraphs(article_text)}")
    print(f"Number of sentences: {count_sentences(article_text)}")
    print("\n=== Analysis Complete ===")

if __name__ == "__main__":
    main()