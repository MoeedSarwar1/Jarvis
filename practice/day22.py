"""
Blank-file problem: count_words

Write count_words(text), which takes a string and returns a dictionary of each word and how many times it appears.

Upper and lower case count as the same word: The and the are both the.
Extra spaces must not create an empty word.
Text with no words returns {}.

Constraints: text has 0 to 1000 characters, only letters and spaces.

Samples:

count_words("the cat The dog")   → {'the': 2, 'cat': 1, 'dog': 1}
count_words("  hi   hi ")        → {'hi': 2}
count_words("")                  → {}
"""


def count_words(string):
    count = {}
    for w in string.lower().split():
        count[w] = count.get(w, 0) + 1

    return count


print(count_words("the cat The dog"))  # expected {'the': 2, 'cat': 1, 'dog': 1}
print(count_words("  hi   hi "))  # expected {'hi': 2}
print(count_words(""))  # expected {}
print(count_words("Hi, hi! HI..."))  # expected {'hi,': 1, 'hi!': 1, 'hi...': 1}
