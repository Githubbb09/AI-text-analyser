def count_words(text):
    word_list = text.split()
    return len(word_list)

def count_characters(text):
    return len(text)

def count_sentence(text):
    sentence = text.count(".") + text.count("!") + text.count("?")
    return sentence

def count_vowels(text):
    text = text.lower()
    count = 0
    for letter in text:
        if letter in "aeiou":
            count += 1
    return count
