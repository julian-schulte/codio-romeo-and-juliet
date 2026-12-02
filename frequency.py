from romeo_and_juliet import PLAY

'''
# GET ALL THE WORDS: split text and save words in List
# NOT USED IN MAIN FUNCTION! > Replaced by get_clean_words()
def get_words(text):
    words = text.split()
    return words
'''

# GET CLEAN WORDS: clean the original input and split to words in a list
# (OPTIONAL) Adjusted the get_words() function to get rid of case-sensitivity issues and punctuation marks.
# You can find the original function in the docstrings above, if this is an issue.

def get_clean_words(text):
    punctuation_marks = "!§$%&/()=?,.-_#+"
    clean_words = []
    lowercase_text = text.lower() #set everything to lowercase
    words = lowercase_text.split()
    for word in words:
        stripped_word = word.strip(punctuation_marks)  # remove punctuation
        if stripped_word != "":
            clean_words.append(stripped_word)
    return clean_words

# FREQUENCY MAP: Get number of words and save in Dictionary

def words_frequency(words):
    word_frequency = {}
    for word in words:
        if word not in word_frequency:
            word_frequency[word] = 1
        else:
            word_frequency[word] += 1
    return word_frequency


# TOP N WORDS: Get n words with highest word count ant print them

def top_n_words(freq, n):
    sorted_words = sorted(freq.items(), key=lambda item: item[1], reverse=True)
    print(f"Top {n} most frequent words:")
    for word, count in sorted_words[:n]:
        print(f"{word}: {count}")


def main():
    all_the_words = get_clean_words(PLAY)
    frequency_of_words = words_frequency(all_the_words)
    top_n_words(frequency_of_words, 50)


if __name__ == '__main__':
    main()