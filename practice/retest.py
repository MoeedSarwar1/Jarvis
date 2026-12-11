# Longest Length


def longest_length(words):
    length = 0
    for w in words:
        if len(w) > length:
            length = len(w)

    return length


print(longest_length([["abc", "de", "fgh"]]))  # expected 3
print(longest_length([]))  # expected 0


# Word Frequency


def word_freq(words):
    splitted_counts = words.split(" ")
    frequency = {}
    for w in splitted_counts:
        w = w.lower()

        if w in frequency:
            frequency[w] = frequency[w] + 1
        else:
            frequency[w] = 1

    return frequency


print(word_freq("The cat the"))  # expected {"the": 2, "cat": 1}
