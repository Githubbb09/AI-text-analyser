import json

#---------------------------------------------------------
# Defining the basic functions that we done earlier
#---------------------------------------------------------


def total_words(text):
    words = text.lower().replace(".", "").split()
    total = len(words)
    return total

def unique_words(text):
    words = text.lower().replace(".", "").split()
    unique_words = set(words)
    uni_words = sorted(unique_words)
    u_words = len(uni_words)
    return uni_words, u_words

def word_frequency(text):
    words = text.lower().replace(".", "").split()
    frequency = {}

    for w in words:
        frequency[w] = frequency.get(w, 0) + 1
    return frequency

with open("input.txt", "r") as file:
    text = file.read()

totalWords = total_words(text)
unilist, uniwords = unique_words(text)
counter = word_frequency(text)

results = {
    "file-name": "input.txt",
    "statistics": {
        "total_words": totalWords,
        "unique_words_count": uniwords
    },
    "word_frequency": counter,
    "unique_words": unilist
}

with open("analysis.json", "w") as file:
    json.dump(results, file, indent = 4)

with open("analysis.json", "r") as f:
    data = json.load(f)

print(data["statistics"]["total_words"])
print(data["statistics"]["unique_words_count"])

