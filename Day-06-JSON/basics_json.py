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
    return uni_words

def word_frequency(text):
    words = text.lower().replace(".", "").split()
    frequency = {}

    for w in words:
        frequency[w] = frequency.get(w, 0) + 1
    return frequency

#------------------------------------------------------------------------------------------------
# Now opening the file extracting the data using the functions andd storing it in Python Dict
#-------------------------------------------------------------------------------------------------

with open("input.txt", "r") as f:
    text = f.read()

total_words = total_words(text)
uni_words = unique_words(text)
frequency = word_frequency(text)

results = {
    "total_words": total_words,
    "unique_words": uni_words,
    "word_Frequency": frequency
}

#---------------------------------------------------------
# Storing the python dict in JSON file
#---------------------------------------------------------

with open("analysis.json", "w") as file:
    json.dump(results, file, indent = 4)     #storing done

#---------------------------------------------------------
# now reading the JSON file to check whats in it
#---------------------------------------------------------

with open("analysis.json", "r") as f:
    data = json.load(f)

print (data["total_words"])
print (data["unique_words"])
print (data["word_Frequency"])


