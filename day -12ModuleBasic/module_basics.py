import basic_function

text = input("enter the text you want to analyse : ")

total_words = basic_function.count_words(text)
total_char = basic_function.count_characters(text)
total_sent = basic_function.count_sentence(text)
total_vowel = basic_function.count_vowels(text)

print("==" * 20)
print("TEXT ANALYSER")
print("==" * 20)
print("Words : ", total_words)
print("Characters : ", total_char)
print("Sentences : ", total_sent)
print("Vowels : ", total_vowel)
