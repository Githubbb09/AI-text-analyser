#----------------------------------------------------------------------
# Same frequency function in unique way
#----------------------------------------------------------------------

def unique_counter(text):
    feelter = text.lower().replace(".","")
    words = feelter.split()
    frequency = {}

    for w in words:
        frequency[w] = frequency.get(w, 0) + 1

    return frequency

#----------------------------------------------------------------------
# Unique word extractor from the sentence
#----------------------------------------------------------------------

def unique_extractor(text):
    abc = text.lower().replace(".","")
    words = abc.split()
    extractor = set(words)
    length = len(extractor)
    return length

"""user_input = input("Enter the sentence : ")
   result = unique_counter(user_input)
   result1 = unique_extractor(user_input)

   print(result)
   print(result1)"""


#----------------------------------------------------------------------
# Performing the same using File Handling and Exception
#----------------------------------------------------------------------

try:
    with open("input.txt", "r") as file:
        content = file.read()

except FileNotFoundError:
    print("File not found!!!")

else:
    result = unique_counter(content)
    result1 = unique_extractor(content)

    with open("analysis.txt", "w") as f:
        f.write("word counter :" + str(result) + "\n")
        f.write("Unique words number : " + str(result1) + "\n")


