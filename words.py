
def word_count(text):
    text = text.lower()

    for char in ",.!?":
        text = text.replace(char, "")

    words = text.split()

    counts = {}

    for w in words:
        counts[w] = counts.get(w, 0) + 1

    return counts


def most_common(text):
    counts = word_count(text)

    if not counts:
        return None

    most_frequent = None
    highest_count = 0

    for word, count in counts.items():
        if count > highest_count:
            highest_count = count
            most_frequent = word

    return most_frequent


assert word_count("Git git Python") == {
    "git": 2, "python": 1
}

assert word_count("Hello, HELLO!") == {
    "hello": 2
}

assert word_count("") == {}

assert most_common("apple banana apple") == "apple"

assert most_common("cat dog cat dog") == "cat"

assert most_common("") is None

print("All tests passed!")
