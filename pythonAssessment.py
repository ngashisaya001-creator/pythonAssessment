import re

# I'm reading the article from a text file here
# make sure the file is in the same folder as this script
with open("article.txt", "r") as f:
    article = f.read()


# this function just counts how many times a word shows up in the text
# it ignores upper or lowercase differences so "The" and "the" both count
def count_specific_word(text, word):
    if not text or not word:
        return 0
    text_lower = text.lower()
    word_lower = word.lower()
    words = re.findall(r'\b' + re.escape(word_lower) + r'\b', text_lower)
    return len(words)


# finds the word that appears the most in the whole article
# returns None if the text is empty
def identify_most_common_word(text):
    if not text:
        return None
    words = re.findall(r'\b[a-zA-Z]+\b', text.lower())
    if not words:
        return None
    word_counts = {}
    for w in words:
        word_counts[w] = word_counts.get(w, 0) + 1
    most_common = max(word_counts, key=word_counts.get)
    return most_common


# calculates the average length of all words in the text
# punctuation is stripped out before counting so it doesnt mess up the numbers
def calculate_average_word_length(text):
    if not text:
        return 0
    words = re.findall(r'\b[a-zA-Z]+\b', text)
    if not words:
        return 0
    total_length = sum(len(w) for w in words)
    average = total_length / len(words)
    return round(average, 2)


# counts paragraphs by looking for empty lines between blocks of text
# if the string is empty i just return 1 as the default
def count_paragraphs(text):
    if not text:
        return 1
    paragraphs = [p.strip() for p in text.split('\n\n') if p.strip()]
    return len(paragraphs) if paragraphs else 1


# counts sentences using period, exclamation and question mark as endings
# empty string defaults to 1
def count_sentences(text):
    if not text:
        return 1
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    return len(sentences) if sentences else 1


# running all the analysis and printing results
search_word = "technology"

print("News Article Analysis")
print()

word_count = count_specific_word(article, search_word)
print(f'The word "{search_word}" appears {word_count} times in the article.')

common_word = identify_most_common_word(article)
print(f"The most common word in the article is: {common_word}")

avg_length = calculate_average_word_length(article)
print(f"Average word length: {avg_length} characters")

para_count = count_paragraphs(article)
print(f"Number of paragraphs: {para_count}")

sentence_count = count_sentences(article)
print(f"Number of sentences: {sentence_count}")